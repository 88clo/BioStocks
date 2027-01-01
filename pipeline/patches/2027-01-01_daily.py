"""Jan 1 2027 daily run (prices to Dec 31). Idempotent.

EOLS  Dec 29 8-K Ex.99.1: FDA approved Evolysse Sculpt (HA gel, cheek augmentation; 24-month pivotal, non-inferior to
      Restylane Lyft at 6 months); US launch planned early 2027. The guided Q4 event closed good. Peak unchanged: the $475M
      (2028 outlook midpoint) already assumed Sculpt. Dec 31 Item 1.01/2.03 (same 8-K): BioPharma Credit term loan amended;
      $50M of the expiring $100M undrawn commitment extended to Dec 31 2027; $2.0M amendment fee; two-year make-whole on the
      existing $150.0M loan; rate and maturity unchanged. Debt unchanged (nothing drawn).
      Source: https://www.sec.gov/Archives/edgar/data/1570562/000157056226000089/a8k1226ex991.htm and eols-20261229.htm
OCS   Dec 31 6-K Ex.99.1: licaminlimab PREDICT-1 (dry eye, n=176, ~2/3 TNFR1 genotype-positive) missed its primary endpoint
      (Day-29 ocular discomfort in genotype-positive) and the key secondary (overall population); well tolerated. Oculis now
      focuses on privosegtor (PIONEER: optic neuritis, acute MS relapses, NAION; milestones 2027-28); runway into 2030.
      Licaminlimab program -> failed, not valued (as OCS-01). Lead odds unchanged: no new evidence on privosegtor.
      Source: https://www.sec.gov/Archives/edgar/data/1953530/000119312526516440/ocs-ex99_1.htm
VANI  Dec 30 8-K Ex.99.1: Nasdaq approved the initial listing of the combined ClearOne-Cortigent company (ticker CRGT);
      closing still subject to customary conditions; no date. No value change (Cortigent is a non-core BCI unit).
      Source: https://www.sec.gov/Archives/edgar/data/1266806/000175392626002556/ex991_1.htm
DERM  Dec 25 amendment (8-K Dec 31): Maruho's Rapifort/Qbrexza license extended to mainland China; $7.5M upfront paid
      Dec 28, double-digit tiered royalties above sales thresholds. Small (~2% of the cap); cash left at the Q3 balance,
      the payment shows in the 10-K. Source: https://www.sec.gov/Archives/edgar/data/1867066/000110465926141866/tm2632956d1_8k.htm
VRCA  (move note) +29% vs XBI Dec 17-31 (+15% Dec 29) with no SEC filing since Nov 16: run-up into the Q1 2027 COVE-2
      common-warts Ph3 topline (both Ph3s fully enrolled, Dec 3)."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2027-01-01"

def ev(r, why):
    e = (r.get("inputs") or {}).get("events", "")
    if "Jan 1 2027:" not in e:
        r["inputs"] = dict(r.get("inputs") or {}, events=(e + " Jan 1 2027: " + why).strip())
    r["inputs_reviewed"] = TODAY

# ---- EOLS: Evolysse Sculpt approved; loan commitment extended ----
SRC = "https://www.sec.gov/Archives/edgar/data/1570562/000157056226000089/a8k1226ex991.htm"
SRC_8K = "https://www.sec.gov/Archives/edgar/data/1570562/000157056226000089/eols-20261229.htm"
r = IX["EOLS"]
for c in r.get("cat_sched") or []:
    if c.get("st") == "up" and "Sculpt FDA approval" in (c.get("e") or ""):
        c.update({"st": "done", "dd": "2026-12-29", "outcome": "good", "src": SRC,
                  "out": "FDA approved Evolysse Sculpt (cheek augmentation); US launch early 2027"})
        c.pop("note", None)
if not any("Sculpt US launch" in (c.get("e") or "") for c in r["cat_sched"]):
    r["cat_sched"].append({"t": "1Q27", "e": "Evolysse Sculpt US launch (early 2027)", "k": 1, "s": "2027-01-01",
                           "d": "2027-03-31", "lab": "1Q27", "p": 3, "st": "up", "src": SRC})
if not any("FY2026 results" in (c.get("e") or "") for c in r["cat_sched"]):
    r["cat_sched"].append({"t": "Mar '27", "e": "FY2026 results and 2027 guidance (vs FY26 guide $330-337M)", "k": 1,
                           "s": "2027-02-20", "d": "2027-03-10", "lab": "early Mar '27", "p": 3, "st": "up",
                           "note": "date not announced; Evolus reports FY results late Feb / early Mar"})
r.update({
    "catalyst": "Evolysse Sculpt US launch (early 2027) and FY2026 results / 2027 guidance (~early Mar 2027)",
    "cat_timing": "Q1 2027", "cat_date": "2027-03-10", "cat_lab": "1Q27",
    "next_cat": {"lab": "1Q27", "d": "2027-03-31", "s": "2027-01-01", "e": "Evolysse Sculpt US launch (early 2027)", "k": 1, "n": 1},
    "nc": "1Q27 Evolysse Sculpt US launch; FY26 results ~early Mar",
    "stage_full": ("Commercial Jeuveau + Evolysse HA fillers (Form, Smooth, and Sculpt approved Dec 29 2026 for cheek "
                   "augmentation; US launch early 2027). Q3 2026 revenue $78.0M (+13% YoY); FY2026 guidance $330-337M; "
                   "Profhilo US license (IBSA, Jul 2026)."),
    "debt_note": ("$150.0M BioPharma Credit term loan; Dec 31 2026 amendment extended $50M of undrawn commitments to Dec 31 2027 "
                  "(the other $50M lapsed), $2.0M fee, two-year make-whole; rate and maturity unchanged"),
    "call_reason": ("Q3 revenue $78.0M (+13%), fourth positive adjusted-EBITDA quarter; FY26 $330-337M and 2028 $450-500M "
                    "reaffirmed; Evolysse Sculpt approved Dec 29, launching early 2027."),
    "pitch": "Revenue grew 13% to $78.0M with positive adj. EBITDA, FY guide $330-337M, and Evolysse Sculpt approved Dec 29 (launch early 2027).",
    "pitch_concise": "Revenue +13% to $78.0M, positive adj. EBITDA; Evolysse Sculpt approved Dec 29, launching early 2027.",
})
ev(r, "Evolysse Sculpt FDA approval Dec 29 (launch early 2027; peak already assumed it); $50M undrawn loan commitment extended to Dec 2027, $2M fee.")

# ---- OCS: licaminlimab PREDICT-1 failed; all-in on privosegtor ----
SRC = "https://www.sec.gov/Archives/edgar/data/1953530/000119312526516440/ocs-ex99_1.htm"
r = IX["OCS"]
for c in r.get("cat_sched") or []:
    if c.get("st") == "up" and "PREDICT-1" in (c.get("e") or ""):
        c.update({"st": "done", "dd": "2026-12-31", "outcome": "bad", "src": SRC,
                  "out": "PREDICT-1 FAILED: primary (genotype+) and key secondary (all) missed; dry eye dropped"})
for pr in r.get("programs") or []:
    if pr.get("name") == "Licaminlimab":
        for k in ("odds_ev", "pos_fw", "pos_chain", "pos_base", "stage", "y", "pool_key"):
            pr.pop(k, None)
        pr.update({"peak": 0, "pos": 0,
                   "note": "PREDICT-1 dry-eye trial failed Dec 31 2026 (primary and key secondary missed); company refocused on privosegtor; not valued"})
r.update({
    "catalyst": "Privosegtor PIONEER-1 (optic neuritis, SPA) last patient by end 2027; acute MS relapse and NAION milestones 2027-28",
    "nc": "2H27 Privosegtor PIONEER-1 (optic neuritis) last patient enrolled",
    "next_cat": {"lab": "2H27", "d": "2027-12-31", "s": "2027-07-01", "e": "Privosegtor PIONEER-1 (optic neuritis, SPA) last patient enrolled", "k": 0, "n": 1},
    "moa": "Privosegtor: neuroprotective peptoid for acute optic neuropathies (optic neuritis, NAION) and acute MS relapses, BTD+PRIME. Licaminlimab (anti-TNF-\u03b1 eye drop, dry eye) failed PREDICT-1 Dec 31 2026.",
    "diff_detail": ("High \u2014 privosegtor has Breakthrough Therapy + PRIME designation; acute optic neuropathies (optic neuritis, "
                    "NAION) have no approved neuroprotective therapy. The second pillar (licaminlimab, dry eye) failed Dec 31 2026."),
    "stage_full": ("Phase 3 PIONEER-1 (acute optic neuritis, SPA) enrolling in US/EU; FDA BTD, EMA PRIME. Acute MS relapse IND "
                   "cleared Nov 2026. Licaminlimab dry-eye PREDICT-1 failed Dec 31 2026; OCS-01 failed in DME Jun 2026. "
                   "Runway into 2030 (Dec 31 2026 release)."),
    "val_note": ("Peak $600M; odds from the framework (Ph3 base, SPA and a small Ph2 up, neuroprotection's failures down). "
                 "OCS-01 (DME) and licaminlimab (dry eye) both failed and are not valued."),
    "call_reason": ("After OCS-01 failed in DME and licaminlimab in dry eye (Dec 31), privosegtor is the whole company: Breakthrough "
                    "designation and Ph2 signals in acute optic neuritis (+18 letters of low-contrast acuity, lower NfL and GFAP), "
                    "but the price reflects most of that."),
})
ev(r, "Licaminlimab PREDICT-1 (dry eye) failed Dec 31: program set to zero; refocus on privosegtor, runway into 2030; lead odds unchanged.")

# ---- VANI: combined ClearOne-Cortigent listing approved ----
SRC = "https://www.sec.gov/Archives/edgar/data/1266806/000175392626002556/ex991_1.htm"
r = IX["VANI"]
for c in r.get("cat_sched") or []:
    if c.get("st") == "up" and "Cortigent" in (c.get("e") or ""):
        c["note"] = "Dec 30: Nasdaq approved listing of the combined company (CRGT); closing date not yet set"
ev(r, "Nasdaq approved the combined ClearOne-Cortigent listing (CRGT) Dec 30; closing still pending; no value change.")

# ---- DERM: Maruho license expanded to China ----
ev(IX["DERM"], "Dec 25 Maruho license for Rapifort/Qbrexza expanded to China: $7.5M upfront (paid Dec 28) + double-digit tiered royalties; small, cash left at Q3.")

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched EOLS OCS; signed off VANI DERM")

TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "EOLS|2026-12-31|FDA": ("updated", "Sculpt filler approved on time, launch early 2027; $475M peak already counted it"),
    "OCS|2026-12-31|data": ("updated", "Dry-eye trial failed; that $500M side program goes to zero, optic-neuritis drug is all"),
    "VANI|2026-12-31|M&A": ("already in", "Nasdaq OK'd listing for its brain-implant unit's merger; no effect on value"),
    "DERM|2026-12-31|partnership": ("no change", "$7.5M upfront for China rights to a sweat drug, ~2% of the cap; long stands"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES))

MH = root / "data/move-notes-hand.json"; m = json.load(open(MH))
m["VRCA"] = {"why": "Dec 29 +15% with no filing since Nov 16: run-up into the Q1 2027 COVE-2 common-warts Ph3 topline",
             "kind": "flow", "src": "https://www.rttnews.com/3720431/verrica-vrca-advances-ycanth-warts-program-with-2027-data-ahead-stock-jumps-15.aspx",
             "asof": TODAY}
assert len(m["VRCA"]["why"]) <= 110
json.dump(m, open(MH, "w"), ensure_ascii=False)
print("move note: VRCA")
