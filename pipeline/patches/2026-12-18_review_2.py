"""Dec 18 2026 full review, group 2 of 10 (ABSI AMRN BCYC CRBP FBIO IMVT MPLT PHAR SNDX UPB).
Protocol: each name built independently from its latest 10-Q / 8-K / press releases, then reconciled with our inputs.
Only real errors are changed; judgement differences under ~10 points of odds or ~30% of peak are left as they were.
Sources: ABSI Dec 15 interim PoC + Q3 release; AMRN Q3 8-K (Nov 2026); BCYC Q3 release; CRBP Q3 release (TEMPO-1, CRB-913);
FBIO Q3 release (parent cash $114.1M, no parent debt; Checkpoint/Sun 2.5% UNLOXCYT royalty); IMVT Nov 9 2026 D2T RA data and
FQ2 release; MPLT Q3 release (ZEPHYR, VISTA 2H27); PHAR Q3 6-K and Nov 30 CVID data; SNDX Q3 release (Niktimvo 50% profit
share, $22.6M in Q3; axatilimab IPF miss); UPB Q3 release."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
DAY = "2026-12-18"
def done(r, needle, out, dd, src):
    for e in r.get("cat_sched") or []:
        if needle.lower() in str(e.get("e", "")).lower():
            e.update({"st": "done", "out": out, "dd": dd, "src": src}); e.pop("note", None); e.pop("chk", None)
def prog(r, name, **k):
    P = [x for x in (r.get("programs") or []) if x.get("name") != name]; P.append(dict({"name": name}, **k)); r["programs"] = P

r = IX.get("ABSI")
if r:
    # $50K/yr is not a hair-loss price, and the old $2.5B was described as "risk-adjusted" and bundled endometriosis (Ph2 not started)
    r.update(net_price=8000, peak_sales=1.2e9,
             peak_basis="AGA (cash-pay): ~150K US+EU on a 2-3x/yr biologic at ~$8K net = $1.2B; endometriosis separate")
    r["val_note"] = ("Lead = ABS-201 in pattern hair loss: positive placebo-controlled interim at 300 mg (+30.6 hairs/cm2 at 26 wks), "
                     "odds 30%. Peak $1.2B at a cash-pay ~$8K/yr; endometriosis (Ph2 STORYLINE starts mid-2027) valued as its own program.")
    prog(r, "ABS-201 in endometriosis (Ph2 STORYLINE starts mid-2027)", kind="pipeline", stage="Phase 2", peak=1.0e9, pos=0.08, y=7)
r = IX.get("AMRN")
if r:
    r["call_reason"] = "Long as a cash story: {cash} of cash and no debt against a {cap} cap; Vascepa is genericized and declining (-20% y/y) but Q4 cash flow is guided positive. Risk: the strategic review spends the cash."
r = IX.get("BCYC")
if r:
    done(r, "Duravelo-2 randomized Ph2 data (additional", "superseded: converted to a randomized Ph2 in May 2026; survival data 2H 2027", "2026-11-04", "Q3 2026 release")
    prog(r, "Nuzefatide pevedotin (EphA2 BDC) in recurrent PDAC (Ph2, Orphan Drug)", kind="pipeline", stage="Phase 2", peak=5.0e8, pos=0.06, y=6)
r = IX.get("CRBP")
if r:
    # TEMPO-1 (n=250, randomized vs investigator's choice, ORR primary for accelerated approval) is registrational and dosing since Sep 2026
    r.update(stage="Phase 3", pos=0.30, ta="Cancer solid")
    r["val_note"] = ("Odds 18% -> 30%: CRB-701 is in a registrational randomized trial (TEMPO-1, ORR for accelerated approval) with ~40% "
                     "cORR in 2L OPSCC vs ~10-15% for chemo/cetuximab, Fast Track in OPSCC and cervical; still a single-agent ADC with no randomized data yet.")
    prog(r, "CRB-913 (peripheral CB1 inverse agonist, obesity; Ph1b -5% at 12 wks)", kind="pipeline", stage="Phase 1", peak=2.0e9, pos=0.04, y=8)
r = IX.get("FBIO")
if r:
    # consolidated cash/revenue include Journey Medical (DERM, separately listed) and Mustang: not Fortress's to value at 1.5x sales
    r.update(cash=1.141e8, debt=0.0, rev_q=0.0)
    r["cash_note"] = "Fortress + private subsidiaries $114.1M at Sep 30 2026 (consolidated $152.2M includes Journey $22.3M, Mustang $14.3M, Avenue $1.5M)"
    r["debt_note"] = "No parent-level debt after the Oaktree facility was repaid in Sep 2026; notes payable on the consolidated balance sheet sit in subsidiaries"
    r["val_note"] = ("Holding company valued on what Fortress owns: parent cash, plus royalties (2.5% of UNLOXCYT from Sun, ZYCUBO royalty, 3% of "
                     "dotinurad) and its Journey Medical stake. Consolidated revenue is Journey's, not Fortress's, so it is no longer capitalised.")
    prog(r, "Journey Medical stake + royalties (UNLOXCYT 2.5%, ZYCUBO, dotinurad 3%)", kind="marketed", royalty=True, peak=8.0e6, pos=1.0, yrs_left=8,
         note="Journey stake at ~25% of its market cap (~$24M) plus small royalties, expressed as ~$8M/yr for 8 yrs; judged")
r = IX.get("IMVT")
if r:
    done(r, "D2T RA Ph2 update", "Nov 9 2026: 600 mg met ACR20 at wk 28 (92.5% vs 75.6%, p=0.014) in a randomized withdrawal; 300 mg no separation; CDAI/SDAI not significant", "2026-11-09", "Immunovant Nov 9 2026 release")
    r.update(peak_sales=4.0e9, indication="Graves' disease; MG; CIDP; D2T RA (Sjogren's not advancing past Ph2; CLE dropped)",
             peak_basis="Graves'/MG/CIDP/D2T RA: ~45K treated US+EU x ~$90K = $4.0B (Sjogren's dropped Nov 2026)")
    r["call_reason"] = "D2T RA Ph2b was mixed (600 mg met ACR20 92.5% vs 75.6%; 300 mg flat; secondaries missed) and Sjogren's stops after Ph2; Graves'/MG registrational toplines 2027 carry the value."
r = IX.get("MPLT")
if r:
    # Cobenfy lists ~$22K/yr; a later entrant with about half KarXT's PANSS effect (-4.5 vs -8 to -10) will not net $25K
    r.update(net_price=15000, peak_sales=1.2e9, peak_basis="Schizophrenia: ~80K on a later M1/M4 agonist x ~$15K net (Cobenfy WAC ~$22K) = $1.2B")
    prog(r, "ML-007C-MA in Alzheimer's disease psychosis (VISTA Ph2, n~300, topline 2H 2027)", kind="pipeline", stage="Phase 2", peak=1.5e9, pos=0.10, y=6)
r = IX.get("PHAR")
if r:
    done(r, "pediatric APDS PDUFA + EU launch", "FDA approved the pediatric (4-11 yrs) label Sep 11 2026", "2026-09-11", "Pharming Q3 2026 6-K")
r = IX.get("SNDX")
if r:
    # Niktimvo (axatilimab, Incyte) 50% US commercial profit share was not valued; the Royalty Pharma liability that it services is in debt
    prog(r, "Niktimvo 50% US profit share (Incyte)", kind="marketed", royalty=True, peak=1.3e8, pos=0.95, yrs_left=10,
         note="Q3 2026 collaboration revenue $22.6M (~$90M/yr) on $67.4M Niktimvo sales (+47% y/y); ~$130M/yr average to Syndax judged")
    done(r, "Niktimvo (axatilimab) Ph2 topline in frontline cGVHD AND idiopathic", "IPF Ph2 (MAXPIRe) missed its primary; IPF dropped. cGVHD + ruxolitinib topline moved to 1Q27", "2026-11-02", "Syndax Q3 2026 release")
r = IX.get("UPB")
if r:
    r["val_note"] = ("The TSLP pathway is validated by Tezspire, and VALIANT cut exacerbations by 56%, in line with tezepelumab's Ph3, so 38% odds are fair for a Ph2 "
                     "asset that still needs Ph3s and funding beyond its runway through 2027. Peak $1.2B is ~30K patients at ~$40K net as a later TSLP entrant "
                     "dosed every 3-6 months. Approval ~5 years out: Ph3s start Q1 2027 and readout around 2029-30.")
for t in ("ABSI", "AMRN", "BCYC", "CRBP", "FBIO", "IMVT", "MPLT", "PHAR", "SNDX", "UPB"):
    if t in IX: IX[t]["inputs_reviewed"] = DAY
json.dump(D, open(p, "w"), ensure_ascii=False); print("review group 2 applied: 10 names")
