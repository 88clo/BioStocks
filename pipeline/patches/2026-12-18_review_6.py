"""Dec 18 2026 per-name review, group 6 (AKBA ARVN CABA DMAC GPCR IVVD NTLA REPL STTK WVE).
Protocol: an independent view from the latest 10-Q / 8-K / press releases first, then reconciled with our inputs. Only real
errors are changed; where our input was defensible it is left and the name is marked reviewed. Idempotent.
Sources (Q3 2026 releases unless noted):
- AKBA: Q3 8-K (cash $159.3M; Vafseo $14.8M, Auryxia $20.0M falling on generics); mgmt post-TDAPA ~$1,000-1,500/pt/yr,
  "multi-hundred million" at 200-250K pts (aspirational). Our $100M peak (~80K pts) kept as a conservative judgement.
- ARVN: Q3 (cash $558.9M, 65.5M shares, US IND for ARV-102 on hold -> EU/UK PSP Ph1b 2027); ASH Dec 14 2026 ARV-393
  (BCL6 PROTAC): ORR 53%, CR 33% in 15 evaluable nTFHL-AI pts, Fast Track Dec 3. PROTACs are oral small molecules.
  Vepdegestrant out-licensed to Rigel (royalties, $35M received in 9M26); Arvinas share of royalties not disclosed.
- CABA: Q3 (cash $299.4M incl. $115M warrant exercises; runway into 1Q28; myositis topline 2H27, BLA 1Q28 before the
  Dec fatal-ICANS pause). Inputs already reflect the pause. Reviewed, unchanged.
- DMAC: Q3 (cash $34.9M, 53.96M shares, runway into 4Q27; ReMEDy2 interim 1Q27; preeclampsia Ph2 starting). Unchanged.
- GPCR: Q3 (cash $1.2B; ACCOMPLISH Ph3 started Aug 2026, topline 2H28; 44-wk/T2D/SWITCH toplines 4Q26). Unchanged.
- IVVD: Nov 23 2026 DECLARATION interim (n=2,359) met all primary and secondary (titer-based) endpoints; BLA for
  accelerated approval in 1Q27 for adults/adolescents with or without risk factors; Q3 cash $126.4M, 295.6M shares,
  PEMGARDA $15.4M in Q3. Odds 25% predate the readout.
- NTLA: Q3 (cash $615M; $400M OrbiMed facility, $75M drawn; PDUFA Mar 10 2027). Nex-z (NTLA-2001, ATTR, with Regeneron,
  Intellia ~75%): hold lifted, MAGNITUDE enrolling. Not valued anywhere (no default program, no judged entry).
- REPL: FQ2'27 release (cash $307.8M; Tudriqev launched Oct 2026). The default program list valued RP2 at a $2.75B
  "comparables" peak; RP2's REVEAL Ph2/3 is in metastatic uveal melanoma (~3.5K new metastatic pts/yr US+EU; KIMMTRAK,
  HLA-A2+ only, runs ~$0.4B/yr), so a judged $400M peak replaces it.
- STTK: Q3 (cash $196.3M, runway into 2029; 183.2M weighted shares incl. pre-funded; RECEPTIVE-CD1 n~232, 1H28). Unchanged.
- WVE: Q3 (cash $431M + $12M GSK milestone in 4Q; runway into 3Q28). N531's stored pool/price contradicted its own note
  (42M obesity pool and $100K vs ~$800K exon-53 pricing); exon-53 DMD is ~2.5K pts US+EU and the approved exon-53 skippers
  sell ~$0.5B/yr. WVE-006 (AATD) is licensed to GSK (2022 deal: milestones + tiered royalties; Wave reports FDA alignment
  on a registrational path, Oct 2026), valued as a royalty-equivalent. WVE-007 (INHBE, obesity) Ph1: 14% visceral-fat
  reduction single 240 mg dose (Mar 2026)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p))
R = "2026-12-18"


def prog(r, name, **kw):
    """Add or replace a judged program by name key (replaces the default program for the same drug)."""
    P = r.setdefault("programs", [])
    k = name.split(" (")[0].lower()
    P[:] = [x for x in P if x.get("name", "").split(" (")[0].lower() != k]
    P.append(dict(name=name, **kw))


for r in D:
    t = r["ticker"]
    if t == "AKBA":
        r["cash"] = 159.3e6
        r["inputs_reviewed"] = R
    elif t == "ARVN":
        r["modality"] = "Small molecule"
        prog(r, "ARV-393 (BCL6 PROTAC; nTFHL-AI / DLBCL)", peak=6e8, pos=0.12, y=5, kind="pipeline", stage="Phase 1",
             note="ASH Dec 14 2026: ORR 53%, CR 33% (n=15 nTFHL-AI); Fast Track; DLBCL combo data mid-2027")
        prog(r, "Vepdegestrant royalties (via Rigel)", kind="marketed", peak=2e7, pos=0.8, royalty=True, yrs_left=8, rev=2e7,
             note="Arvinas share of Rigel royalties; terms undisclosed, ~$20M/yr estimated")
        r["inputs_reviewed"] = R
    elif t == "IVVD":
        r["pos"] = 0.5
        r["peak_sales"] = 2.5e8
        r["net_price"] = 3000
        r["peak_basis"] = "VYD2311 broad COVID PrEP: ~80K pts/yr x ~$3K; PEMGARDA runs ~$60M/yr"
        r["val_note"] = ("Odds 50%: DECLARATION (n=2,359) met all titer-based endpoints (Nov 23 2026); BLA for accelerated "
                         "approval 1Q27 on immunobridging, the basis FDA accepted for PEMGARDA's EUA. Held at 50%: no clinical "
                         "efficacy yet, CBER review, and uptake of COVID antibodies outside the immunocompromised is unproven.")
        r["inputs_reviewed"] = R
    elif t == "NTLA":
        prog(r, "Nex-z (NTLA-2001; ATTR, Intellia ~75% with Regeneron)", peak=1.9e9, pos=0.2, y=4, kind="pipeline",
             stage="Phase 3", note="One-time ATTR-CM/PN edit; hold lifted, MAGNITUDE enrolling; ~5K treated/yr x $500K "
             "gross = $2.5B, 75% to Intellia; odds held at 20% for the liver-safety signal (HLA-linked transaminases)")
        r["inputs_reviewed"] = R
    elif t == "REPL":
        prog(r, "RP2 (metastatic uveal melanoma, REVEAL Ph2/3)", peak=4e8, pos=0.3, y=3, kind="pipeline", stage="Phase 2/3",
             note="~3.5K metastatic UM pts/yr US+EU, all HLA types; KIMMTRAK (HLA-A2+ only) ~$0.4B/yr; replaces the $2.75B default")
        r["inputs_reviewed"] = R
    elif t == "WVE":
        r["prevalence"] = 2500
        r["net_price"] = 800000
        r["peak_sales"] = 6e8
        r["peak_basis"] = "Exon-53 DMD ~2.5K US+EU; ~750 on N531 x ~$800K; exon-53 class ~$0.5B/yr"
        prog(r, "WVE-006 (AATD RNA editing; GSK-licensed, royalty-equivalent)", peak=3e8, pos=0.25, y=4, kind="pipeline",
             stage="Phase 2", note="GSK license (2022): milestones + tiered royalties on a ~$1.2B AATD product (~10K pts x "
             "$120K); FDA alignment on a registrational path Oct 2026")
        prog(r, "WVE-007 (INHBE siRNA, obesity)", peak=2e9, pos=0.06, y=6, kind="pipeline", stage="Phase 1",
             note="Single 240 mg dose: -14% visceral fat, lean mass preserved at 6 months (Mar 2026); crowded field")
        r["inputs_reviewed"] = R
    elif t in ("CABA", "DMAC", "GPCR", "STTK"):
        r["inputs_reviewed"] = R
json.dump(D, open(p, "w"), ensure_ascii=False)
print("review 6 applied: 10 names")
