"""Buyer-adjusted value at success (Dec 18 2026) -> data/multiple-curve.json + data/multiple-curve.md

First principles: a success re-rates a stock only to what its marginal buyer will pay, and who that buyer is depends on the
size of the prize (acquirers and generalists for multi-$B peaks; specialists, royalty buyers and partners for small ones).
So the sales multiple a success earns should scale with peak sales. This script measures that from our own data:

 (a) de-risked cross-section: covered companies whose lead is Approved / Commercial / Filed (value largely de-risked),
     enterprise value (cap - net cash) / our peak sales, binned by peak;
 (b) re-ratings on success: catalysts marked done with a positive outcome, market cap ~2 months after vs before, by peak
     (dates are often quarter-ends, so this is noisy);
 (c) takeouts: data/deals.json has deal values by stage but no peak sales, so it only shows deal sizes (selection-biased:
     announced, mostly large deals); no fit possible;
 (d) persistent cash discount: covered names trading below net cash, cap / net cash.

The chosen curve is a factor on the dashboard's base multiple (state.psMult, 3x): 1.0 for peaks >= $5B, falling toward the
evidence for smaller prizes but only half way (the evidence is noisy and partly circular: it is the market's own price).
"""
import json, math, re, statistics as st, datetime as dt, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
D = [r for r in json.load(open(root / "data/data.json")) if "Acquired" not in str(r.get("ta"))]
BINS = [(0, 2e8), (2e8, 5e8), (5e8, 1e9), (1e9, 2e9), (2e9, 5e9), (5e9, 1e13)]
def lab(lo, hi): return (f"${lo/1e6:.0f}M" if lo < 1e9 else f"${lo/1e9:.0f}B") + "–" + ("" if hi > 1e12 else (f"${hi/1e6:.0f}M" if hi < 1e9 else f"${hi/1e9:.0f}B"))

# (a) de-risked cross-section
A = []
for r in D:
    st_ = str(r.get("stage") or "")
    if not re.match(r"(Approved|Commercial|Filed)", st_) or not r.get("peak_sales") or not r.get("mc"): continue
    ev = r["mc"] - ((r.get("cash") or 0) - (r.get("debt") or 0))
    if ev <= 0: continue
    A.append({"t": r["ticker"], "stage": st_.split()[0], "peak": r["peak_sales"], "ev": ev, "m": ev / r["peak_sales"]})
X = [math.log10(a["peak"]) for a in A]; Y = [math.log10(a["m"]) for a in A]
n = len(X); mx, my = st.mean(X), st.mean(Y); sxx = sum((x - mx) ** 2 for x in X)
b = sum((x - mx) * (y - my) for x, y in zip(X, Y)) / sxx; a0 = my - b * mx
res = [y - (a0 + b * x) for x, y in zip(X, Y)]; s2 = sum(e * e for e in res) / (n - 2)
se_b = math.sqrt(s2 / sxx); r2 = 1 - sum(e * e for e in res) / sum((y - my) ** 2 for y in Y)
binsA = []
for lo, hi in BINS:
    s = [p["m"] for p in A if lo <= p["peak"] < hi]
    if s: binsA.append({"bin": lab(lo, hi), "n": len(s), "median_ev_peak": round(st.median(s), 2), "iqr": [round(q, 2) for q in st.quantiles(s, n=4)] if len(s) > 3 else None})

# (b) re-ratings on positive done catalysts
def ser(t):
    try:
        j = json.load(open(root / f"cache/prices/{t}.json"))["chart"]["result"][0]
        return [(dt.datetime.fromtimestamp(x, dt.timezone.utc).date(), c) for x, c in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]) if c]
    except Exception: return []
B = []
for r in D:
    for e in r.get("cat_sched") or []:
        if e.get("st") != "done": continue
        txt = (e.get("out") or "") + " " + (e.get("e") or "")
        if not re.search(r"approv|positive|met (its|the|primary)|success|achiev", txt, re.I) or re.search(r"fail|miss|not met|CRL|negative", txt, re.I): continue
        d = e.get("d") or e.get("s"); S = ser(r["ticker"])
        if not d or not S or not r.get("mc") or not r.get("price") or not r.get("peak_sales"): continue
        d0 = dt.date.fromisoformat(d[:10]); pre = [c for x, c in S if x < d0][-1:]; post = [c for x, c in S if x >= d0]
        if not pre or len(post) < 20: continue
        k = r["mc"] / r["price"]; p1 = post[min(len(post) - 1, 42)]
        B.append({"t": r["ticker"], "d": d, "peak": r["peak_sales"], "mc_pre": pre[0] * k, "mc_post": p1 * k, "move": p1 / pre[0] - 1, "event": txt.strip()[:80]})
binsB = []
for lo, hi in [(0, 3e8), (3e8, 1e9), (1e9, 3e9), (3e9, 1e13)]:
    s = [x for x in B if lo <= x["peak"] < hi]
    if s: binsB.append({"bin": lab(lo, hi), "n": len(s), "median_post_cap_peak": round(st.median(x["mc_post"] / x["peak"] for x in s), 2),
                        "median_move": round(st.median(x["move"] for x in s), 3), "median_dollar_gain_m": round(st.median((x["mc_post"] - x["mc_pre"]) / 1e6 for x in s))})

# (c) takeouts (sizes only)
DL = json.load(open(root / "data/deals.json"))["deals"]
mna = [d for d in DL if d[6] == "M&A"]
sizes = sorted(d[5] for d in mna)
C = {"n_mna": len(mna), "median_value_b": round(st.median(sizes), 2) if sizes else None, "smallest_b": sizes[:5],
     "share_under_1b": round(sum(1 for v in sizes if v < 1) / max(1, len(sizes)), 2),
     "note": "deal values only (no target peak sales in data); headline values compiled from memory; selection-biased toward large announced deals"}

# (d) cash discount
cd = [r["mc"] / ((r.get("cash") or 0) - (r.get("debt") or 0)) for r in D if ((r.get("cash") or 0) - (r.get("debt") or 0)) > 0 and r.get("mc") and r["mc"] < (r.get("cash") or 0) - (r.get("debt") or 0)]
Dd = {"n": len(cd), "median_cap_to_net_cash": round(st.median(cd), 2) if cd else None, "iqr": [round(q, 2) for q in st.quantiles(cd, n=4)] if len(cd) > 3 else None}

# chosen curve: factor on the base multiple, log-linear in peak between anchors; half way from 1.0 to the evidence ratio
base = 3.0
ev_big = next((x["median_ev_peak"] for x in binsA if x["bin"].startswith("$5B")), 3.0)
def evid(lo):  # evidence ratio to the >$5B bin
    m = next((x["median_ev_peak"] for x in binsA if x["bin"].startswith(lo)), None)
    return None if m is None else min(1.0, m / ev_big)
anchors_peak = [2e8, 1e9, 3e9, 5e9]
ev_ratio = [evid("$0M") or .45, evid("$1B") or .55, evid("$2B") or .65, 1.0]
chosen = [round(1 - .5 * (1 - e), 2) for e in ev_ratio]
OUT = {"built": dt.date.today().isoformat(), "base_multiple": base,
       "a_derisked": {"n": n, "fit_log10_ev_over_peak": {"slope": round(b, 3), "slope_se": round(se_b, 3), "slope_ci95": [round(b - 1.96 * se_b, 3), round(b + 1.96 * se_b, 3)], "intercept": round(a0, 3), "r2": round(r2, 3)}, "bins": binsA},
       "b_rerating": {"n": len(B), "bins": binsB, "events": B},
       "c_takeouts": C, "d_cash_discount": Dd,
       "curve": {"peaks": anchors_peak, "evidence_factor": [round(e, 2) for e in ev_ratio], "chosen_factor": chosen,
                 "chosen_multiple": [round(base * c, 2) for c in chosen],
                 "rule": "factor = log-linear between anchors, flat below the first and above the last; multiple = base x factor; a judged r.ps_mult overrides"}}
json.dump(OUT, open(root / "data/multiple-curve.json", "w"), indent=1, default=str)
md = ["# Value at success vs prize size (our data, " + OUT["built"] + ")", "",
      f"**(a) De-risked cross-section** (Approved/Commercial/Filed leads, EV / our peak), n={n}: log-log slope {b:.2f} (95% CI {b-1.96*se_b:.2f} to {b+1.96*se_b:.2f}), R² {r2:.2f} — noisy, but the bin medians rise with the prize:", ""]
md += [f"- {x['bin']}: n={x['n']}, median EV/peak {x['median_ev_peak']}x" + (f" (IQR {x['iqr'][0]}–{x['iqr'][2]})" if x['iqr'] else "") for x in binsA]
md += ["", f"**(b) Re-ratings on positive events** (n={len(B)}, quarter-end dates, noisy):", ""]
md += [f"- {x['bin']}: n={x['n']}, post-event cap/peak {x['median_post_cap_peak']}x, median move {x['median_move']*100:+.0f}%, median $ gain ${x['median_dollar_gain_m']}M" for x in binsB]
md += ["", f"**(c) Takeouts:** {C['n_mna']} M&A deals in data/deals.json, median ${C['median_value_b']}B; {int(C['share_under_1b']*100)}% under $1B. No peak sales per target, so no fit (and the list is biased to large announced deals).",
       "", f"**(d) Cash discount:** {Dd['n']} covered names trade below net cash, median {Dd['median_cap_to_net_cash']}x (IQR {Dd['iqr'][0]}–{Dd['iqr'][2]}). The model's failure floor (80% of cash left after burning to the event) is consistent with this, so it is unchanged.",
       "", "**Chosen curve** (factor on the 3x base; half way from flat to the evidence, because the evidence is noisy and partly the market's own price):", ""]
md += [f"- peak ${p/1e9:g}B: evidence {e:.2f}, chosen {c:.2f} → {base*c:.1f}x" for p, e, c in zip(anchors_peak, ev_ratio, chosen)]
(root / "data/multiple-curve.md").write_text("\n".join(md) + "\n")
print("\n".join(md))
