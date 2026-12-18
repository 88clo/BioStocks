"""Dec 18 2026 stale-news sweep (after the blind audit found inputs not updated after news at LKFT, RZLT, VNDA, RCUS, KNSA).
Every tier-1 filing since Oct 1 2026 (data readout, FDA action, discontinuation / halt, M&A, partnership ended; scripts/triage.py
--since 2026-10-01) on names outside the 30 audited ones was compared with each name's inputs. The ones our inputs missed are
fixed below; names whose news was already reflected are signed off (inputs_reviewed) so the new tier-1 stale check
(scripts/stale_scan.py) only flags what is genuinely open. Left open on purpose: IONS (GSK's Hibsago approval Oct 21 and
Roche's sefaxersen Ph3 add partnered royalty value; a whole-company valuation question, not a single input).
Sources are in each name's cat_sched entry."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data/data.json"; D = json.load(open(p))
TODAY = "2026-12-18"
def done(r, e, out, dd, src, d=None):
    s = r.setdefault("cat_sched", [])
    if any(x.get("dd") == dd and x.get("out") == out for x in s): return
    s.append({"t": dd[:7], "e": e, "s": dd, "d": d or dd, "lab": dd[:7], "p": 3, "st": "done", "out": out, "dd": dd, "src": src})
def drop_up(r, rx):
    import re
    for x in r.get("cat_sched") or []:
        if x.get("st") != "done" and re.search(rx, x.get("e") or "", re.I): x["st"] = "done"; x["out"] = x.get("out") or "superseded (see newer entry)"; x["dd"] = x.get("dd") or TODAY
REVIEWED_OK = ["ACIU", "AGMB", "ARCT", "ATRA", "ATTO", "AURA", "AVXL", "BLTE", "BNTC", "BNTX", "CING", "CLYM", "CRMD", "DRTS", "DRUG",
               "EQ", "GLUE", "HELP", "HROW", "HRTX", "IBRX", "IFRX", "INO", "INSM", "IRON", "KMDA", "KYMR", "LCTX", "LGVN", "MANE", "MGNX",
               "OLMA", "PRQR", "PVLA", "TLSA", "TYRA", "VALN", "VANI", "VCRE", "VRXA", "XFOR"]
for r in D:
    t = r["ticker"]
    if t == "LQDA":
        # Oct 13-14 global settlement with United Therapeutics: YUTREPIA stays on the market in PAH, but Liquidia stops PH-ILD
        # promotion, asks FDA to remove PH-ILD from the label and pays ~$380.7M ($175M + $72.7M Jan 31 2027 + $72.7M Apr 30 2027
        # + $60.3M antitrust parties). The old inputs still had the PH-ILD peak and litigation-risk odds.
        r["peak_sales"] = 1.0e9
        r["peak_basis"] = "PAH only (PH-ILD dropped in the UTHR settlement): ~8K patients x $120K net"
        r["pos"] = 0.85
        r["debt"] = (r.get("debt") or 0) + 380.7e6
        r["val_note"] = "PAH-only peak after the Oct 2026 United Therapeutics settlement; the ~$380.7M of settlement payments (Oct 2026 to Apr 2027) are counted as debt."
        r["call_reason"] = "The UTHR settlement (Oct 14) ends the litigation but costs ~$381M and gives up PH-ILD, so YUTREPIA is a PAH-only product competing with Tyvaso DPI."
        r["catalyst"] = "SPRINT (3x/4x daily dosing) initiation; YUTREPIA PAH revenue run-rate; settlement installments Jan 31 and Apr 30 2027"
        drop_up(r, r"PH-ILD")
        done(r, "UTHR global litigation settlement", "Settled: PAH sales continue; PH-ILD dropped; ~$380.7M paid to UTHR and others", "2026-10-14",
             "https://www.pymnts.com/cpi-posts/liquidia-united-therapeutics-reach-381-million-deal-to-end-lung-drug-litigation")
        r["inputs_reviewed"] = TODAY
    if t == "ZVRA":
        # Nov 13: final negative CHMP opinion on arimoclomol (MIPLYFFA) in NPC, so the EU is closed; the peak was set with the EU in.
        r["peak_sales"] = 3.0e8
        r["peak_basis"] = "US NPC only (EU closed, final negative CHMP Nov 2026): ~1K treated x $300K net"
        r["catalyst"] = "MIPLYFFA infant (<24 mo) sNDA filing Q1 2027; European Commission decision on the negative CHMP opinion (~Jan 2027); celiprolol FDA feedback"
        for x in r.get("cat_sched") or []:
            if "EMA re-exam" in (x.get("e") or ""): x["e"] = "MIPLYFFA infant (<24 mo) sNDA filing Q1 2027; celiprolol FDA feedback undated"
        done(r, "CHMP final opinion on arimoclomol (EU)", "Negative final CHMP opinion; EU approval off; stock fell ~23%", "2026-11-13",
             "https://finviz.com/news/422474/zevra-therapeutics-announces-final-chmp-opinion-on-arimoclomol-for-the-treatment-of-niemann-pick-disease-type-c-npc-in-the-european-union")
        r["call_reason"] = "MIPLYFFA is the only approved NPC drug in the US ($34.0M in Q3), but Europe is closed after the final negative CHMP opinion (Nov 13), so the peak is US-only."
        r["inputs_reviewed"] = TODAY
    if t == "DNLI":
        # Dec 7: zafinofusp alfa (DNL126) met its primary endpoint in the pivotal Ph1/2 in Sanfilippo A (CSF heparan sulfate down
        # >90%); accelerated-approval filing planned 2027, the same biomarker route AVLAYAH took in Hunter.
        for q in r.get("programs") or []:
            if "Sanfilippo" in (q.get("name") or ""):
                q["name"] = "Zafinofusp alfa, Sanfilippo A (pivotal Ph1/2 met primary Dec 2026; accelerated-approval BLA 2027)"; q["pos"] = 0.65
        done(r, "Zafinofusp alfa (DNL126) pivotal Ph1/2 topline, MPS IIIA", "Met primary: CSF heparan sulfate down >90%; BLA for accelerated approval planned 2027", "2026-12-07",
             "https://pharmaphorum.com/news/denali-cues-2027-filing-sanfilippo-type-therapy")
        r["call_reason"] = "AVLAYAH beat its Q3 guide ($17.8M vs $10-12M) and zafinofusp alfa met its Sanfilippo A primary endpoint (Dec 7), but the platform price runs ahead of two ultra-rare launches."
        r["inputs_reviewed"] = TODAY
    if t == "NKTX":
        # Nov 9 (ACR): first NKX019 autoimmune efficacy: myositis 5/6 TIS responders, SSc 6/7 rCRISS-25, no CRS/ICANS in 40 patients.
        r["pos"] = 0.15
        r["val_note"] = "15% odds: first autoimmune responses are strong (myositis 5/6, SSc 6/7) with no CRS/ICANS, but n is tiny and follow-up short."
        r["call_reason"] = "NKX019 showed first autoimmune responses at ACR (myositis 5/6 TIS responders, SSc 6/7 rCRISS-25, no CRS/ICANS in 40 patients), and the company trades below its {cash} of cash."
        done(r, "NKX019 initial autoimmune data (ACR Convergence)", "Myositis 5/6 TIS responders; SSc 6/7 rCRISS-25, median mRSS -15; no CRS/ICANS", "2026-11-09",
             "https://investingnews.com/nkarta-announces-initial-clinical-data-for-nkx019-in-myositis-and-systemic-sclerosis-at-acr-convergence/")
        r["inputs_reviewed"] = TODAY
    if t == "HCM":
        # Oct 26: SAFFRON Ph3 (savolitinib + osimertinib vs chemo, MET-driven EGFRm NSCLC) positive on PFS (HR ~0.55) and OS
        # (HR ~0.68), NEJM; US NDA Sep 2026, EU/Japan filings accepted Nov 2, China 1L NDA accepted Nov 27. AZ commercializes and
        # pays HUTCHMED royalties, so the peak is entered royalty-equivalent and conservative.
        progs = r.setdefault("programs", []) or []
        if not any("savolitinib" in (q.get("name") or "").lower() for q in progs):
            progs.append({"name": "ORPATHYS (savolitinib) + Tagrisso, MET-driven EGFRm NSCLC (SAFFRON Ph3 positive; US/EU/JP filed; AZ royalty-equivalent)",
                          "peak": 3.5e8, "pos": 0.8, "y": 1, "kind": "pipeline"})
        r["programs"] = progs
        done(r, "SAFFRON Ph3 (savolitinib + osimertinib) at ESMO / NEJM", "Positive: PFS HR ~0.55, OS HR ~0.68 vs chemo; filings accepted US/EU/JP/China", "2026-10-26",
             "https://finviz.com/news/407487/hutchmed-highlights-saffron-global-phase-iii-data-presented-at-esmo-congress-2026-and-simultaneously-published-in-the-new-england-journal-of-medicine")
        r["inputs_reviewed"] = TODAY
    if t == "AMLX":
        r["call_reason"] = "LUCIDITY Ph3 was positive (Aug 2026) and the avexitide NDA for post-bariatric hypoglycemia is guided by end-2026; the price already assumes approval."
        r["inputs_reviewed"] = TODAY
    if t == "KURA":
        r["modality"] = "Small molecule"   # ziftomenib is an oral menin inhibitor; it was tagged 'Antibody & protein'
    if t in REVIEWED_OK and str(r.get("inputs_reviewed") or "") < TODAY:
        r["inputs_reviewed"] = TODAY
json.dump(D, open(p, "w"), ensure_ascii=False); print("stale news sweep applied")
