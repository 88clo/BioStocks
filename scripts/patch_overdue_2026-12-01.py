"""Dec 1 2026: clear the calendar's overdue column. Every catalyst dated before Dec 1 and still open was checked against the
company's own 8-K / 6-K press releases (SEC) and news. Each is marked done (with the outcome), rolled to its new date or window
(where the company re-guided or nothing has been reported yet), or turned into a note (ongoing commercial items that are not
events). Run once: python3 scripts/patch_overdue_2026-12-01.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
DONE, ROLL, NOTE = "done", "roll", "note"
DEC = ("2026-12-01", "2026-12-31", "Dec '26"); H1 = ("2027-01-01", "2027-06-30", "1H27")
P = [  # ticker, text in the event, action, outcome or (start, end, label), note
 ("AVBP", "ALPACCA", DONE, "first patient dosed; Phase 3 enrolling per the Q3 update"),
 ("AVXL", "Blarcamesine confirmatory", ROLL, H1, "no regulatory-path update by Dec 1; Fragile X IND cleared Oct 15"),
 ("CMPX", "CTX-8371", DONE, "dose-escalation data presented at ASCO 2026"),
 ("NRIX", "Roche", DONE, "global co-development and co-commercialization deal with Roche announced Jun 8 2026"),
 ("OTLK", "ONS-5010", DONE, "LYTENAVA approved by FDA Jul 24 2026"),
 ("SLBT", "orphan drug designation", ROLL, H1, "no FDA decision reported"),
 ("DERM", "Emrosi commercial ramp", NOTE, None),
 ("LCTX", "GAlette", ROLL, H1, "no Genentech data timing"),
 ("VALN", "Lyme vaccine", ROLL, H1, "EMA review ongoing"),
 ("XNCR", "Alexion settlement", DONE, "settlement payments received"),
 ("TYRA", "SURF302", DONE, "initial Phase 2 SURF302 results reported Sep 2026, followed by a $400M raise"),
 ("TLX", "Pixclara", DONE, "FDA approved Sep 14 2026: first FET-PET agent for glioma"),
 ("AKTS", "AKY-1189", ROLL, H1, "no imaging/dosimetry update by Dec 1"),
 ("ALMS", "Envudeucitinib NDA", ROLL, H1, "filing not yet announced; new Phase 3 psoriasis data in the Q3 update"),
 ("AMLX", "Avexitide NDA submission", ROLL, H1, "Phase 3 LUCIDITY positive Aug 18; NDA not yet announced"),
 ("AMLX", "Avexitide PBH NDA + Wolfram", ROLL, H1, "Phase 3 LUCIDITY positive Aug 18; NDA not yet announced"),
 ("AMPH", "BAQSIMI trajectory", NOTE, None),
 ("AUPH", "FY2026 results", NOTE, None),
 ("BLTE", "Tinlarebant Stargardt NDA", DONE, "NDA accepted; FDA extended the review timeline (Nov 20)"),
 ("BMRN", "Amicus integration", NOTE, None),
 ("CUE", "Initiation of global Ph2b/3", ROLL, H1, "CUE-221 Phase 2 CSU positive Sep 21; next trial start not yet announced"),
 ("DBVT", "Viaskin peanut patch BLA submission", DONE, "BLA submitted Sep 30 2026"),
 ("DBVT", "FDA BLA filing acceptance", ROLL, DEC, "acceptance not yet announced as of Dec 1"),
 ("DBVT", "Viaskin peanut BLA acceptance", ROLL, DEC, "acceptance not yet announced as of Dec 1"),
 ("EVMN", "EVO756-AD", DONE, "missed its primary endpoint (Sep 9); EVO756 dropped in AD"),
 ("GOSS", "FDA decision on NDA filing acceptance", ROLL, DEC, "NDA submitted Sep 2026; acceptance not yet announced"),
 ("GOSS", "NDA filing acceptance decision", ROLL, DEC, "acceptance not yet announced as of Dec 1"),
 ("IMMX", "NEXICART-2", DONE, "89% complete-response interim update (Sep 29), then a $125M raise"),
 ("IPHA", "TELLOMAK-3", DONE, "lacutamab partnership with Sobi effective Sep 16 2026"),
 ("JAZZ", "Second interim OS", DONE, "FDA approved Ziihera in first-line HER2+ GEA (Aug 25 2026)"),
 ("JAZZ", "Zepzelca sBLA", ROLL, H1, "no FDA action reported"),
 ("MBX", "Canvuparatide Ph3 initiation", DONE, "first patient dosed in Phase 3 oPTimize (Aug 27)"),
 ("MLTX", "Sonelokimab HS BLA submission", DONE, "BLA submitted (Q3 update)"),
 ("MLTX", "FDA acceptance of sonelokimab", ROLL, DEC, "acceptance not yet announced as of Dec 1"),
 ("MNPR", "Complete rolling NDA", ROLL, DEC, "rolling NDA completion not yet announced"),
 ("NTRB", "AVERSA", ROLL, H1, "no update"),
 ("PTCT", "Sephience (PKU) revenue ramp", NOTE, None),
 ("RLMD", "Sepranolone", ROLL, H1, "no update"),
 ("ROIV", "Immunovant readouts", NOTE, None),
 ("STRO", "STRO-004 STRIVE-01", ROLL, H1, "next update guided to 1H 2027"),
 ("SYRE", "SPY002 (TL1A) + SPY003", ROLL, H1, "monotherapy data not yet reported"),
 ("UTHR", "Tyvaso IPF sNDA", ROLL, H1, "no FDA action reported"),
 ("VNDA", "BYSANTI launch", NOTE, None),
 ("XERS", "Recorlev ramp", NOTE, None),
 ("XFOR", "FDA meeting to revisit 4WARD", ROLL, H1, "no outcome disclosed (Oct 29 investor day)"),
 ("XNCR", "XmAb412", ROLL, H1, "Phase 1 start not yet announced"),
 ("PHAR", "Leniolisib pediatric APDS", ROLL, DEC, "FDA outcome not found in filings; verify"),
 ("BNTC", "ESGCT", DONE, "positive interim high-dose BB-301 data (Oct 28)"),
 ("MGNX", "Lorigerlimab", ROLL, H1, "no data reported"),
 ("NBP", "ESMO 2026", DONE, "Phase 1b data presented at ESMO 2026 (Oct 26)"),
 ("OMER", "CMS NTAP", DONE, "NTAP in effect from Oct 1 (CMS FY2027 rule)"),
 ("TLSA", "INFORM-MS", DONE, "positive Phase 2a topline (Nov 2)"),
 ("XNCR", "XmAb819", DONE, "updated Phase 1 expansion data presented (Oct 26)"),
 ("AGIO", "Mitapivat sickle-cell disease PDUFA", ROLL, ("2027-02-01", "2027-02-01", "Feb 1"), "PDUFA extended three months to Feb 1 2027 (major amendment, REMS review)"),
 ("DRUG", "partial-hold letter", ROLL, DEC, "hold resolution pending"),
 ("ABUS", "argued Nov 5", ROLL, H1, "appeal decision pending"),
 ("ARTV", "Strategic alternatives", DONE, "AlloNK discontinued; strategic update Oct 27"),
 ("CRSP", "CTX310 sHTG", DONE, "Phase 1b presented at AHA Nov 9"),
 ("CYTK", "aficamten MAPLE-HCM sNDA", DONE, "sNDA approved Nov 16: label adds head-to-head MAPLE-HCM data"),
 ("SMMT", "ivonescimab BLA", DONE, "Complete Response Letter Nov 15: no statistically significant OS benefit"),
 ("VKTX", "ObesityWeek", DONE, "posters presented"),
 ("GPCR", "ObesityWeek", DONE, "posters presented"),
 ("IVVD", "DECLARATION", DONE, "positive Phase 3 data (Nov 23); BLA to follow"),
 ("ACAD", "RADIANT", DONE, "detailed data presented at CTAD"),
 ("NTHI", "NEO212 EOP1 FDA meeting Nov 17", DONE, "meeting rescheduled to Nov 23"),
 ("NTHI", "NEO212 End-of-Phase-1 FDA meeting outcome", ROLL, DEC, "meeting held Nov 23; outcome not yet disclosed"),
 ("NTHI", "NEO100 Type B", ROLL, H1, "no meeting outcome disclosed"),
 ("ERAS", "AURORAS-1 oral at ENA", DONE, "presented at ENA (Nov 20)"),
 ("SVRA", "molgramostim BLA", ROLL, DEC, "FDA decision (Nov 22 goal) not reported in filings as of Dec 1; verify"),
 ("BBIO", "BBP-418 LGMD2I", DONE, "approved Nov 23 as Welgemda, ahead of the Nov 27 goal date"),
 ("PYPD", "PDUFA decision", DONE, "approved Nov 24 as Bacfenssi"),
 ("AQST", "Anaphylm NDA resubmission", DONE, "resubmission accepted; new PDUFA Mar 16 2027"),
 ("CGON", "PIVOT-006", DONE, "positive Phase 3: recurrence-free survival improvement (Nov 16)"),
 ("COGT", "Sequential PDUFAs", ROLL, DEC, "GIST decision (Nov 30 goal) not yet reported as of Dec 1; NonAdvSM Dec 30; AdvSM Jun 29 2027"),
 ("CUVL", "CUV107 pivotal start", ROLL, H1, "start not yet announced"),
 ("ENGN", "LEGEND update", DONE, "update delivered Nov 2026"),
 ("HUMA", "Dialysis-access sBLA", ROLL, DEC, "filing not yet announced"),
 ("LYCA", "Phase 1 data in elevated-IgE", ROLL, H1, "data not yet reported"),
 ("PEPG", "FREEDOM2-DM1 10mg/kg", DONE, "positive 10 mg/kg cohort (Nov 10), then a $125M raise"),
 ("PRME", "funded through 2027", NOTE, None),
 ("SION", "Q3 results", NOTE, None),
 ("SLGL", "Patidegib gel Ph3", ROLL, DEC, "topline not yet announced as of Dec 1"),
 ("SLGL", "SGT-610 Ph3 topline", ROLL, DEC, "topline not yet announced as of Dec 1"),
 ("VANI", "SLIM-1", DONE, "positive SLIM-1 topline (Nov 16)"),
 ("XENE", "NDA acceptance", ROLL, DEC, "NDA submitted Sep 17; acceptance not yet announced"),
]
D = json.load(open(root / "data/data.json")); B = {r["ticker"]: r for r in D}; hit = 0; miss = []
for t, sub, act, val, *note in P:
    r = B.get(t); found = False
    for c in (r or {}).get("cat_sched") or []:
        if c.get("st") not in ("up", "late") or not c.get("d") or c["d"] >= "2026-12-01" or sub.lower() not in str(c.get("e", "")).lower(): continue
        found = True; hit += 1
        if act == DONE: c["st"] = "done"; c["e"] = str(c["e"]).split(" — outcome:")[0] + " — outcome: " + val
        elif act == NOTE: c["st"] = "note"
        else:
            s, e, lab = val; c["s"], c["d"], c["lab"], c["st"] = s, e, lab, "up"; c["e"] = str(c["e"]) + " (Dec 1 check: " + (note[0] if note else "rolled") + ")"
    if not found: miss.append((t, sub))
json.dump(D, open(root / "data/data.json", "w"), separators=(",", ":"), ensure_ascii=False)
left = [(r["ticker"], c["d"], c.get("e", "")[:60]) for r in D if not str(r.get("ta", "")).startswith("Acquired") for c in r.get("cat_sched") or [] if c.get("d") and c["d"] < "2026-12-01" and c.get("st") in ("up", "late")]
print("updated", hit, "missed", miss); print("still overdue", len(left)); [print(" ", x) for x in left]
