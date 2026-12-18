"""Dec 18 2026 review, group 8 (ALLO AUTL CELC DSGN HRMY KOD OKUR RNA TENX XFOR). Each name was rebuilt from its Q3 2026
release / 8-Ks and then reconciled with our inputs. Only real errors are changed; agreed inputs are marked reviewed.

- CELC: lead peak $3.0B -> $1.5B. The stored basis counted the PIK3CA-mutant cohort and 1L inside the lead while the mutant
  cohort is also valued as its own program ($1.5B, 50%): a double count. Lead = approved PIK3CA wild-type 2L only (~40K
  eligible/yr US+EU x ~25% share x ~0.8 yr on drug x ~$120K net, rounded up for EU and duration). Launch odds 0.55 -> 0.70,
  matching our own note: HR ~0.24 in WT, NCCN Category 1 preferred (Jul 30), 78% of top-36 accounts ordering, 91% of lives
  covered (Q3 release Nov 2026).
- HRMY: cash $1,051.6M -> $466.6M. Harmony pays $585M cash at closing (1Q27) for Neurelis/VALTOCO (8-K Dec 2026), and VALTOCO
  is already valued as a program, so the purchase price must leave cash (the earlier $466.6M was exactly this; a balance
  check restored the gross figure). Milestones up to $550M are sales-based and not charged. val_note said "2x sales"; the
  model uses 1.5x - text corrected.
- KOD: net price $100K -> $10K a patient-year. Intravitreal anti-VEGF on 6-month dosing nets roughly $8-12K a year; $100K
  made the drug an "orphan" in the cost model and implied only 35K patients. Peak kept at $3.5B (judged) = ~350K patients x
  $10K; DCF category set to specialty (retina specialists, not primary care). KSI-101 PEAK Phase 3 met its primary and key
  secondary endpoints (Dec 16) - recorded.
- RNA (Atrium): cash $232.1M -> $293.6M pro forma ($15M BMS milestone + $50M October private placement, Q3 release); the
  market cap already uses the Nov 2 cover share count that includes the placement. ATR-1072 first patient dosed (done).
- ALLO: ALLO-329 first data (ACR, Nov 9): 8/10 SSc patients with >=5-pt mRSS gain, no grade >=3 CRS - recorded as done.
- AUTL: ALARIC (AL amyloidosis) at ASH Dec 2026: 6/6 complete hematologic response, recorded; AUCATZYL Q3 $41.2M (+95%),
  guide >= $150M - recorded; BOBCAT (progressive MS) first data moved to ECTRIMS Oct 2027.
- XFOR: 4WARD topline is guided for Q1 2028 (Q3 release); the stale "2H27 topline" row is removed.
- DSGN, OKUR, TENX: inputs agree with the filings (DSGN cash $208.6M, 12-week data 1Q27; OKUR cash $163.3M, OKI-219
  discontinued, OKI-345 IND 1H27; TENX LEVEL missed, cash $113.7M, no debt) - marked reviewed.
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p))
R = {r["ticker"]: r for r in D}
TODAY = "2026-12-18"

def done(r, match, out, dd, src):
    for e in r.get("cat_sched") or []:
        if match.lower() in str(e.get("e", "")).lower():
            e["st"] = "done"; e["out"] = out; e["dd"] = dd; e["src"] = src; e.pop("note", None)
            return True
    return False

# CELC
r = R["CELC"]
r["peak_sales"] = 1.5e9
r["peak_basis"] = "WT 2L HR+/HER2- only: ~40K/yr US+EU x 25% x ~0.8 yr x $120K (mutant valued separately)"
r["pos_comm"] = 0.70
r["pos_comm_why"] = "HR ~0.24 in WT; NCCN Cat 1 preferred; 78% of top accounts ordering, 91% of lives covered (Q3 2026)"
r["val_note"] = ("Launch odds 70%: a 76% cut in progression or death (HR ~0.24) in PIK3CA wild-type HR+/HER2- breast cancer, "
                 "NCCN Category 1, 78% of top accounts ordering at launch; weekly IV dosing is the drag. Lead = wild-type only; "
                 "the PIK3CA-mutant cohort (sNDA) is valued as its own program.")
r["inputs_reviewed"] = TODAY

# HRMY
r = R["HRMY"]
r["cash"] = 466.6e6
r["cash_note"] = "Sep 30 2026 cash $1,051.6M less the $585M Neurelis/VALTOCO upfront paid at closing (1Q27; 8-K Dec 2026)"
if isinstance(r.get("val_note"), str):
    r["val_note"] = r["val_note"].replace("2x sales", "1.5x sales")
for q in r.get("programs") or []:
    if "VALTOCO" in q.get("name", ""):
        q["note"] = "VALTOCO $311M in 2025, $272M through Q3 2026; $585M upfront deducted from cash; up to $550M sales milestones not charged"
r["inputs_reviewed"] = TODAY

# KOD
r = R["KOD"]
r["net_price"] = 10000
r["prevalence"] = 3000000
r["peak_basis"] = "~350K treated (wAMD/DR/RVO, US+EU) x ~$10K net a year on 6-month dosing = $3.5B (judged share)"
r["_catk"] = "specialty"
r["dcf_cat_why"] = "Retina-specialist market (anti-VEGF), not primary care; set because prevalence alone would read as primary care"
done(r, "KSI-101 PEAK", "Met primary and key secondary endpoints in MESI (Dec 16 2026); PINNACLE Ph3 next", "2026-12-16",
     "Kodiak press release Dec 16 2026")
r["inputs_reviewed"] = TODAY

# RNA (Atrium)
r = R["RNA"]
r["cash"] = 293.6e6
r["cash_note"] = "Pro forma: $232.1M at Sep 30 + $15M BMS milestone + $50M October private placement (Q3 2026 release)"
done(r, "first patient", "First patient dosed in Corventis Ph1/2 (Q3 2026 release)", "2026-11-12", "Atrium Q3 2026 release")
r["inputs_reviewed"] = TODAY

# ALLO
r = R["ALLO"]
done(r, "ALLO-329", "First RESOLUTION data (ACR Nov 9): 8/10 SSc with >=5-pt mRSS improvement; no DLT, no grade>=3 CRS", "2026-11-09",
     "Allogene press release Nov 9 2026")
r["inputs_reviewed"] = TODAY

# AUTL
r = R["AUTL"]
done(r, "ALARIC", "ASH Dec 2026: 6/6 complete hematologic response in AL amyloidosis (BCMA CAR-T); 1 death in cohort 2", "2026-12-14",
     "Autolus press release Dec 14 2026")
done(r, "B-ALL launch", "Q3 2026 AUCATZYL $41.2M (+95%); 2026 guide at or above $150M", "2026-11-10", "Autolus Q3 2026 8-K")
for e in r.get("cat_sched") or []:
    if "BOBCAT" in str(e.get("e", "")):
        e.update({"t": "Oct 2027", "e": "BOBCAT (progressive MS) first data at ECTRIMS", "s": "2027-10-01", "d": "2027-10-31", "lab": "Oct '27",
                  "st": "up", "src": "Autolus Q3 2026 release (moved from YE26/1Q27)"})
r["inputs_reviewed"] = TODAY

# XFOR
r = R["XFOR"]
r["cat_sched"] = [e for e in (r.get("cat_sched") or []) if not (str(e.get("lab")) == "2H27" and "topline" in str(e.get("e", "")).lower())]
r["inputs_reviewed"] = TODAY

for t in ("DSGN", "OKUR", "TENX"):
    R[t]["inputs_reviewed"] = TODAY

json.dump(D, open(p, "w"), ensure_ascii=False)
print("review group 8 applied: CELC, HRMY, KOD, RNA fixed; ALLO, AUTL, XFOR catalysts; DSGN, OKUR, TENX reviewed")
