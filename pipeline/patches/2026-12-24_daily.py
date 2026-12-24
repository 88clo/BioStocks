"""Dec 24 2026 daily run: filings and news since the Dec 23 daily that change (or confirm) inputs. Idempotent.

MNOV  COMBAT-ALS Ph2b/3 topline (company release Dec 23 2026; no 8-K filed yet): n=234, 12-month double-blind. Primary endpoint
      CAFS (combined function and survival) missed: mean 112.6 ibudilast vs 118.5 placebo (favours placebo), median 119.0 vs
      113.5; neither significant. Exploratory bulbar-onset subgroup (~21% of patients) trended for ibudilast (mean 121.9 vs
      113.9), not significant, hypothesis-generating. Safe and well tolerated. Next: open-label extension ends 1H27, then
      responder / subgroup / NfL and TDP-43 biomarker analyses; overall survival follow-up continues. No regulatory plan.
      Stock -61% vs XBI on the day ($0.56, cap ~$27M vs $29M Sep 30 cash).
      Odds: stage override p2 (a new controlled trial is needed for any ALS claim) + prior_failure_same_drug (pivotal miss).
      Peak cut $350M -> $75M: bulbar-onset subset only, if a new trial is run. Both topline rows closed bad; 1H27 OLE row added.
      Call left to the model (no override; the run may not set one): it sits below cash, as IMUX/ZURA did. Flagged for the owner.
BIOA  Clean-up of the Dec 23 patch, which ran twice: its second run matched "QUELL-CV" in the new 2027 indication row and closed
      it with the QUELL-CV result. That row is reopened. The page's call text comes from data/theses.json (th_view), which
      still described the readout as ahead; it now describes the result. No new news; odds and peak unchanged.
BBTX  Call moved SHORT -> WATCH on the Dec 23 price; its thesis view still opened "Strong short:" (audit call_mismatch); stance word
      dropped, facts kept.
Triage notes for all tier-1/2 rows; move note for MNOV (25%+ vs XBI, auto-tagged "no news")."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-24"; SEC = "https://www.sec.gov/Archives/edgar/data/"

# ---------------------------------------------------------------- MNOV
r = IX["MNOV"]; src = "https://www.neurologylive.com/view/ibudilast-misses-primary-end-point-phase-2b-3-combat-als-trial"
r["odds_stage_override"] = "p2"
ev = r.get("odds_ev") or []
if not any(e["f"] == "prior_failure_same_drug" for e in ev):
    ev.append({"f": "prior_failure_same_drug", "why": "COMBAT-ALS Ph2b/3 (n=234) missed CAFS Dec 23 2026; mean favoured placebo", "src": src})
r["odds_ev"] = ev
for c in r.get("cat_sched") or []:
    if "COMBAT-ALS" in c.get("e", "") and "topline" in c.get("e", "") and c.get("st") != "done":
        c.update({"st": "done", "k": 0, "dd": "2026-12-23", "lab": "Dec 23", "outcome": "bad", "src": src,
                  "out": "Failed: CAFS mean 112.6 vs 118.5 placebo, not significant; bulbar-onset subgroup trend only"})
if not any("open-label extension" in c.get("e", "") for c in r["cat_sched"]):
    r["cat_sched"].append({"t": "1H27", "e": "COMBAT-ALS open-label extension complete; responder, subgroup and NfL/TDP-43 analyses",
                           "s": "2027-01-01", "d": "2027-06-30", "lab": "1H27", "p": 2, "st": "up", "note": "company, Dec 23 2026 release", "src": src})
nxt = {"lab": "1H27", "d": "2027-06-30", "s": "2027-01-01", "e": "COMBAT-ALS open-label extension complete; subgroup and biomarker analyses", "k": 0, "n": 1}
r.update({
    "indication": "Amyotrophic lateral sclerosis (ALS): COMBAT-ALS Ph2b/3 failed Dec 23 2026; bulbar-onset subgroup under analysis",
    "stage": "Phase 2",
    "stage_full": "COMBAT-ALS Ph2b/3 (n=234) FAILED Dec 23 2026 (CAFS primary missed); OLE ends 1H27; no new trial announced. Also degenerative cervical myelopathy, progressive MS, long COVID (early).",
    "efficacy": "COMBAT-ALS Ph2b/3 (RCT, n=234, 12 months; Dec 23 2026): primary CAFS missed, mean 112.6 ibudilast vs 118.5 placebo (favours placebo), median 119.0 vs 113.5, neither significant. Exploratory bulbar-onset subgroup mean 121.9 vs 113.9, median 132.5 vs 106.5, not significant. Safe and well tolerated. Secondaries (ALSFRS-R, strength, survival) not yet reported.",
    "eff_short": "COMBAT-ALS Ph2b/3 (n=234) missed its primary endpoint Dec 23 2026 (CAFS mean favoured placebo); only an exploratory bulbar-onset trend remains.",
    "efkey": "Ph2b/3 failed Dec 23 2026", "effsig": 1, "diffscore": 1,
    "peak_sales": 0.075e9, "peak_pts": 1500,
    "peak_basis": "Bulbar-onset ALS only, if a new trial is run: 60K US+EU5 x 21% bulbar x 12% x $48K = ~$75M",
    "catalyst": "COMBAT-ALS open-label extension and subgroup/biomarker analyses (1H 2027); no new trial announced",
    "next_cat": nxt, "nc": "1H27 COMBAT-ALS OLE and subgroup analyses", "cat_timing": "1H 2027", "cat_date": "2027-06-30", "cat_lab": "1H27",
    "sci_risk": "The pivotal trial failed; the bulbar-onset signal is exploratory and post hoc in effect, and ALS subgroup wins rarely replicate.",
    "val_risk": "Trades near Sep 30 cash ({cash}); with the lead failed, value is cash less burn, and the cash use is not yet decided.",
    "value_driver": "Cash after burn; a bulbar-onset ALS rerun or the early programs are options only.",
    "pitch": "COMBAT-ALS failed Dec 23 (CAFS missed, mean favoured placebo); {cap} cap vs {cash} Sep 30 cash, with no plan yet for what comes next.",
    "pitch_concise": "COMBAT-ALS failed Dec 23; trades near cash with no plan yet.",
    "val_note": "COMBAT-ALS failed Dec 23 2026. Value is {cash} Sep 30 cash less burn plus a small bulbar-onset option (peak {peak}); the model's cash-backed call does not know how the cash will be used.",
    "ol_me": "Lead failed; near cash.", "ol_me_tone": "r", "ol_asof": TODAY,
    "ol_sum": "The 234-patient ALS trial failed on Dec 23 and the stock fell about 60%; it now trades near cash with no plan yet for that cash.",
    "ol_sum_hand": "The 234-patient ALS trial failed on Dec 23 and the stock fell about 60%; it now trades near cash with no plan yet for that cash.",
    "last_verified": TODAY, "inputs_reviewed": TODAY})
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, events="Dec 23 2026: COMBAT-ALS Ph2b/3 failed (CAFS missed); OLE ends 1H27; cash $29.3M at Sep 30, no debt.")

# ---------------------------------------------------------------- BIOA (fix the Dec 23 double-run)
r = IX["BIOA"]
for c in r["cat_sched"]:
    if c.get("e", "").startswith("Additional peripheral inflammatory indication") and c.get("st") == "done":
        for k in ("dd", "outcome", "out"): c.pop(k, None)
        c.update({"st": "up", "lab": "2027", "k": 0})
r["inputs_reviewed"] = TODAY
r["inputs"] = dict(r.get("inputs") or {}, events=(r.get("inputs") or {}).get("events", "") + " Dec 24: no new news; 2027 indication row reopened (was closed in error).")

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched MNOV, BIOA")

# ---------------------------------------------------------------- theses (the page's call text)
TP = root / "data/theses.json"; T = json.load(open(TP))
T["theses"].setdefault("BIOA", {}).update({
    "th_view": "QUELL-CV hit at every dose (hsCRP -71-78% vs -10% placebo, Dec 22) yet the stock trades below {cash} of cash. No CV outcomes plan yet; the 2027 indication pick and QUELL-DME test the value.",
    "th_cat": "Next indication named in 2027 and QUELL-DME Ph2 topline (2H 2027). We would cut if BioAge picks a crowded IL-6 indication with no outcomes path."})
T["theses"].setdefault("MNOV", {}).update({
    "th_view": "COMBAT-ALS failed Dec 23 (CAFS missed, mean favoured placebo); the stock is near {cash} of cash and the only signal left is an exploratory bulbar-onset trend.",
    "th_cat": "1H27 OLE and subgroup analyses, and what the company does with its cash. We would act only on a funded bulbar-onset trial or a cash return."})
# Thesis views that still open with a stance after the model call moved to WATCH/AVOID on the price (thesis audit
# call_mismatch, BBTX on Dec 24): drop the stance word only, as in the Dec 22 patch; the fact that follows stays.
import re
for t, th in T["theses"].items():
    rr = IX.get(t); v = str(th.get("th_view") or "")
    if not rr or str(rr.get("call") or "").upper() not in ("WATCH", "AVOID"): continue
    mm = re.match(r"(?:strong\s+)?(?:long|short)\b[^:]{0,20}:\s*", v, re.I)
    if mm:
        rest = v[mm.end():]; th["th_view"] = rest[:1].upper() + rest[1:]; print("thesis stance dropped:", t)
json.dump(T, open(TP, "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- triage notes
TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "MNOV|2026-12-23|price shock": ("updated", "-61%: ALS Ph2b/3 failed Dec 23 (primary missed); peak $350M->$75M, odds cut; near cash"),
    "NKTR|2026-12-23|filing, no press release (items 5.02)": ("no change", "Severance letter for the business chief; routine, nothing on value"),
    "FTH|2026-12-23|filing, no press release (items 5.02)": ("no change", "Staff stock options repriced; routine pay item, nothing on value"),
    "IONS|2026-12-23|filing, no press release (items 1.01,9.01)": ("no change", "AZ pays $374M (2026-27) + lower royalty for Wainua after opt-out; check at monthly"),
    "BCAX|2026-12-23|material agreement": ("no change", "Commercial manufacturing contract for its lead; routine, nothing on value"),
    "RLMD|2026-12-23|trial start": ("no change", "IND filed for Ph3 in bladder cancer; start was already in our timeline"),
    "ATYR|2026-12-23|price shock": ("no change", "+26% with no filing or release found; nothing new on value"),
    "AVXL|2026-12-23|price shock": ("no change", "+28% with no filing or release found; nothing new on value"),
    "CTY|2026-12-23|price shock": ("no change", "-17% with no filing or release found; nothing new on value"),
    "TECX|2026-12-23|price shock": ("no change", "+10% with no filing or release found; nothing new on value"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)

MH = root / "data/move-notes-hand.json"; m = json.load(open(MH))
MOVES = {
    "MNOV": {"why": "Dec 23: COMBAT-ALS Ph2b/3 missed its primary endpoint (CAFS); only a bulbar-onset trend; -61% that day",
             "kind": "signal", "src": "https://www.neurologylive.com/view/ibudilast-misses-primary-end-point-phase-2b-3-combat-als-trial"},
}
for t, v in MOVES.items():
    assert len(v["why"]) <= 110, (t, len(v["why"]))
    m[t] = dict(v, asof=TODAY)
json.dump(m, open(MH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES), "move notes:", len(MOVES))
