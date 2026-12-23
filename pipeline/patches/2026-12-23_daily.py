"""Dec 23 2026 daily run: filings since the Dec 22 daily that change (or confirm) inputs. Idempotent.

BIOA  QUELL-CV Ph2 topline (8-K Ex.99.1 Dec 22): randomized, double-blind, placebo-controlled, n=156, 12 weeks. All three doses
      (30/60/90 mg) met the primary endpoint: median hsCRP -71% / -78% / -71% vs -10% placebo (p<0.0001 each); IL-6 -58-63% vs
      +2%; hsCRP <2 mg/L in 50-65% vs 3%. No serious or severe AEs, no AE discontinuations. Next: an additional peripheral
      inflammatory indication to be named in 2027 (IL-1/IL-6-validated diseases); QUELL-DME Ph2 (n~180) topline 2H27. No CV
      outcomes plan announced. Stock -25% vs XBI on the day.
      Odds: + rct_ph2_positive (controlled Ph2 hit on its primary endpoint); surrogate_risk kept (hsCRP is a biomarker; the CV
      claim still needs an outcomes trial). Stage stays Phase 2 (no Ph3 started). Peak $2.4B kept (company has not dropped CV;
      judgement flagged in val_note). Both QUELL-CV schedule rows closed good; 2027 rows added.
NTHI  FDA minutes of the Nov 23 NEO212 End-of-Phase-1 meeting (8-Ks Dec 18 / Dec 21): accelerated-approval path in recurrent GBM
      and IDH-mutant grade 4 astrocytoma on response rate and durability, OS confirmatory in the same study. NEO212 is not the
      lead (NEO100); lead odds unchanged; the closed Nov 23 row now carries the minutes.
Triage notes for all tier-1/2 rows; move notes for LGVN and CNXU (25%+ vs XBI, auto-tagged "no news")."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-23"; SEC = "https://www.sec.gov/Archives/edgar/data/"

# ---------------------------------------------------------------- BIOA
r = IX["BIOA"]; src = SEC + "1709941/000119312526506168/bioa-ex99_1.htm"
ev = r.setdefault("odds_ev", [])
if not any(e["f"] == "rct_ph2_positive" for e in ev):
    ev.append({"f": "rct_ph2_positive", "why": "QUELL-CV RCT n=156: hsCRP -71-78% vs -10% placebo at all 3 doses (p<0.0001)", "src": src})
for e in ev:
    if e["f"] == "surrogate_risk":
        e.update({"why": "Ph2 win is on hsCRP/IL-6 only; any CV claim needs an outcomes trial (none planned yet)", "src": src})
for c in r["cat_sched"]:
    if ("QUELL-CV" in c.get("e", "") or "Ph2 CV-risk proof-of-concept" in c.get("e", "")) and c.get("st") != "done":
        c.update({"st": "done", "k": 0, "dd": "2026-12-22", "lab": "Dec 22", "outcome": "good", "src": src,
                  "out": "Positive: all 3 doses hit; hsCRP -71-78% vs -10% placebo, IL-6 -58-63%; no serious AEs"})
if not any("QUELL-DME" in c.get("e", "") for c in r["cat_sched"]):
    r["cat_sched"] += [
        {"t": "2027", "e": "Additional peripheral inflammatory indication for BGE-102 named (dose from QUELL-CV)", "s": "2027-01-01", "d": "2027-12-31",
         "lab": "2027", "p": 2, "st": "up", "note": "company, Dec 22 2026 release", "src": src},
        {"t": "2H27", "e": "QUELL-DME Ph2 topline (BGE-102 alone and with anti-VEGF, n~180)", "s": "2027-07-01", "d": "2027-12-31",
         "lab": "2H27", "p": 3, "st": "up", "note": "company, Dec 22 2026 release", "src": src}]
nxt = {"lab": "2027", "d": "2027-12-31", "s": "2027-01-01", "e": "Additional peripheral inflammatory indication for BGE-102 named", "k": 0, "n": 2}
r.update({
    "stage_full": "QUELL-CV Ph2 (n=156) positive Dec 22 2026 (12-wk hsCRP, all doses); next indication to be named 2027; QUELL-DME Ph2 topline 2H 2027",
    "efficacy": "QUELL-CV Ph2 (RCT, n=156, obesity + hsCRP >3 mg/L + CV risk factor, 12 wk; Dec 22 2026): median hsCRP -71% (30 mg), -78% (60 mg), -71% (90 mg) vs -10% placebo, p<0.0001 each; IL-6 -58-63% vs +2%; hsCRP <2 mg/L in 50-65% vs 3%; effect held in diabetes/prediabetes. No serious or severe AEs, no AE discontinuations, no neutropenia. Ph1: ~86% hsCRP cut. CV outcomes untested.",
    "eff_short": "Ph2 QUELL-CV (RCT, n=156): hsCRP -71-78% vs -10% placebo at all three doses, IL-6 -58-63%; clean safety. Biomarker only; no CV outcomes trial planned yet.",
    "efkey": "Ph2 hsCRP -71-78% vs -10% (Dec 22 2026)",
    "catalyst": "Additional inflammatory indication named in 2027; QUELL-DME Ph2 topline 2H 2027",
    "next_cat": nxt, "nc": "2027 BGE-102 next inflammatory indication named", "cat_date": "2027-12-31", "cat_lab": "2027", "cat_timing": "2027",
    "call_reason": "QUELL-CV hit at every dose (hsCRP -71-78% vs -10% placebo, Dec 22) yet the stock fell to {cap}, below {cash} of cash. No CV outcomes plan yet; the 2027 indication pick and QUELL-DME test the value.",
    "pitch": "Clean Ph2 win (hsCRP -71-78% vs -10% placebo, no serious AEs) on a {cap} company holding {cash} of cash; CV benefit is unproven and Novo's ziltivekimab leads, so value rests on the next indication.",
    "pitch_concise": "Clean Ph2 hsCRP win; trades below cash; next indication named in 2027.",
    "sci_risk": "hsCRP/IL-6 cuts are biomarkers; NLRP3 has not shown an outcomes benefit, and the company has not committed to a CV outcomes trial.",
    "val_note": "Odds now include the positive QUELL-CV RCT (Dec 22 2026) but keep the surrogate discount. Peak {peak} still assumes CV/metabolic use; BioAge's next step is an unnamed IL-1/IL-6 indication, so the peak basis may change in 2027.",
    "ol_sum": "Below cash after a clean Phase 2 hsCRP win on Dec 22; the open question is which disease BioAge takes into late-stage trials.",
    "ol_sum_hand": "Below cash after a clean Phase 2 hsCRP win on Dec 22; the open question is which disease BioAge takes into late-stage trials.",
    "last_verified": TODAY, "inputs_reviewed": TODAY})
r["inputs"] = dict(r.get("inputs") or {}, date=TODAY, events="Dec 22 2026: QUELL-CV Ph2 positive at all doses (hsCRP -71-78% vs -10%); next indication 2027; QUELL-DME 2H27.")

# ---------------------------------------------------------------- NTHI
r = IX["NTHI"]; src = SEC + "1979414/000182912626013633/neonctechnologies_ex99-2.htm"
for c in r["cat_sched"]:
    if c.get("e", "").startswith("NEO212 End-of-Phase-1") and "minutes" in (c.get("out") or "") and "Dec 18" not in c["out"]:
        c.update({"out": "FDA minutes (Dec 18): accelerated approval on response rate/durability in rGBM, OS confirmatory in same study", "src": src})
r["inputs_reviewed"] = TODAY; r["last_verified"] = TODAY
r["inputs"] = dict(r.get("inputs") or {}, events="Dec 18 2026: FDA minutes confirm NEO212 accelerated-approval design (rGBM); NEO212 is not the lead, odds unchanged.")

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched BIOA, NTHI")

# ---------------------------------------------------------------- triage notes
TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "BIOA|2026-12-22|data": ("updated", "Ph2 hit: hsCRP -71-78% vs -10% placebo; odds 8%->12%; trades below cash"),
    "AUTL|2026-12-22|price shock": ("already in", "+15% the day after the FY revenue beat (~$160M), already in our inputs"),
    "TRDA|2026-12-22|price shock": ("already in", "-19% after partner Vertex's mixed VX-670 interim (Dec 21), already in"),
    "ARMP|2026-12-22|price shock": ("no change", "+27% with no SEC filing or release found; nothing new on value"),
    "NTHI|2026-12-22|price shock": ("updated", "+16% on FDA minutes backing a fast path for NEO212; not the lead, odds same"),
    "SLBT|2026-12-22|listing notice": ("no change", "Nasdaq minimum-bid notice, 180 days to fix; listing risk already in AVOID"),
    "TLSA|2026-12-22|price shock": ("no change", "-16% with no filing or release found; nothing new on value"),
    "VALN|2026-12-22|price shock": ("no change", "+9% with no filing or release found; nothing new on value"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)

MH = root / "data/move-notes-hand.json"; m = json.load(open(MH))
CNXU = "https://www.sec.gov/Archives/edgar/data/" + "{cik}/000106299326006442/form424b3.htm"
MOVES = {
    "CNXU": {"why": "Dec 9: resale prospectus for Oct placement shares and warrants repriced to $1.61; selling overhang, no data",
             "kind": "flow", "src": None},
    "LGVN": {"why": "No news: no 8-K since a Nov 27 officer change; a Dec 14 +23% spike faded; small-cap peers -5%",
             "kind": "no news", "src": "SEC EDGAR filing index (LGVN, Nov 27-Dec 22)"},
}
tk = {v["ticker"]: v["cik_str"] for v in json.load(open(root / "cache/13dg/company_tickers.json")).values()}
MOVES["CNXU"]["src"] = CNXU.format(cik=tk.get("CNXU", ""))
for t, v in MOVES.items():
    assert len(v["why"]) <= 110, (t, len(v["why"]))
    m[t] = dict(v, asof=TODAY)
json.dump(m, open(MH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES), "move notes:", len(MOVES))
