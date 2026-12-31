"""Dec 31 2026 daily run (prices to Dec 30). Idempotent.

AVXL  Dec 29 8-K Ex.99.1 (FY Sep-2026 results; 10-K same day): FDA did not agree with the proposed pediatric dose for the
      planned Rett Ph3 (exposure limits from nonclinical data); Rett start-up PAUSED with no timing, and the Fragile X Ph2a
      (IND cleared Oct) also paused until pediatric dosing is aligned. Early AD: ADME/DDI topline 1Q27, then an FDA meeting
      on dose titration and a Ph3 design; open to a partner. Cash $108.6M at Sep 30 (runway through FY2028), no debt;
      Q4 G&A $10.3M (proxy fight, legal). The guided Dec event (AD Ph3 design / Rett start) closed bad. Lead (early AD) odds
      unchanged: no new evidence on the lead. Stock -19% vs XBI Dec 30.
      Source: https://www.sec.gov/Archives/edgar/data/1314052/000173112226001574/e8146_ex99-1.htm
VANI  Dec 30 8-K Ex.99.1: ClearOne extended the Cortigent merger outside date by 30 days, Dec 28 2026 -> Jan 27 2027;
      closing still subject to regulatory approvals. Nothing changes value (Cortigent is a non-core BCI subsidiary).
      Source: https://www.sec.gov/Archives/edgar/data/1266806/000175392626002532/ex991_1.htm
APMD  Dec 22 8-K (items 5.02/5.05): 280G excise-tax gross-up plan for executives on a change in control; code of ethics
      restated. Routine governance; no input change. Source: https://www.sec.gov/Archives/edgar/data/1745648/000119312526515322/apmd-20261222.htm
CUVL  Dec 31 Appendix 3Y: director share purchase (lodged late). CRDL Dec 30: Nasdaq $1 bid-price deficiency notice
      (180 days to cure). SLGL Dec 30: name change to Sol-Gel Therapeutics, ticker unchanged; Jan 10 Dermatology Summit.
ALEC, QTTB  Dec 30 -15% / -12% vs XBI with no filing (EDGAR checked) or release: year-end selling. Inputs unchanged."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-31"

def ev(r, why):
    e = (r.get("inputs") or {}).get("events", "")
    if "Dec 31:" not in e:
        r["inputs"] = dict(r.get("inputs") or {}, events=(e + " Dec 31: " + why).strip())
    r["inputs_reviewed"] = TODAY

# ---- AVXL: Rett Ph3 and Fragile X Ph2a paused on FDA pediatric-dose feedback ----
SRC = "https://www.sec.gov/Archives/edgar/data/1314052/000173112226001574/e8146_ex99-1.htm"
r = IX["AVXL"]
for c in r.get("cat_sched") or []:
    if c.get("st") == "up" and "RS-005" in (c.get("e") or ""):
        c.update({"st": "done", "dd": "2026-12-29", "outcome": "bad", "src": SRC,
                  "out": "FY26 results: no AD Ph3 design yet; Rett Ph3 start paused (FDA rejected pediatric dose); Fragile X Ph2a paused"})
if not any("ADME/DDI" in (c.get("e") or "") for c in r["cat_sched"]):
    r["cat_sched"].append({"t": "1Q27", "e": "Blarcamesine ADME/DDI topline, then FDA meeting on early-AD dose titration and Ph3 design",
                           "k": 1, "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 3, "st": "up", "src": SRC})
r.update({
    "catalyst": "Blarcamesine ADME/DDI topline (1Q27) and FDA meeting on an early-AD Ph3 design; Rett and Fragile X paused on pediatric dosing",
    "nc": "1Q27 ADME/DDI topline and FDA meeting on the early-AD Ph3",
    "cat_date": "2027-03-31", "cat_lab": "1Q27",
    "next_cat": {"lab": "1Q27", "d": "2027-03-31", "s": "2027-01-01",
                 "e": "Blarcamesine ADME/DDI topline, then FDA meeting on early-AD dose titration and Ph3 design", "k": 1, "n": 1},
    "stage_full": ("Phase 2/3 data only; EMA MAA withdrawn Mar 25 2026 after a negative CHMP opinion. US early-AD path: ADME/DDI studies "
                   "done, topline 1Q27, then an FDA meeting on dose titration and a Ph3 design (no start date; partner sought). Rett Ph3 "
                   "start-up paused Dec 2026 after FDA rejected the proposed pediatric dose; Fragile X Ph2a (IND cleared Oct 2026) paused "
                   "too. Cash $108.6M at Sep 30 2026, no debt, runway through FY2028. CEO Terrie Kellmeyer (Nov 2026)."),
    "cash_note": "$108.6M cash and equivalents at Sep 30 2026 (FY2026 10-K, Dec 29 2026); no debt; runway through FY2028",
    "call_reason": ("Cash value: {cash} and no debt against a {cap} cap; blarcamesine needs a new US Phase 3 (no design yet) and "
                    "the Rett and Fragile X trials are paused on FDA pediatric-dose feedback, so we value it on cash less burn."),
    "pitch": ("The EMA application was withdrawn, the US early-AD Ph3 has no design yet, and FDA rejected the Rett pediatric dose "
              "(Dec 29), pausing the Rett Ph3 and the Fragile X Ph2a."),
    "pitch_concise": "No US AD Ph3 design yet; Rett and Fragile X trials paused after FDA rejected the pediatric dose (Dec 29).",
    "ol_sum": "FDA rejected the pediatric dose for the Rett Phase 3, so the Rett and Fragile X trials are paused; the Alzheimer's path waits on 1Q27 pharmacology data.",
    "ol_asof": TODAY,
    "sci_risk": ("Needs a new US confirmatory Ph3 after regulators rejected the subgroup data; EU path closed; FDA has not accepted "
                 "the pediatric dose, so the Rett and Fragile X programs are paused."),
})
ev(r, "FY26 results: Rett Ph3 and Fragile X Ph2a paused after FDA rejected the pediatric dose; AD ADME/DDI topline 1Q27; cash $108.6M at Sep 30.")

# ---- VANI: Cortigent merger outside date extended ----
SRC = "https://www.sec.gov/Archives/edgar/data/1266806/000175392626002532/ex991_1.htm"
r = IX["VANI"]
if not any("Cortigent" in (c.get("e") or "") for c in r["cat_sched"]):
    r["cat_sched"].append({"t": "Jan 27", "e": "Cortigent (BCI subsidiary) merger into ClearOne closes, or outside date lapses",
                           "s": "2027-01-01", "d": "2027-01-27", "lab": "Jan 27", "p": 1, "st": "up", "src": SRC})
inp = r.setdefault("inputs", {})
inp["events"] = inp.get("events", "").replace("Cortigent-ClearOne merger pending.", "Cortigent-ClearOne merger pending (outside date extended to Jan 27 2027).")
ev(r, "Cortigent merger outside date extended Dec 28 -> Jan 27 2027; still needs regulatory approvals; no value change.")

for t, why in [("APMD", "Dec 22 8-K: executive 280G gross-up plan on a change in control; code of ethics restated; routine."),
               ("CUVL", "Dec 31 Appendix 3Y: director share purchase; routine."),
               ("CRDL", "Dec 30 Nasdaq $1 bid-price deficiency notice (180 days to cure); no value change."),
               ("SLGL", "Dec 30 name change to Sol-Gel Therapeutics (ticker unchanged); routine."),
               ("ALEC", "Dec 30 -15% vs XBI with no filing or release; year-end selling."),
               ("QTTB", "Dec 30 -12% vs XBI with no filing or release; Q4 FDA-discussion update still pending.")]:
    ev(IX[t], why)

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched AVXL VANI; signed off APMD CUVL CRDL SLGL ALEC QTTB")

TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "VANI|2026-12-30|M&A": ("no change", "Spin-off of its brain-implant unit gets 30 more days (to Jan 27); no effect on value"),
    "AVXL|2026-12-30|price shock": ("updated", "-19%: FDA rejected the Rett child dose, so Rett and Fragile X trials are paused"),
    "ALEC|2026-12-30|price shock": ("no change", "-15% in a day with no filing or news; year-end selling, short stands"),
    "APMD|2026-12-30|filing, no press release (items 5.02,5.05)": ("no change", "Executive tax gross-up if the company is sold; housekeeping, PDUFA Feb 28 is the test"),
    "CUVL|2026-12-31|listing notice": ("no change", "A director bought shares; small, nothing new on the vitiligo miss"),
    "CRDL|2026-12-30|listing notice": ("no change", "Below-$1 Nasdaq notice, 180 days to fix; cash is thin, view unchanged"),
    "QTTB|2026-12-30|price shock": ("no change", "-12% in a day with no filing or news; FDA-talks update still due"),
    "SLGL|2026-12-30|listing notice": ("no change", "Renamed Sol-Gel Therapeutics, same ticker; NDA due Q2 2027 is the test"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES))
