"""Dec 30 2026 daily run (prices to Dec 29). Idempotent.

ABUS  Dec 29 8-K Ex.99.1: the Federal Circuit REVERSED the district court and held 28 USC 1498 applies to Moderna's
      C-100 (US Government contract) doses. The up-to-$1.3B contingent settlement payment (paid only on final resolution
      in Arbutus/Genevant's favour) is now unlikely: Arbutus may seek en banc rehearing or Supreme Court review (rarely
      granted) and will pursue the same doses against the US Government in the Court of Federal Claims (filed Mar 2026;
      slow, uncertain). The $950M already paid is unaffected; the Pfizer/BioNTech suits are separate.
      Contingent program odds 55% -> 8% (judged: en banc/cert or a later Claims Court recovery); undated ruling row
      closed bad; next: rehearing petition decision (1Q27). Stock -18% vs XBI on the day; short call worked.
      Source: https://www.sec.gov/Archives/edgar/data/1447028/000117184326008293/exh_991.htm
SLBT  Dec 28 6-K: 1-for-20 share consolidation effective at the open Dec 30 2026; ~27.82M Class A + 0.23M Class B shares
      after it (CEO holds ~81.65% of votes). The price feed already carries the post-consolidation close for Dec 29
      ($3.198 = $0.16 pre-split, -15% on the day), so the +1,590% "price shock" is a split artefact. Older closes are
      rescaled x20 and the split is recorded in data/px/_splits.json (so the nightly feed does not apply it twice);
      fully diluted shares 561.02M -> 28.05M. Source: https://www.sec.gov/Archives/edgar/data/2070534/000110465926140802/tm2632487d1_6k.htm
VRXA  Dec 28 6-K: remaining $9.25M High Trail note repaid in cash Dec 23 (after the $10M Nov prepayment); note liens
      released, warrant exchanged. Cash and debt both down $19.25M (net cash unchanged). Dec 29 F-1 registers resale of
      up to 15.8M shares (~11% of FD) by selling holders (option exercises, advisory shares): overhang, -21% vs XBI.
      Sources: https://www.sec.gov/Archives/edgar/data/2079109/000182912626013806/veraxabiotechag_6k.htm ;
      https://www.sec.gov/Archives/edgar/data/2079109/000182912626013890/veraxabiotech_f1.htm
ARMP, MENS, VRCA  Dec 29 +15% / +26% / +15% vs XBI with no filing or release (EDGAR checked): year-end flows. Inputs unchanged.
HCM   Dec 30 monthly total-voting-rights notice: routine."""
import json, pathlib, sys, datetime as dt
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-30"

def ev(r, why):
    e = (r.get("inputs") or {}).get("events", "")
    if "Dec 30:" not in e:
        r["inputs"] = dict(r.get("inputs") or {}, events=(e + " Dec 30: " + why).strip())
    r["inputs_reviewed"] = TODAY

# ---- ABUS: Federal Circuit reversed on Section 1498 ----
SRC = "https://www.sec.gov/Archives/edgar/data/1447028/000117184326008293/exh_991.htm"
r = IX["ABUS"]
for pg in r.get("programs") or []:
    if "1498" in pg.get("name", ""):
        pg.update({"pos": 0.08, "src": SRC,
                   "note": ("Federal Circuit REVERSED Dec 29 2026: 1498 applies to the C-100 doses, so the contingent payment is unlikely; "
                            "kept at 8% for en banc / Supreme Court review or a later Court of Federal Claims recovery (judged)")})
for c in r.get("cat_sched") or []:
    if c.get("st") == "und" and "1498" in c.get("e", ""):
        c.update({"t": "Dec 29", "s": "2026-12-29", "d": "2026-12-29", "lab": "Dec 29", "st": "done", "dd": "2026-12-29",
                  "out": "Federal Circuit reversed: 1498 applies to Moderna's US-Government doses; contingent $1.3B unlikely",
                  "outcome": "bad", "src": SRC})
if not any("rehearing" in (c.get("e") or "") for c in r["cat_sched"]):
    r["cat_sched"].append({"t": "1Q27", "e": "Arbutus/Genevant en banc rehearing petition (Moderna 1498) and Court of Federal Claims case",
                           "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 2, "st": "up", "src": SRC})
r.update({
    "catalyst": "Possible en banc rehearing / Supreme Court petition after the Dec 29 Federal Circuit reversal; Court of Federal Claims case vs the US Government",
    "nc": "1Q27 Rehearing petition on the Moderna 1498 ruling; imdusiran (HBV) Ph2b start",
    "call_reason": ("Value is cash ({cash}) and imdusiran (Ph2b not started), which trails approved bepirovirsen; the Federal Circuit "
                    "reversed on Dec 29, so the up-to-$1.3B contingent Moderna payment is now unlikely."),
    "pitch": ("Moderna paid $950M (Arbutus share $178.4M), but the Federal Circuit ruled for Moderna on Section 1498 on Dec 29, so the "
              "up-to-$1.3B contingent payment is unlikely; imdusiran's 8 functional cures sit in an enriched subset of a crowded field."),
    "pitch_concise": "Federal Circuit ruled for Moderna on Dec 29: the $1.3B contingent payment is unlikely; value is cash plus a trailing HBV program.",
    "ol_sum": "The Federal Circuit ruled for Moderna on Dec 29, so the up-to-$1.3B contingent payment is unlikely; what is left is cash and an HBV program behind GSK.",
    "ol_sum_hand": "The Federal Circuit ruled for Moderna on Dec 29, so the up-to-$1.3B contingent payment is unlikely; what is left is cash and an HBV program behind GSK.",
    "ol_me": "Contingent payment now unlikely.", "ol_asof": TODAY,
    "val_note": "Moderna contingent payment cut to 8% after the Dec 29 reversal (en banc, Supreme Court or Claims Court only); imdusiran peak {peak} behind bepirovirsen.",
    "val_risk": "Cash plus a long-shot legal option (rehearing or a Claims Court case against the US Government) and an HBV program behind GSK.",
    "value_driver": "Cash and an HBV functional-cure combo (imdusiran); the Moderna contingent payment is now a long shot.",
    "stage_full": ("Moderna settlement: $950M paid Jul 2026 (Arbutus share $178.4M); the up-to-$1.3B contingent payment became unlikely when "
                   "the Federal Circuit held on Dec 29 2026 that 28 USC 1498 applies to the US-Government doses (rehearing or Claims Court "
                   "case possible). $230M Dutch-auction tender settled ~Oct 5. Imdusiran has Fast Track (Apr 2026) and FDA alignment on a "
                   "Ph2b design (May 2026); no start date given."),
})
ev(r, "Federal Circuit reversed on Section 1498 (Moderna); contingent $1.3B now unlikely, program odds 55% -> 8%.")

# ---- SLBT: 1-for-20 consolidation ----
r = IX["SLBT"]
inp = r.setdefault("inputs", {})
if inp.get("fd_shares_m", 0) > 100:
    inp["fd_shares_m"] = 28.05
    inp["events"] = (inp.get("events", "").replace(" (not yet applied)", " (applied Dec 30 2026: 28.05M shares after)"))
inp["date"] = TODAY
r["mc"] = r["price"] * inp["fd_shares_m"] * 1e6
r["mc_basic"] = r["mc"]
if r.get("cash") and r.get("mc"): r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
if r.get("ev") is not None: r["ev"] = r["mc"] + (r.get("debt") or 0) - (r.get("cash") or 0)
ev(r, "1-for-20 consolidation effective Dec 30 (28.05M shares); the +1,590% price shock was the split.")
PX = root / "data/px/SLBT.csv"; SPF = root / "data/px/_splits.json"
SPL = json.load(open(SPF)); ts = int(dt.datetime(2026, 12, 30, 14, 30, tzinfo=dt.timezone.utc).timestamp())
if str(ts) not in (SPL.get("SLBT") or {}):
    lines = PX.read_text().splitlines(); out = [lines[0]]
    for ln in lines[1:]:
        d, c, a, v = (ln.split(",") + ["", "", ""])[:4]
        if d < "2026-12-29" and c:
            c = f"{float(c) * 20:.6g}"; a = f"{float(a) * 20:.6g}" if a else ""; v = str(int(int(v) / 20)) if v else ""
        out.append(",".join([d, c, a, v]))
    PX.write_text("\n".join(out) + "\n")
    SPL.setdefault("SLBT", {})[str(ts)] = {"date": ts, "numerator": 1.0, "denominator": 20.0, "splitRatio": "1:20"}
    json.dump(SPL, open(SPF, "w"), separators=(",", ":"), sort_keys=True)
    print("SLBT price history rescaled x20")

# ---- VRXA: note repaid; resale F-1 ----
r = IX["VRXA"]
if r.get("debt", 0) > 20e6:
    r["debt"] = 3.15e6; r["cash"] = 54.8e6 - 19.25e6
r["debt_note"] = "CHF 2.5M shareholder loan; the High Trail note was repaid in full ($10M Nov 25, $9.25M Dec 23 2026)"
r["cash_note"] = "CHF 15.8M at Jun 30 2026 (~$1.25/CHF) + $35M J&J upfront - $19.25M High Trail note repaid (Nov 25 and Dec 23 2026)"
if r.get("ev") is not None: r["ev"] = r["mc"] + r["debt"] - r["cash"]
ev(r, "High Trail note repaid in full Dec 23 (net cash unchanged); Dec 29 F-1 registers resale of up to 15.8M shares (overhang).")

for t, why in [("ARMP", "Dec 29 +15% vs XBI with no filing or release; nothing changes inputs."),
               ("MENS", "Dec 29 +26% vs XBI with no filing or release; nothing changes inputs."),
               ("VRCA", "Dec 29 +15% vs XBI with no filing or release; nothing changes inputs."),
               ("HCM", "Dec 30 monthly total-voting-rights notice; routine.")]:
    ev(IX[t], why)

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched ABUS SLBT VRXA; signed off ARMP MENS VRCA HCM")

TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "ABUS|2026-12-29|other news": ("updated", "Court sided with Moderna: $1.3B contingent payment now unlikely (odds 55%->8%); short worked"),
    "HCM|2026-12-30|listing notice": ("no change", "Monthly share-count notice; nothing new"),
    "ARMP|2026-12-29|price shock": ("no change", "+15% in a day with no filing or news; year-end trading, debt still swamps cash"),
    "MENS|2026-12-29|price shock": ("no change", "+26% in a day with no filing or news; cash still near zero, avoid stands"),
    "SLBT|2026-12-29|price shock": ("updated", "Not a real jump: 1-for-20 share consolidation; shares 561M->28M, cap ~$90M"),
    "VRCA|2026-12-29|price shock": ("no change", "+15% in a day with no filing or news; warts Ph3 in Q1 2027 is the test"),
    "VRXA|2026-12-29|price shock": ("updated", "-21%: F-1 lets holders resell up to 15.8M shares (~11%); loan repaid, net cash same"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES))

MH = root / "data/move-notes-hand.json"; m = json.load(open(MH))
why = "Dec 29 +15% vs XBI, no filing or release; earlier slide had no news either; year-end flows, debt $222M"
assert len(why) <= 110, len(why)
m["ARMP"] = {"why": why, "kind": "no news", "src": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000921114&type=&dateb=&owner=include&count=40", "asof": TODAY}
json.dump(m, open(MH, "w"), ensure_ascii=False)
print("move note: ARMP")
