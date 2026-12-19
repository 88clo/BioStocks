"""Dec 18 2026, wave 2 group a5: odds framework evidence for AGIO ARDX BLSM DNLI IMCR LKFT OCUL RIGL SYRE VXRT.
Every unapproved lead and judged pipeline program gets cited evidence (odds_ev); approved leads keep judged launch
odds with pos_comm_why. Where the framework and the old judged pos differed by >10 points the framework was checked
against the filings and accepted (no override was needed: the old numbers lacked a cited basis). Run
scripts/odds_framework.py after this patch (it sets pos := pos_fw). Idempotent.

Framework results (old judged -> framework):
- AGIO mitapivat SCD sNDA (Filed): 80% -> 88%. Filed base 94%, x surrogate (Hb accelerated path) x small effect
  (pain-crisis co-primary missed) x REMS/hepatocellular-injury label question.
- BLSM BH-30643 (Ph1/2): 30% -> 20%. Validated target, C797S-selected, FDA agreed RP2D + single-arm pivotal; single-arm only.
- DNLI zafinofusp alfa (pivotal Ph1/2 met primary, BLA 2027): 65% -> 88%. Same TV platform + CSF-HS surrogate gave
  AVLAYAH accelerated approval (Mar 2026). Framed as pivotal stage with a positive (open-label, biomarker) readout.
- IMCR TEBE-AM 35% -> ~53% (tebentafusp already won an OS Ph3 in uveal melanoma); brenetafusp 30% -> ~35%
  (1L add-on-to-PD-1 melanoma Ph3s mostly failed). KIMMTRAK launch odds made explicit (95%).
- LKFT gamgertamig: 30% -> 20%. Company calls the ITP/AIHA studies Phase 1/2 (Dec 13 release); stage set to Ph1/2.
  Responses are large on objective endpoints but single-arm, ~30 patients, short follow-up.
- OCUL AXPAXLI: 75% -> 82%. One SPA pivotal (SOL-1 superiority) + pre-NDA alignment; second trial SOL-R reads 2028.
- SYRE lead 37% -> 30%; SPY002 / SPY003 30% (unchanged). Validated targets, open-label Part A only.
- VXRT norovirus 5% -> ~8%; Dynavax COVID stream 30% (unchanged).
Factual fixes:
- SYRE cash $1,071.9M (Sep 30) -> $1,467.9M pro forma: the share count (94.97M at Oct 27) already includes the October
  offering (4.74M sh, $378.0M net) and $18.0M ATM, but the cash did not (Q3 release / 10-Q). Call reason said TL1A
  "failed in RA": SPY072 met its RA primary but was dropped (too small); it missed in PsA and axSpA (Q3 release).
- VXRT: Dec 15 2026 norovirus license to Medigen (Taiwan/Korea/SE Asia; $2M equity in lieu of upfront, up to ~$100M
  milestones, royalties) was missing (8-K Dec 16).
- BLSM: end-of-Ph1 FDA meeting row still 'up'; FDA alignment on 50 mg BID RP2D and SOLARA-2 was announced Nov 12.
- DNLI: duplicate 'AVLAYAH revenue ramp' row removed.
- OCUL thesis catalyst still said NDA Q4 2026 (rolling NDA continues into 2027); LKFT pitch quoted pre-ASH abstract.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
R = "2026-12-18"

S_AGIO_Q3 = "https://www.sec.gov/Archives/edgar/data/1439222/000143922226000129/agio-110526xfyxex991earnin.htm"
S_AGIO_10Q = "https://www.sec.gov/Archives/edgar/data/1439222/000143922226000131/agio-20260930.htm"
S_AGIO_RISE = "https://www.fiercepharma.com/pharma/agios-fda-its-pyrukynd-sickle-cell-disease-despite-mixed-phase-3-win-sending-shares-plunging"
S_BLSM_Q3 = "https://www.sec.gov/Archives/edgar/data/1839970/000119312526458447/d389211dex991.htm"
S_BLSM_WCLC = "https://www.sec.gov/Archives/edgar/data/1839970/000119312526391328/"
S_DNLI_DEC7 = "https://www.sec.gov/Archives/edgar/data/1714899/000171489926000123/ex9912026pressrelease12726.htm"
S_IMCR_Q3 = "https://www.sec.gov/Archives/edgar/data/1671927/000167192726000034/pressrelease-q32026.htm"
S_ECHO301 = "https://pubmed.ncbi.nlm.nih.gov/31221619/"
S_PIVOT = "https://pubmed.ncbi.nlm.nih.gov/37651676/"
S_LKFT_ASH = "https://www.sec.gov/Archives/edgar/data/1421876/000117184326008022/exh_991.htm"
S_OCUL_Q3 = "https://www.sec.gov/Archives/edgar/data/1393434/000110465926124151/tm2629079d2_ex99-1.htm"
S_SYRE_Q3 = "https://www.sec.gov/Archives/edgar/data/1636282/000163628226000132/spyre-20260930xexx991pd.htm"
S_SYRE_10Q = "https://www.sec.gov/Archives/edgar/data/1636282/000163628226000131/syre-20260930.htm"
S_RIGL_ASH = "https://www.sec.gov/Archives/edgar/data/1034842/000103484226000064/rigl-ex991prr289datapresen.htm"
S_VXRT_LIC = "https://www.sec.gov/Archives/edgar/data/72444/000143774926039961/vxrt20261214_8k.htm"
S_VXRT_Q3 = "https://www.sec.gov/Archives/edgar/data/72444/000143774926035275/"
S_HLVX = "https://www.fiercebiotech.com/biotech/takeda-spinout-hillevax-sees-stock-sink-80-after-norovirus-vaccine-flunks-phase-2-trial"

def ev(f, why, src, lr=None):
    e = {"f": f, "why": why, "src": src}
    if lr is not None: e["lr"] = lr
    return e

def prog(r, prefix):
    for x in r.get("programs") or []:
        if str(x.get("name", "")).startswith(prefix): return x
    raise KeyError(f"{r['ticker']}: no program {prefix}")

# AGIO: mitapivat SCD sNDA, PDUFA Feb 1 2027
r = IX["AGIO"]
r["odds_ev"] = [
    ev("surrogate_risk", "SCD sNDA rests on Hb response (40.6% vs 2.9%), an accelerated-approval surrogate", S_AGIO_RISE),
    ev("small_effect", "RISE UP missed the sickle-cell pain-crisis co-primary (not significant)", S_AGIO_RISE),
    ev("safety_signal", "PDUFA extended 3 mo for REMS (hepatocellular injury; AQVESME has boxed warning)", S_AGIO_Q3, 0.8),
]
r.pop("pos_override_why", None)
r["inputs_reviewed"] = R

# ARDX: approved lead, launch odds stay judged (pos_comm_why already present)
IX["ARDX"]["inputs_reviewed"] = R

# BLSM: BH-30643, Ph1/2 -> single-arm pivotal SOLARA-2 (Q1 2027)
r = IX["BLSM"]
r["odds_ev"] = [
    ev("mechanism_validated", "EGFR TKIs (osimertinib etc.) validated in EGFR-mutant NSCLC", S_BLSM_Q3),
    ev("biomarker_selected", "C797S-positive patients only; Foundation Medicine companion diagnostic", S_BLSM_Q3),
    ev("regulator_agreed", "FDA aligned on 50 mg BID RP2D; SOLARA-2 single-arm pivotal for accelerated approval", S_BLSM_Q3),
    ev("single_arm_only", "ORR 45% (18/40, CI 29-62%) single-arm, 6.9 mo median follow-up", S_BLSM_WCLC),
]
r.pop("pos_override_why", None)
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("BH-30643 end-of-Ph1 FDA meeting"):
        e.update({"st": "done", "out": "FDA aligned on 50 mg BID RP2D; SOLARA-2 single-arm pivotal, first patient Q1 2027",
                  "dd": "2026-11-12", "src": S_BLSM_Q3}); e.pop("note", None)
r["inputs_reviewed"] = R

# DNLI: approved lead (AVLAYAH) keeps judged launch odds; zafinofusp alfa program through the framework
r = IX["DNLI"]
x = prog(r, "Zafinofusp alfa")
x["stage"] = "Phase 1/2 (pivotal, met primary Dec 2026; BLA 2027)"
x["odds_stage_override"] = "p3"  # the Ph1/2 is the registrational study and has read out; next step is the BLA
x["odds_ev"] = [
    ev("pivotal_positive", "Pivotal Ph1/2 met primary: CSF heparan sulfate down >90%; open-label biomarker endpoint", S_DNLI_DEC7, 3),
    ev("mechanism_validated", "Same TransportVehicle ERT + CSF-HS surrogate won AVLAYAH accelerated approval Mar 2026", S_DNLI_DEC7),
    ev("surrogate_risk", "BLA seeks accelerated approval on CSF HS, a biomarker, not a cognitive outcome", S_DNLI_DEC7),
]
x.pop("pos_override_why", None)
r["cat_sched"] = [e for e in r.get("cat_sched") or [] if e.get("e") != "AVLAYAH (Hunter) revenue ramp"]
r["val_note"] = ("Launch odds 85%: AVLAYAH beat Q3 guidance and guides Q4 to $30-32M. Zafinofusp alfa (Sanfilippo A) valued "
                 "at $600M peak, 88% (pivotal met primary; same platform and surrogate as AVLAYAH). Debt includes the "
                 "$209.7M AVLAYAH revenue-participation liability.")
r["inputs_reviewed"] = R

# IMCR: KIMMTRAK approved (launch odds explicit); TEBE-AM and PRISM-MEL-301 through the framework
r = IX["IMCR"]
r["pos_comm"] = 0.95
r["pos_comm_why"] = "KIMMTRAK Q3 $102.2M (+10% YTD), ~$410M run-rate = ~82% of the $500M peak"
x = prog(r, "Tebentafusp TEBE-AM")
x["stage"] = "Phase 3"
x["odds_ev"] = [
    ev("same_molecule_ph3_elsewhere", "Tebentafusp won an OS Ph3 in uveal melanoma (HR 0.51); different melanoma subtype", S_IMCR_Q3, 1.4),
    ev("single_arm_only", "Cutaneous-melanoma evidence before TEBE-AM is single-arm Ph1/2 OS", S_IMCR_Q3),
]
x.pop("pos_override_why", None)
x = prog(r, "Brenetafusp PRISM-MEL-301")
x["stage"] = "Phase 3"
x["odds_ev"] = [
    ev("mechanism_validated", "ImmTAC platform proven by KIMMTRAK OS win; PRAME target itself unvalidated", S_IMCR_Q3, 1.3),
    ev("single_arm_only", "Brenetafusp data are single-arm Ph1 (heavily pretreated, ORR ~12%)", S_IMCR_Q3),
    ev("class_failure", "1L melanoma add-on-to-PD-1 Ph3s mostly failed (epacadostat ECHO-301, bempeg PIVOT IO 001)", S_ECHO301),
]
x.pop("pos_override_why", None)
r["inputs_reviewed"] = R

# LKFT: gamgertamig, company-described Phase 1/2 studies in ITP/AIHA
r = IX["LKFT"]
r["odds_stage_override"] = "p12"  # Dec 13 release: "two ongoing Phase 1/2 studies" (US Ph1b + China studies)
r["odds_ev"] = [
    ev("single_arm_only", "ITP 96% CR / AIHA 100% response are open-label single-arm, ~30 pts, short follow-up", S_LKFT_ASH),
]
r.pop("pos_override_why", None)
r["val_note"] = ("20% odds (framework: Ph1/2 base with single-arm evidence; was 30%): ASH Dec 13 showed ITP 96% complete "
                 "response (84% durable at week 24) and AIHA 100% response with grade 1 CRS only, in ~30 patients. "
                 "Valued as a 20-23% royalty on Gilead's sales.")
r["pitch"] = r["pitch_concise"] = ("ASH Dec 13: one short course gave ITP 96% CR (84% durable at week 24, some at 52 weeks) and "
                                   "AIHA 100% response with grade 1 CRS only; small open-label studies; Gilead runs registrational trials from 2027.")
r["inputs_reviewed"] = R

# OCUL: AXPAXLI, positive SPA pivotal, rolling NDA into 2027
r = IX["OCUL"]
r["odds_ev"] = [
    ev("pivotal_positive", "One SPA pivotal (SOL-1) won superiority vs aflibercept (p=0.0006); SOL-R reads 2028", S_OCUL_Q3, 4),
    ev("regulator_agreed", "SPA trial; Sep 2026 pre-NDA meeting aligned on the 505(b)(2) submission package", S_OCUL_Q3),
]
r.pop("pos_override_why", None)
r["val_note"] = ("Peak $2.5B, 82% odds: one SPA superiority pivotal (SOL-1) with FDA aligned on the package; second trial "
                 "SOL-R reads 2028. Wet AMD is a $10B+ market crowded with long-acting entrants (Eylea HD, Vabysmo).")
r["inputs_reviewed"] = R

# RIGL: approved lead; pos_comm stays judged (it carries the R289 upside to the $960M peak)
r = IX["RIGL"]
r["pos_comm_why"] = ("Base ~$290M growing; the rest needs R289 (Ph1b LR-MDS: RBC-TI 32% at 500 mg BID, single-arm, "
                     "ASH Dec 2026), whose own approval odds from Ph1 are ~5-10%")
r["inputs_reviewed"] = R

# SYRE: lead and the two monotherapy programs
r = IX["SYRE"]
r["odds_ev"] = [
    ev("mechanism_validated", "alpha4beta7 validated by vedolizumab (approved UC/CD); SPY001 is a half-life-extended version", S_SYRE_Q3),
    ev("single_arm_only", "SKYLINE Part A open-label (SPY001 40% remission, n=43); Part B randomized reads Q3 2027", S_SYRE_Q3),
]
r.pop("pos_override_why", None)
x = prog(r, "SPY002")
x["stage"] = "Phase 2"
x["odds_ev"] = [
    ev("mechanism_validated", "Anti-TL1A UC efficacy shown in others' randomized Ph2s (tulisokibart, duvakitug)", S_SYRE_Q3),
    ev("single_arm_only", "SPY002 UC data open-label Part A (33% remission, 42% endoscopic improvement)", S_SYRE_Q3),
]
x.pop("pos_override_why", None)
x = prog(r, "SPY003")
x["stage"] = "Phase 2"
x["odds_ev"] = [
    ev("mechanism_validated", "IL-23 p19 validated in UC (Skyrizi, Omvoh, Tremfya approved)", S_SYRE_Q3),
    ev("single_arm_only", "SPY003 UC data open-label Part A (RHI -10.0; 20% remission)", S_SYRE_Q3),
]
x.pop("pos_override_why", None)
r["cash"] = 1467.9e6
r["cash_note"] = ("Pro forma Sep 30 2026: $1,071.9M + $378.0M net October offering (4.74M sh at $85) + $18.0M ATM; "
                  "share count (94.97M at Oct 27) already includes the offering (Q3 release, 10-Q)")
r["call_reason"] = ("TL1A (SPY072) missed in PsA and axSpA and was dropped in RA; ~$8.6B EV rests on open-label UC data "
                    "until SKYLINE Part B combinations read out (Q3 2027).")
r["inputs_reviewed"] = R

# VXRT: norovirus lead and the Dynavax COVID stream
r = IX["VXRT"]
r["odds_ev"] = [
    ev("class_failure", "Norovirus vaccine HIL-214 (VLP) failed its Ph2b in infants (Jul 2024); different modality", S_HLVX, 0.7),
    ev("financing_risk", "Runway into Q2 2027; Medigen deal has no upfront cash ($2M equity), no Ph3 funding", S_VXRT_LIC, 0.7),
]
r.pop("pos_override_why", None)
x = prog(r, "Oral COVID vaccine")
x["stage"] = "Phase 2b"
x["odds_ev"] = [
    ev("mechanism_validated", "Spike-antigen protection validated by approved COVID vaccines; oral mucosal route unproven", S_VXRT_Q3, 1.3),
]
x.pop("pos_override_why", None)
cs = r.get("cat_sched") or []
if not any("Medigen" in e.get("e", "") for e in cs):
    cs.append({"t": "", "e": "Norovirus vaccine licensed to Medigen (Taiwan, Korea, SE Asia): $2M equity, up to ~$100M milestones, royalties",
               "s": "2026-12-15", "d": "2026-12-15", "lab": "Dec 15", "p": 2, "st": "done",
               "out": "regional partner, no upfront cash; Medigen not obliged to fund Ph3", "dd": "2026-12-15", "src": S_VXRT_LIC})
r["cat_sched"] = cs
r["val_note"] = ("Norovirus ~8% (framework: Ph1 vaccine base, x norovirus class failure, x financing): 2nd-gen oral tablet has "
                 "only Ph1 immunogenicity (blocking Ab +94-141%), no efficacy; Medigen licensed Asian rights Dec 15 for $2M "
                 "equity, and cash runs into Q2 2027. Peak ~$250M against Moderna's mRNA-1403; approval not before ~2032. "
                 "The Dynavax-partnered COVID Ph2b (topline mid-2027) is the near-term catalyst.")
r["inputs_reviewed"] = R

json.dump(D, open(p, "w"), ensure_ascii=False)

# theses.json (only this group's tickers)
tp = root / "data/theses.json"; TH = json.load(open(tp))
t = TH["theses"].get("OCUL")
if t:
    t["th_cat"] = ("Rolling NDA completion (into 2027) and FDA acceptance. Our view changes if FDA requires SOL-R (2028) "
                   "before approval or refuses to file.")
json.dump(TH, open(tp, "w"), ensure_ascii=False, indent=1)
print("w2-a5: odds evidence recorded for AGIO BLSM DNLI IMCR LKFT OCUL SYRE VXRT; fixes SYRE cash/call, VXRT Medigen, BLSM cat, DNLI dup")
