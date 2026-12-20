"""Dec 20 2026: act on the Today-page news triage (data/daily-triage.json, news since Dec 15): every tier-1 (14) and tier-2 (28)
row was read (8-K on EDGAR, cached filings, news for price shocks) and compared with our inputs. Most were already reflected by
the Dec 17 sweep and the Dec 18 wave-2 reviews; the gaps are fixed below. Every row's outcome is written to
data/triage-handled.json (key = "TICKER|date|kind" exactly as in daily-triage.json) so the page can show it.

Changes
- RYTM: AstraZeneca merger (8-K Dec 15) -> ta 'Acquired' like the INSM precedent; deal text now carries the CVR milestone
  (FDA approval in Prader-Willi hyperphagia by Dec 31 2030 for setmelanotide/clinical compounds, 2032 for the pipeline
  compound or a co-therapy), close timing (1H27; end date Jun 14 2027 + up to two 3-month extensions), $304M break fee.
- TNYA: CMO Whittemore Tingley steps down Jan 1 2027 (8-K 5.02 Dec 17); interim CMO Matthew Pollman -> val_note.
- CLDX: CFO succession (8-K 5.02 Dec 15): Robert Mecca (ex-Gilead) CFO from Jan 4 2027; Sam Martin retires ~Mar 31 -> val_note.
- SLS: Dec 14-15 -31% with no filing: tambiciclib (SLS009) Ph2 1L AML data at ASH (Dec 14) showed a narrow gap vs control
  (ORR 75% vs 63% across 39 evaluable). SLS009 is not valued; its undated topline catalyst is marked done. GPS lead unchanged.
- XENE: val_note said the MDD program is at 50% odds; the framework gives 70% (pivotal x4, prior Ph2 miss x0.7) -> text fixed.
No odds, cash, share or peak numbers changed; no call_override set. Idempotent."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
H = p.parent / "triage-handled.json"
TODAY = "2026-12-20"
SEC = "https://www.sec.gov/Archives/edgar/data/"

def add_note(r, s):
    v = str(r.get("val_note") or "")
    if s not in v: r["val_note"] = (v + " " + s).strip()

# RYTM: acquired target, INSM precedent
r = IX["RYTM"]
src = SEC + "1649904/000110465926137100/"
r["ta"] = "Acquired"
r["deal"] = ("AstraZeneca: $128.00 cash + one $14.00 CVR per share (definitive Dec 15 2026; ~$10.1B upfront). CVR pays on FDA approval "
             "for hyperphagia in Prader-Willi syndrome by Dec 31 2030 (setmelanotide/clinical compounds) or 2032 (pipeline compound or "
             "co-therapy). Close expected 1H27 (end date Jun 14 2027, up to two 3-month extensions); $304M break fee.")
r["call_reason"] = ("Being acquired by AstraZeneca for $128 cash + a $14 CVR on a Prader-Willi approval by 2030/2032 (definitive Dec 15, "
                    "close 1H27); the price tracks the deal terms, so we hold no fundamental view.")
for e in r.get("cat_sched") or []:
    if e.get("e", "").startswith("AstraZeneca acquisition close"): e.setdefault("src", src)
r["inputs_reviewed"] = TODAY

# TNYA: CMO departure
add_note(IX["TNYA"], "CMO Whittemore Tingley leaves Jan 1 2027 (8-K Dec 17); SVP Matthew Pollman interim CMO, search under way.")
IX["TNYA"]["inputs_reviewed"] = TODAY

# CLDX: planned CFO succession
add_note(IX["CLDX"], "CFO succession: Robert Mecca (ex-Gilead SVP Finance) CFO from Jan 4 2027; Sam Martin retires ~Mar 31 2027 (planned since Jul).")
IX["CLDX"]["inputs_reviewed"] = TODAY

# SLS: tambiciclib (SLS009) ASH data
r = IX["SLS"]
for e in r.get("cat_sched") or []:
    if e.get("e") == "SLS009 (CDK9) Ph2 1L AML topline" and e.get("st") != "done":
        e.update({"st": "done", "dd": "2026-12-14", "d": "2026-12-14", "s": "2026-12-14", "lab": "Dec 14",
                  "out": "ASH Dec 14: 1L AML ORR 75% vs 63% control across 39 evaluable (89% vs 40% in one subset); TP53 r/r 57% ORR, "
                         "mOS 8.8 mo; stock -31% Dec 14-15. Not valued.",
                  "src": "https://stocktwits.com/news-articles/markets/equity/sls-stock-rout-sellas-ceo-nothing-changed-drug-pipeline-retail-reassurances/cNdcEEDRacn"})
r["inputs_reviewed"] = TODAY

# XENE: stale odds in val_note
r = IX["XENE"]
old = "$1.5B peak at 50% (one positive pivotal;"
new = "$1.5B peak at ~70% (framework: one positive pivotal x4, prior Ph2 miss x0.7;"
if old in str(r.get("val_note") or ""): r["val_note"] = r["val_note"].replace(old, new)
r["inputs_reviewed"] = TODAY

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))

U, N, A = "updated", "no change", "already in"
ROWS = {
 # tier 1
 "XENE|2026-12-16|data": (U, "X-NOVA2 MDD win already a $1.5B program (framework 70%); val_note's stale '50%' fixed"),
 "ABSI|2026-12-15|data": (A, "+30.6 hairs/cm2 interim already in: rct_ph2_positive x1.3, odds 24%, cat done; stock -33%"),
 "CUVL|2026-12-16|data": (A, "CUV105 vitiligo miss in cat_sched + val_note; vitiligo not valued, EPP $90M peak"),
 "RZLT|2026-12-16|data": (A, "upLIFT 14/16 (p<0.0001) in odds_ev (pivotal_positive, single-arm); tumor HI 89%, $150M"),
 "ANNX|2026-12-15|data": (A, "ARCHER II GA missed Month-15, continues to M24 (3Q27): in cat_sched; GA unvalued"),
 "KYTX|2026-12-15|FDA": (A, "BLA accepted, Priority Review, PDUFA Jun 15 2027 in cat_sched; Filed odds 92%"),
 "GYRE|2026-12-16|FDA": (A, "China NMPA approval: stage Approved, pos 100%, launch 1H27 (Dec 17 sweep)"),
 "HRMY|2026-12-16|M&A": (A, "Neurelis $585M: cash $467M, VALTOCO program $400M at 95% (Dec 17 sweep)"),
 "PDSB|2026-12-16|financing": (A, "$10.98M milestone close: cash ~$30M, 198.7M fd shares incl. 79.6M pre-funded"),
 "AAPG|2026-12-15|data": (N, "ASH: single-arm combos in ven-resistant AML and pediatric Ph+ ALL (n=40); no input moves"),
 "ERAS|2026-12-15|financing": (A, "$400M at $16.50 (24.2M sh) + 10.3M Apeiron sh: cash $1,277M, 385.5M sh (Dec 18)"),
 "MLTX|2026-12-15|FDA": (A, "HS BLA accepted, PDUFA Sep 30 2027, no AdCom: in cat_sched and odds (89%)"),
 "MSLE|2026-12-15|financing": (A, "Hercules up to $60M: $10M drawn in debt, tranches in val_note"),
 "RYTM|2026-12-15|M&A": (U, "AZ $128 + $14 PWS CVR: ta set to Acquired (INSM precedent); deal text adds CVR terms"),
 # tier 2
 "TRAX|2026-12-17|filing, no press release (items 5.02)": (N, "Board change only (director retires, two added); no officer exit"),
 "ABVX|2026-12-15|price shock": (N, "+9% with Immuno GI peers, no news; NDA filing YE26 already in, odds 94%"),
 "ELDN|2026-12-18|filing, no press release (items 1.01)": (A, "Breakthrough T1D up to $20M ($2M upfront; repay <=$80M on sales) in cat_sched"),
 "ELDN|2026-12-17|filing, no press release (items 1.02,8.01)": (A, "ATM ended unused (in cat_sched); 4/4 new islet pts insulin-free, unvalued option"),
 "TNYA|2026-12-17|filing, no press release (items 5.02)": (U, "CMO Tingley leaves Jan 1, interim CMO named: noted in val_note; odds 5% unchanged"),
 "CMPX|2026-12-16|filing, no press release (items 5.02)": (N, "Employee option repricing to market; no officer exit, no input change"),
 "CLDX|2026-12-15|management change": (U, "New CFO Mecca Jan 4; Martin retires Mar 31 (planned): noted in val_note"),
 "DERM|2026-12-15|price shock": (N, "+13% on a $3 stock, no news found; PBM coverage Jan 1 already in"),
 "FATE|2026-12-15|price shock": (N, "+18% on a ~$1 stock, no news found; no new information"),
 "NRIX|2026-12-15|conference data": (A, "ASH 83% ORR, 18-mo PFS 54% (n=66) in call_reason/val_note; odds 33%"),
 "PYXS|2026-12-15|conference data": (A, "1L MICVO+pembro cORR 70% (n=10) / 50% (n=12) in cat_sched and call_reason"),
 "DRTS|2026-12-17|trial start": (N, "IDE for 10-pt recurrent brain-mets pilot; too early to value"),
 "IPSC|2026-12-17|trial start": (A, "CNTY-813 IND submitted: cat done, first data 2H27 in cat_sched"),
 "KZIA|2026-12-17|price shock": (N, "+16% (~2x volume), no news found; SABCS posters already a catalyst"),
 "PRLD|2026-12-17|trial start": (A, "PRT811 + daraxonrasib already a $500M program at 5%, IND 1Q27 in cat_sched"),
 "SABS|2026-12-17|trial start": (A, "SAFEGUARD enrolled (177): cat done, topline ~Q1 2028 in cat_sched"),
 "ETRA|2026-12-16|price shock": (N, "+26%, no filing; Dec 14 ASH sHLH claims data (12.6K episodes) = our pool already"),
 "IRON|2026-12-16|trial start": (A, "R&D day: NDA resubmission YE26, selcodebart Ph3 mid-27 already in odds_ev/cat_sched"),
 "OKYO|2026-12-16|trial start": (A, "NEPTUNE 50% sites live, topline end-2027 already in cat_sched"),
 "ORKA|2026-12-16|price shock": (A, "+16% after Dec 15 offering priced; shares 88.8M and cash already updated Dec 18"),
 "AQST|2026-12-15|price shock": (N, "+10% Dec 15, reversed Dec 16; no news; PDUFA Mar 16 2027 unchanged"),
 "CAPR|2026-12-15|price shock": (A, "-18% on Dec 14 8-K: CEO out, interim CEO, 45% layoffs; in val_note"),
 "IVVD|2026-12-15|price shock": (N, "+19% on a $0.5 stock, no news found; no new information"),
 "MANE|2026-12-15|price shock": (N, "+14% read-through from Absci's hair-loss data (ABSI -37%); our inputs unchanged"),
 "PVLA|2026-12-15|trial start": (A, "VIRTA cVM Ph3 first patient already in: $800M program at 61%, in call_reason"),
 "RLAY|2026-12-15|price shock": (A, "+16% on Dec 14 ASH ReInspire 75% VRR: already a $400M program at 84%"),
 "SGP|2026-12-15|price shock": (N, "-12% on thin volume (179K sh), no news found; no new information"),
 "SLS|2026-12-15|price shock": (U, "-31% Dec 14-15 on ASH tambiciclib data (ORR 75% vs 63%); SLS009 cat done, unvalued"),
}
out = json.load(open(H)) if H.exists() else {}
for k, (s, n) in ROWS.items():
    assert len(n) <= 100, (k, len(n))
    out[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(out, open(H, "w"), ensure_ascii=False, indent=1)
print(f"triage patch applied to {p.name}; {len(ROWS)} rows recorded in {H.name}")
