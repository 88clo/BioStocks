"""Dec 18 2026 full review, group 5 (AGMB ARTV BLTE DERM GLSI IRWD NKTX PYXS SRZN VSTM): each name rebuilt from primary sources
(Q3 2026 releases / 10-Qs / 8-Ks) before comparing with our inputs; only real errors are changed. Agreed as is: DERM, NKTX.
Sources:
  AGMB  H1 2026 results (finviz 378876); NOV-ERA first patient dosed Oct 13 2026; STENOVA OLE 48-wk data (RTTNews 3695763)
  ARTV  Artiva/Pinnacle merger (Dec 2026): ~$240M dividends to Artiva holders, 2.2% of the combined company, CVR (panabee; finviz 432653)
  BLTE  DRAGON Ph3 (35.7% slower lesion growth, p=0.0033); NDA accepted, priority review, PDUFA Feb 12 2027, no AdCom; PHOENIX (GA) enrolled 530
  GLSI  FLAMINGO-01 update Jul 20 2026 (design HR 0.55; Ph2b n=96 subgroup); cash ~$6-9M
  IRWD  Q3 2026 (Nov 5): LINZESS US $324.9M, adj. EBITDA guide >$350M, revolver $325M; Medicare MFP $136/month from Jan 1 2027;
        generics from 2029 (settlements); apraglutide STARS-2 ongoing, filing 2029
  PYXS  Q3 2026: cash $57.0M at Sep 30 + Oct 1 offering ~$110M gross; MICVO 36% cORR mono (n=33) 2L+ HNSCC; 1L + pembro 70%/50% (n=22, Dec 15)
  SRZN  Q3 2026: cash $100.4M, pro forma ~$220.3M after the Oct tranche ($95.1M) and ATM ($29.8M)
  VSTM  Q3 2026: AVMAPKI FAKZYNJA $24.0M (+114%); VS-7375 41% cORR 2L+ G12D PDAC (n=22); TARGET-D 301 1L PDAC Ph3 aligned with FDA"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
pt = root / "data/theses.json"; T = json.load(open(pt))
def th(t, **k): T.setdefault("theses", {}).setdefault(t, {}).update(k)
def done(r, match, out, dd, src):
    for e in r.get("cat_sched") or []:
        if match in (e.get("e") or ""): e.update(st="done", out=out, dd=dd, src=src); e.pop("note", None)
R = "2026-12-18"

r = IX["AGMB"]  # price/pool were orphan-style ($140K, 14K pts) -> orphan cost category; FSCD is a GI-specialist market
r.update(prevalence=700000, net_price=60000, peak_basis="FSCD ~700K US+EU (~30% of Crohn's); ~33K treated x $60K net (IBD-like price) = $2B")
done(r, "STENOVA OLE", "48-wk OLE: 97% clinical remission (uncontrolled, open-label)", "2026-10-01", "RTTNews 3695763")
done(r, "NOV-ERA Ph2b initiation", "First patient dosed in NOV-ERA Ph2b (>320 pts, placebo-controlled, wk-24 passability)", "2026-10-13", "Agomab PR Oct 13 2026")

r = IX["ARTV"]  # value to holders is now set by the merger terms, not by liquidating the full cash balance
r.update(cash=2.6e8, debt=0.0, cash_note="Pinnacle merger: ~$240M dividends to Artiva holders + 2.2% of the merged company (~$20M at the deal's $20M Artiva value); the rest of Artiva's cash stays in the merged company. CVR on legacy assets not valued.",
         call_reason="Value to holders is set by the Pinnacle merger: ~$240M of dividends plus 2.2% of the merged company and a legacy-asset CVR, against a {cap} cap. Closing 1H 2027.",
         catalyst="Pinnacle merger: ~$200M dividend within 45 days, ~$40M more before closing (1H 2027)")
th("ARTV", th_view=r["call_reason"], th_miss="The dividends (~$240M) plus 2.2% of the combined company are worth a little more than the {cap} cap; the CVR is a free option.")

r = IX["BLTE"]  # Stargardt (filed, priority review) and GA (Ph3 ongoing) were one lead at GA-like odds: split them
r.update(indication="Stargardt disease type 1 (NDA, PDUFA Feb 12 2027); geographic atrophy valued as a separate program",
         prevalence=80000, net_price=120000, peak_sales=1.4e9, pos=0.8,
         peak_basis="Stargardt ~80K US+EU, first therapy; ~12K treated x $120K net = $1.4B",
         val_note="Split: Stargardt is filed (DRAGON 36% slower lesion growth, p=0.0033; priority review, PDUFA Feb 12 2027, no AdCom) at 80% (no visual-acuity benefit yet; 4 of 69 stopped for visual side effects). Geographic atrophy (PHOENIX Ph3, n=530, readout 2027) is a separate program at 25%: oral visual-cycle drugs have failed in GA before (emixustat).",
         programs=[{"name": "Tinlarebant in geographic atrophy (PHOENIX Ph3, n=530, readout 2027)", "peak": 2.5e9, "pos": 0.25, "y": 3, "stage": "Phase 3", "kind": "pipeline"}])

r = IX["GLSI"]  # odds 49% on a Ph3 built on a 96-patient Ph2b subgroup; peak priced too narrow for the expanded (all-HLA) label
r.update(pos=0.25, prevalence=30000, net_price=60000, peak_sales=4.0e8,
         peak_basis="HER2+ residual disease after neoadjuvant ~30K/yr US+EU; ~7K treated x $60K course = $0.4B",
         val_note="25% odds: FLAMINGO-01 rests on a 96-patient Ph2b whose 80% recurrence cut was in a post-hoc subgroup; design HR loosened 0.3 -> 0.55. Peak widened as non-HLA-A*02 patients were added. Cash ~$6M with $2-4M quarterly burn: financing first.",
         call_reason="Short: a Ph3 built on a small post-hoc Ph2b subgroup, ~$6M of cash, priced at {cap}.")
th("GLSI", th_view=r["call_reason"])

r = IX["IRWD"]  # LINZESS was valued at 3x sales despite the 2027 Medicare price and 2029 generics; apraglutide odds/peak inconsistent
r.pop("book_add", None)
r.update(modality="Peptide", pos=0.4, peak_sales=6.0e8, net_price=300000, prevalence=18000,
         peak_basis="SBS-IF ~18K US+EU; ~2K on weekly apraglutide x $300K (Gattex-like net) = $0.6B",
         programs=[{"name": "LINZESS US profit share (with AbbVie)", "kind": "marketed", "peak": 2.2e8, "pos": 1.0, "royalty": True, "yrs_left": 3, "rev": 5.2e8,
                    "note": "2026 adj. EBITDA >$350M; Medicare max fair price $136/month from Jan 2027 and generics from 2029 -> ~$220M/yr to Ironwood for ~3 years"}],
         val_note="LINZESS valued as a cash stream (~$220M/yr for ~3 years: Medicare negotiated price from 2027, generics 2029), not 3x sales. Apraglutide 40%: STARS met its primary endpoint, FDA asked for a confirmatory STARS-2 (filing 2029); third weekly GLP-2 entrant, $0.6B peak.")

r = IX["PYXS"]  # cash missed the Oct 1 offering although market cap counts its shares; combination data met our own cover trigger
r.update(cash=1.59e8, cash_note="$57.0M at Sep 30 + ~$102M net from the Oct 1 2026 offering ($110M gross); milestone warrants (~$172.6M) not counted",
         ta="Cancer solid", pos=0.2,
         val_note="20% odds: 36% cORR / 6.2-mo PFS mono in 2L+ HNSCC (n=33) and 70% / 50% with pembrolizumab in 1L (n=22, Dec 15), vs ~10-15% for standard 2L care; Ph3 (n~500, ORR + OS) aligned with FDA/EMA, start mid-2027. Petosemtamab is years ahead.",
         call_reason="MICVO: 36% response alone in 2L+ head and neck cancer and 50-70% with pembrolizumab in 1L (n=22); Ph3 aligned, start mid-2027; {cash} of cash after the October raise.")
th("PYXS", th_view=r["call_reason"], th_cat="EOP2 dose feedback (Q1 2027) and Ph3 start (mid-2027). The first-line combination held 50-70% responses in 22 patients (Dec 15).")

r = IX["SRZN"]  # intravitreal anti-VEGF-class drug priced at $100K (orphan cost category); cash missed the Oct tranche
r.update(net_price=15000, prevalence=1800000, cash=2.203e8,
         cash_note="Pro forma: $100.4M at Sep 30 + $95.1M Oct private-placement tranche + $29.8M ATM (Q3 release); share count after the tranche to confirm on the next 10-Q",
         peak_basis="DME + wet AMD on anti-VEGF ~1.8M US+EU; ~4% for a late Wnt entrant x $15K/yr = $1B")

r = IX["VSTM"]  # VS-7375 (Ph1/2) was valued as an approved launch ramping now; AVMAPKI is the approved product
r.pop("pos_comm", None)
r.update(stage="Phase 2", yrs_appr=4, pos=0.3,
         programs=[{"name": "AVMAPKI FAKZYNJA CO-PACK (recurrent KRAS-mutant LGSOC)", "kind": "marketed", "peak": 1.5e8, "pos": 0.85, "rev": 1.0e8,
                    "note": "Q3 2026 $24.0M (+114%), refill-driven; RAMP 301 confirmatory readout mid-2027"}],
         val_note="VS-7375 (KRAS G12D) valued as a pipeline drug: 41% cORR in 2L+ G12D pancreatic (n=22), 43% in 2L+ NSCLC; 1L PDAC Ph3 (TARGET-D 301) aligned with FDA, approval ~2030, 30%. AVMAPKI (approved, LGSOC) valued separately at a $150M peak.")

for t in ["AGMB", "ARTV", "BLTE", "DERM", "GLSI", "IRWD", "NKTX", "PYXS", "SRZN", "VSTM"]: IX[t]["inputs_reviewed"] = R
json.dump(D, open(p, "w"), ensure_ascii=False); json.dump(T, open(pt, "w"), ensure_ascii=False, indent=1)
print("review group 5 applied: 8 names changed, DERM and NKTX agreed")
