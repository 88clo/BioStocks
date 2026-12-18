"""Benchmarks brought to the best current competitor data (Dec 17 2026), from scripts/benchmark_check.py flags.
Trigger: PBLS (zolucatetide, desmoid) was benchmarked to nirogacestat's 41% ORR, ignoring Immunome's varegacestat
RINGSIDE Ph3 (ORR 56% vs 9%, PFS HR 0.16, p<0.0001, n=156; ASCO 2026; NDA filed, PDUFA Apr 28 2027).
The biggest miss across the coverage: J&J's Inlexzo (TAR-200, intravesical gemcitabine system) was approved Sep 9 2025 in
BCG-unresponsive NMIBC CIS with CR 82% (n=83; 51% of responders lasting >=12 months, FDA), yet CGON, IBRX, ENGN, RLMD and
TARA still used ANKTIVA's 62% as the bar.
Text only: benchmark / bench_short / threat (and one diff_detail). No odds, peak or call change here; those are listed
for PM judgement in data/benchmark-review-2026-12-17.json. Sources per ticker in that log. Idempotent."""
import json, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
path = sys.argv[1] if len(sys.argv) > 1 else str(root / 'data/data.json')
TAR = 'Inlexzo (TAR-200, J&J; approved Sep 2025) CR 82% (n=83), 51% of responders >=12 mo'
SET = {
 'PBLS': {
  'benchmark': 'Desmoid bar: varegacestat (IMNM) RINGSIDE Ph3 ORR 56% vs 9%, PFS HR 0.16 (n=156; PDUFA Apr 28 2027); nirogacestat (Ogsiveo, approved) DeFi ORR 41%, HR 0.29. Zolucatetide 72% ORR at 32 wk (13/18, >=450 mg, single-arm). Ph3 1H27.',
  'bench_short': 'Desmoid bar: varegacestat Ph3 ORR 56%, PFS HR 0.16 (filed); nirogacestat ORR 41% (approved); zolucatetide 72% (13/18, Ph1/2).',
  'threat': 'Two gamma-secretase inhibitors own the desmoid bar: nirogacestat (Ogsiveo, approved 2023, BID) and varegacestat (Immunome; Ph3 ORR 56%, HR 0.16; once daily, PDUFA Apr 28 2027). Zolucatetide must win on depth and tolerability (GSI diarrhea ~82%, ovarian toxicity) in a randomized Ph3; other Wnt programs are preclinical/Ph1.'},
 'IMNM': {
  'benchmark': 'Desmoid bar: nirogacestat (Ogsiveo, approved) DeFi ORR 41% vs 8%, PFS HR 0.29; varegacestat RINGSIDE ORR 56% vs 9%, PFS HR 0.16 (p<0.0001), tumor volume -83% median best change: the best Ph3 data in class.',
  'bench_short': 'Desmoid bar: nirogacestat ORR 41%, PFS HR 0.29; varegacestat RINGSIDE ORR 56% vs 9%, HR 0.16 (p<0.0001).',
  'threat': 'Nirogacestat (Ogsiveo, SpringWorks) - FDA-approved since Nov 2023, BID dosing, established adoption/payer coverage; varegacestat must displace the incumbent. Coming: Parabilis zolucatetide (direct beta-catenin, Ph1/2 ORR 72%, 13/18), Ph3 1H27.'},
 'CGON': {
  'benchmark': 'BCG-unresponsive CIS bar: ' + TAR + '; ANKTIVA CR ~62%; cretostimogene 75.5% CR, mDOR 27.9 mo.',
  'bench_short': 'BCG-unresponsive CIS bar: Inlexzo (TAR-200) CR 82% (approved); ANKTIVA 62%; cretostimogene 75.5%, mDOR 27.9 mo.',
  'threat': 'Inlexzo (TAR-200, J&J) approved Sep 2025 with the highest CR in class (82%); ANKTIVA approved in the same CIS indication since Apr 2024 with longer observed mDOR (45.4 vs 27.9 mo). Early: Relmada NDV-01 anytime CR 96% (n=23, Ph2).'},
 'IBRX': {
  'benchmark': 'BCG-unresponsive CIS bar: ' + TAR + '; ANKTIVA (approved) ~62% CR with long DOR; cretostimogene 75.5%. BCG-naive: +BCG 6-mo CR 85% vs 57%.',
  'bench_short': 'BCG-unresponsive CIS bar: Inlexzo (TAR-200) CR 82%; ANKTIVA ~62% (long DOR); cretostimogene 75.5%. BCG-naive: 6-mo CR 85% vs 57%.',
  'threat': 'J&J Inlexzo (TAR-200, approved Sep 2025, CR 82%), CG Oncology cretostimogene (75.5% CR, BLA rolling, Ph3 PIVOT-006 in intermediate-risk) and UroGen ZUSDURI (approved, commercial) all compete for bladder-sparing share; early: Relmada NDV-01 (CR 96%, n=23).'},
 'ENGN': {
  'benchmark': 'BCG-unresponsive CIS 12-mo durable-CR bar: Inlexzo (TAR-200) CR 82%, about 42% of patients still in CR at 12 mo; ANKTIVA 62%; cretostimogene 46% at 12 mo; EG-70 fades (~24% 12-mo CR) - below bar.',
  'bench_short': 'BCG-unresponsive CIS: Inlexzo (TAR-200) CR 82% (~42% at 12 mo); ANKTIVA 62%; cretostimogene 46% at 12 mo; EG-70 24% at 12 mo.',
  'threat': 'Inlexzo (TAR-200, approved), cretostimogene (CGON) and ANKTIVA all beat detalimogene on the 12-mo durability that drives label and reimbursement.'},
 'RLMD': {
  'benchmark': 'BCG-unresponsive CIS bar: ' + TAR + ' - also an intravesical gemcitabine; ANKTIVA 62%; cretostimogene 46% at 12 mo. NDV-01 (gem/doce) anytime CR 96% (n=23), 12-mo CR 77% (24/31): small n, to confirm.',
  'bench_short': 'BCG-unresponsive CIS bar: Inlexzo (TAR-200, intravesical gemcitabine) CR 82%; ANKTIVA 62%; NDV-01 96% (n=23, small).'},
 'TARA': {
  'benchmark': 'BCG-unresponsive CIS bar: Inlexzo (TAR-200, approved) CR 82%; cretostimogene 75.5% (46% at 12 mo); ANKTIVA 62%. TARA-002: 63% any time, 43% at 12 mo. BCG-naive: TARA-002 72% CR, ~55% at 12 mo.',
  'bench_short': 'BCG-unresponsive: Inlexzo CR 82%, cretostimogene 75.5%, ANKTIVA 62%; TARA-002 63% (43% at 12 mo). BCG-naive: TARA-002 72%.',
  'threat': 'Crowded NMIBC: Inlexzo (TAR-200, J&J, approved Sep 2025, CR 82%), ANKTIVA (IBRX, BCG-dependent), cretostimogene (CGON); early Relmada NDV-01 (96%, n=23). TARA-002 differentiation is BCG-sparing supply in BCG-naive, not superior efficacy.'},
 'TYRA': {
  'benchmark': 'FGFR3 IR-NMIBC CR bar: intravesical UGN-102/103 ~65-80%; cretostimogene PIVOT-006 (IR NMIBC, adjuvant) RFS HR 0.32 vs surveillance; TYRA-300 best CR 64% (initial, small n; single-lesion 75%). mUC bar: erdafitinib ORR ~36%; TYRA-300 50% (small n). Achondroplasia bar: Voxzogo (annualized growth velocity gain).'},
 'PTGX': {
  'benchmark': 'Oral psoriasis bar: envudeucitinib (Alumis, oral TYK2, NDA filed) ONWARD1/2 PASI-90 68%/62% at W24; deucravacitinib (Sotyktu) PASI-75 ~58%; icotrokinra PASI-90 50-55% at W16 (IGA 0/1 ~65-70%). Protagonist economics = royalties.',
  'bench_short': 'Oral PsO bar: envudeucitinib PASI-90 68%/62% (W24, filed); Sotyktu PASI-75 ~58%; icotrokinra PASI-90 50-55% (W16).',
  'threat': 'Injectable IL-23s (Skyrizi/Tremfya), oral TYK2s (Sotyktu approved; Alumis envudeucitinib filed) and other oral IL-23 entrants.'},
 'ALMS': {
  'threat': 'Deucravacitinib (BMS Sotyktu, approved TYK2, first to market) is the direct comparator; IL-17A/IL-23 biologics remain higher-efficacy options, and ultra-long-acting IL-23 ORKA-001 (Ph2a) reached PASI-90 87% / PASI-100 71% at W28 after two doses.'},
 'CTOR': {
  'threat': 'Mogamulizumab (Kyowa Kirin, Poteligeo) dominates Sezary/MF with NCCN 2A and deep reimbursement; lacutamab (Innate, anti-KIR3DL2) posted Sezary ORR 43% (TELLOMAK Ph2), Ph3 planned.'},
 'XNCR': {
  'benchmark': '2L+ ccRCC ORR bar: cabozantinib/lenvatinib-class ~40-53% (LITESPARK-011 belzutifan+lenvatinib 52.6%); casdatifan (Arcus, HIF-2a) +zimberelimab 1L cORR 50% (n=30); XmAb819 45.5% at 400 mcg/kg (n=11, early).'},
 'IMTX': {
  'threat': 'Lifileucel (Iovance) FDA-approved 2L+ melanoma since Feb 2024 with real-world adoption; anzu-cel ~1.5 yr behind on approval. Emerging TIL: amsoki-cel (Obsidian OBX-115) ORR 67% (10/15, Ph2).'},
 'IOVA': {
  'threat': 'Amtagvi is HLA-unrestricted with proven durability (5-yr OS 20%, mDOR 36.5 mo) vs anzu-cel (HLA-A*02:01+ only, ORR 56%, mDOR 14.6 mo, Ph3 PFS 1H27); next-gen TIL amsoki-cel (Obsidian OBX-115) ORR 67% (10/15, Ph2) targets the same slot.'},
 'REPL': {
  'threat': 'Lifileucel (Amtagvi, approved 2024) ORR ~31% with real-world uptake; coming: anzu-cel (Immatics) cORR 56%, Ph3 PFS 1H27; amsoki-cel (Obsidian) ORR 67% (n=15, Ph2). Tudriqev (RP1) was itself approved Aug 6 2026 after two prior CRLs.'},
 'NKTR': {
  'benchmark': 'AD bar: dupilumab EASI-75 ~44-51%; oral JAKs higher (upadacitinib EASI-75 ~70-80%, Measure Up 1/2); rezpeg differentiates on a Treg-boosting, durable-off-drug mechanism rather than peak efficacy.',
  'bench_short': 'AD bar: dupilumab EASI-75 ~44-51%; upadacitinib ~70-80%; rezpeg = durable off-drug Treg mechanism.'},
 'EVMN': {
  'benchmark': 'AD bar: dupilumab EASI-75 ~45-50% in Ph3 (~70% mean EASI reduction); oral JAKs higher (upadacitinib EASI-75 ~70-80%). EVO301 Ph2a: EASI-75 29% vs 9% pbo - below both; IL-18 mechanism unproven at Ph2b scale.',
  'bench_short': 'AD bar: dupilumab EASI-75 ~45-50%, upadacitinib ~70-80%; EVO301 29% (Ph2a).'},
 'BBTX': {
  'benchmark': 'Dupixent AD Ph3 Wk16: EASI-75 ~44-51% vs ~12-15% placebo, conjunctivitis ~8-10%; upadacitinib EASI-75 ~70-80% (oral JAK). Quarterly dosing and conjunctivitis-free durability are the bars; BBTX Ph1 W6 pbo-adj EASI-75 64% is very early.'},
 'GNLX': {
  'threat': 'Mirvetuximab (AbbVie) dominant in FRa+ PROC; relacorilant + nab-paclitaxel (Corcept) ROSELLA Ph3 OS HR 0.65 sets a randomized bar; no approved oncolytic virus in ovarian.'},
 'VSTM': {
  'threat': 'RevMed daraxonrasib/zoldonrasib and other G12D inhibitors set the PDAC bar (Tango vopimetostat + daraxonrasib ORR 82%, n=22, MTAP-del); SoC chemo remains 1L.'},
 'ADCT': {
  'threat': 'Roche glofitamab/mosunetuzumab + liso-cel (BMS) approved 2L with survival benefit; next-gen CAR-T ronde-cel (Lyell) 2L ORR 93%/CR 73% (ASH 2026); lonca arrives late, loses on OS.'},
}
SRC = {
 'PBLS': ['https://www.businesswire.com/news/home/20260530890115/en/Immunome-Announces-Detailed-Phase-3-RINGSIDE-Data-for-Varegacestat-in-Adults-with-Progressing-Desmoid-Tumors-at-the-2026-ASCO-Annual-Meeting', 'https://pharmacally.com/parabilis-zolucatetide-72-percent-response-rate-desmoid-tumors/'],
 'IMNM': ['https://www.businesswire.com/news/home/20260530890115/en/Immunome-Announces-Detailed-Phase-3-RINGSIDE-Data-for-Varegacestat-in-Adults-with-Progressing-Desmoid-Tumors-at-the-2026-ASCO-Annual-Meeting'],
 '_TAR200': ['https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-gemcitabine-intravesical-system-non-muscle-invasive-bladder-cancer'],
 '_UPA': ['Measure Up 1/2, Lancet 2021 (Guttman-Yassky et al.)', 'https://jamanetwork.com/journals/jamadermatology/fullarticle/2803775'],
 '_COVERED': 'Covered-peer numbers (ALMS, ORKA, IPHA, RCUS, OBX, CGON, RLMD, LYEL, TNGX, CORT) from their own efficacy fields in data.json',
}
if __name__ == '__main__':
    D = json.load(open(path)); n = 0
    for r in D:
        ch = SET.get(r['ticker'])
        if not ch: continue
        for k, v in ch.items():
            if r.get(k) != v: r[k] = v; n += 1
        if r['ticker'] == 'PBLS' and '74% ORR' in str(r.get('peak_basis') or ''):
            r['peak_basis'] = r['peak_basis'].replace('74% ORR', '72% ORR'); n += 1   # own data: 72.2% (13/18)
    json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('benchmarks patched:', n, 'fields')
