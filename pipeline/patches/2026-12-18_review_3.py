"""Dec 18 2026 full review, group 3 of 10 (ABVX ANNX BDTX CTMX FDMT INBX NGEN PHAT SPTX VCEL).
Protocol: each name built independently from its Q3 2026 release / 10-Q / latest 8-Ks, then reconciled with our inputs.
Changed only where a sourced fact or first-principles build disagrees; numbers were not moved toward the price.

ABVX  cash $458.5M -> $1.20B: EUR 1,037.7M at Sep 30 2026 (Q3 release; runway into 4Q29); ours predated the July raise.
      peak $6.9B -> $3.0B: the old build priced every US+EU patient at $80K net. Advanced-therapy UC ~350K US + ~260K EU;
      ~12% / ~8% share at ~$55K US / ~$18K EU net = ~$3.0B. Crohn's (ENHANCE-CD Ph2b, topline mid-2027) added as its own
      program: $2.0B peak at 12% (Ph2 -> approval in CD).
ANNX  US BLA slipped from 4Q26 to 1Q27: after a Dec 10 FDA meeting Annexon will add IGOS observational data to the
      FORWARD package; the CHMP held an oral explanation, final opinion Jan 2027. Our own thesis said we would cut on a slip
      into 2027: odds 52.6% -> 45% (a single non-US trial now needs external support; oral explanations signal objections).
BDTX  odds 4% -> 18%: the 4% predates the Oct 1 2026 EOP2. FDA accepted 150 mg, CNS-ORR for accelerated and PFS for full
      approval; Ph2 60% ORR, 15.0-mo mPFS (n=43). Randomized Ph3 vs osimertinib/afatinib starts 2Q27 (oncology Ph2 base ~15%).
INBX  ozekibart odds 70% -> 85%: BLA accepted with no filing review issues, PDUFA Apr 14 2027, on randomized ChonDRAgon data.
PHAT  debt $175M -> $560M: adds the revenue interest financing liability ($380.9M at Mar 31 2026, 10-Q; accreting ~$10M a
      quarter non-cash, roughly offset by payments). VOQUEZNA NCE exclusivity (to May 2032) is being challenged by BDR in
      court (FDA docket Oct 2026): noted as a risk, not in the numbers.
VCEL  peak $480M -> $850M (MACI knee + Arthro ~15K implants a year, ~25% of an est. ~60K addressable US, x ~$45K = ~$675M;
      burn care ~$175M; MACI Ankle stays a separate program). The old peak sat ~40% above FY26 guidance ($344-346M) for a
      franchise growing 26% with guidance raised twice. Launch odds 0.7 (established, profitable, 73% gross margin), so the
      model weighs reaching the peak vs stalling at today's sales; ~6 years to peak.
NGEN  call reason reworded (RESTORE Ph3 dosing since Oct 2026, n~150, topline 1H28; C$80M cash funds it). Numbers agreed.
CTMX, FDMT, SPTX  inputs agreed (cash, catalysts, odds and peaks match filings); marked reviewed.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p))
TH = root / "data/theses.json"; T = json.load(open(TH))
REV = "2026-12-18"
def prog(r, name, **kw):
    ps = [x for x in (r.get("programs") or []) if x.get("name") != name]; ps.append(dict(name=name, **kw)); r["programs"] = ps
for r in D:
    t = r["ticker"]
    if t not in ("ABVX", "ANNX", "BDTX", "CTMX", "FDMT", "INBX", "NGEN", "PHAT", "SPTX", "VCEL"): continue
    r["inputs_reviewed"] = REV
    if t == "ABVX":
        r["cash"] = 1.204e9
        r["peak_sales"] = 3.0e9; r["net_price"] = 55000
        r["peak_basis"] = "Adv-therapy UC ~350K US + ~260K EU; ~12%/8% share x $55K US / $18K EU net"
        prog(r, "Obefazimod Crohn's disease (ENHANCE-CD Ph2b, topline mid-2027)", peak=2.0e9, pos=0.12, y=5, kind="pipeline")
        r["val_note"] = ("Peak $3.0B in UC (US $55K / EU $18K net, not $80K everywhere); Crohn's valued separately at 12% odds. "
                         "Cash EUR 1.04B at Sep 30 2026, runway into 4Q29 (Q3 release).")
    if t == "ANNX":
        r["pos"] = 0.45
        cs = r.get("cat_sched") or []
        for e in cs:
            if "BLA submission" in str(e.get("e")) and e.get("st") == "up":
                e["st"] = "done"; e["out"] = "slipped to 1Q27: after a Dec 10 FDA meeting the BLA will add IGOS observational data"
                e["dd"] = "2026-12-10"; e["src"] = "Annexon PR Dec 10 2026"; e.pop("note", None)
        cs = [e for e in cs if not (e.get("e") or "").startswith(("US BLA submission (tanruprubart, GBS) incl.", "CHMP final opinion (tanruprubart"))]
        cs += [{"t": "1Q27", "e": "US BLA submission (tanruprubart, GBS) incl. IGOS comparison data", "k": 1, "s": "2027-01-01", "d": "2027-03-31", "lab": "1Q27", "p": 3, "st": "up"},
               {"t": "Jan 2027", "e": "CHMP final opinion (tanruprubart, GBS) after oral explanation", "s": "2027-01-01", "d": "2027-01-31", "lab": "Jan '27", "p": 4, "st": "up"}]
        r["cat_sched"] = cs
        r["catalyst"] = "CHMP final opinion Jan 2027; US BLA submission 1Q27 (adds IGOS observational data after Dec 10 FDA meeting)"
        r["val_note"] = ("Value is GBS only. Odds 45% (from 53%): the US BLA slipped to 1Q27 because FDA wants IGOS observational data "
                         "alongside the single FORWARD trial, and the CHMP held an oral explanation (opinion Jan 2027). ARCHER II (GA) "
                         "missed the Month-15 threshold Dec 15 2026 and continues to Month 24 (3Q27), an unvalued option.")
        if t in T.get("theses", {}):
            T["theses"][t]["th_cat"] = ("CHMP final opinion (Jan 2027), then the US BLA (1Q27, with IGOS data). The filing already slipped "
                                         "from 4Q26 and we cut our odds; we would cut again on a negative CHMP opinion or a request for a second trial.")
    if t == "BDTX":
        r["pos"] = 0.18
        r["val_note"] = ("Odds 18% (from 4%): FDA end-of-Phase-2 (Oct 1 2026) accepted 150 mg and CNS-ORR for accelerated / PFS for full "
                         "approval; randomized Ph3 vs osimertinib or afatinib starts 2Q27. Ph2: 60% ORR, 15.0-mo mPFS (n=43).")
    if t == "INBX":
        r["pos"] = 0.85
        r["val_note"] = ("Ozekibart odds 85% (from 70%): BLA accepted with no filing review issues, PDUFA Apr 14 2027, on randomized "
                         "ChonDRAgon data; peak ~$250M (~1.5K advanced patients a year). INBRX-106 head and neck as a program.")
    if t == "PHAT":
        r["debt"] = 5.6e8
        r["debt_note"] = ("$175M term loan + revenue interest financing liability ($380.9M at Mar 31 2026, 10-Q; ~$10M/qtr non-cash "
                          "accretion roughly offset by payments) = ~$560M (Dec 18 2026 review)")
        r["val_note"] = ("Launch odds 55%: VOQUEZNA $339M run-rate (+71%) and growing; payer step-edits behind generic PPIs limit the climb. "
                         "Debt includes the ~$385M revenue interest financing. Risk not in the numbers: BDR's suit against VOQUEZNA's NCE "
                         "exclusivity (to May 2032).")
    if t == "VCEL":
        r["peak_sales"] = 8.5e8; r["pos_comm"] = 0.7; r["yrs_peak"] = 6
        r["peak_basis"] = "MACI ~15K implants/yr (~25% of est. 60K addressable) x $45K + burn care ~$175M"
        r["val_note"] = ("Peak $850M (was $480M, barely above FY26 guidance of $344-346M while revenue grows 26%): MACI knee/Arthro ~$675M "
                         "+ burn care ~$175M; MACI Ankle valued separately. Launch odds 70% for an established, profitable franchise "
                         "(73% gross margin, guidance raised twice in 2026).")
    if t == "NGEN":
        r["call_reason"] = ("NVG-291 showed GRASSP +3.7 vs +0.4 placebo (n~24, p=0.0155) in chronic SCI and has Breakthrough designation; "
                            "RESTORE Ph3 (n~150) dosing since Oct 2026, topline 1H 2028, funded by C$80M cash.")
json.dump(D, open(p, "w"), ensure_ascii=False)
json.dump(T, open(TH, "w"), ensure_ascii=False, indent=1)
print("review group 3: 10 names reviewed, 7 changed")
