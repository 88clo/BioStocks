"""Dec 29 2026 daily run (prices to Dec 28). Idempotent.

DERM  Dec 18 (PR Dec 21, 8-K filed Dec 28): Oaktree senior secured term loan up to $65M; $32.5M Tranche A funded, used to
      repay the $25.0M Runway Growth loan (+$1.25M exit fee). SOFR (2.75% floor) + 6.50%, interest-only to Dec 2029,
      matures Dec 2031, 3% exit fee. Debt $25.6M -> $33.1M; cash Sep 30 $22.3M -> ~$28.6M pro forma. Refinancing, no
      dilution; call unchanged. Source: https://www.sec.gov/Archives/edgar/data/1867066/000110465926141034/tm2632495d1_8k.htm
DRTS  Dec 28 6-K: Israel (AMAR, device division) approved Alpha DaRT in locally advanced/metastatic pancreatic cancer.
      Not the US cSCC lead (ReSTART pivotal topline 1Q27); ex-US approval of a secondary indication. DRAFT REJECTED
      (it set stage Approved / pos 1.0 for the lead). IMPACT pancreatic initial data now guided 1H27.
      Also Dec 28: public warrants' expiry moved one day (Mar 7 -> Mar 8 2027, $11.50 strike): nothing changes.
      Source: https://www.sec.gov/Archives/edgar/data/1871321/000121390026132831/ea031664701ex99-1.htm
NTHI  Dec 23 PR (8-K Dec 28): FDA preliminary comments before the Jan 7 2027 EOP1 Type B meeting outline accelerated
      approval via a randomized Ph3 (response rate), OS for full approval. Preliminary only (minutes to follow) and a
      randomized Ph3 is still needed: odds unchanged; meeting row dated Jan 7.
      Source: https://www.sec.gov/Archives/edgar/data/1979414/000182912626013858/neonctechnologies_ex99-1.htm
IRWD  Dec 23 8-K 5.02: Edward Myles (ex-Scholar Rock CFO/COO) named COO & CFO from Jan 1 2027. Nothing changes inputs.
AKBA  Dec 28 +16% vs XBI with no filing or company release; TDAPA expiry Dec 31 is the next test. Inputs unchanged.
GOSS  +31% vs XBI Dec 14-28 (Dec 15 +11%) with no release; only the Dec 22 resale S-3 for the Dec 7 PIPE (already in
      cash and shares). Hand move note: no news."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-29"

def ev(r, why):
    e = (r.get("inputs") or {}).get("events", "")
    if "Dec 29:" not in e:
        r["inputs"] = dict(r.get("inputs") or {}, events=(e + " Dec 29: " + why).strip())
    r["inputs_reviewed"] = TODAY

# DERM: refinancing
r = IX["DERM"]
r["debt"] = 33.1e6
r["debt_note"] = ("Oaktree term loan $32.5M (Tranche A, Dec 18 2026; SOFR+6.50%, 2.75% floor, IO to Dec 2029, due Dec 2031, 3% exit fee; "
                  "Tranche B $32.5M by mutual consent) + ~$0.6M other; the $25.0M Runway Growth loan was repaid")
r["cash"] = 28.6e6
r["cash_note"] = "Sep 30 2026 $22.3M + $32.5M Oaktree Tranche A - $25.0M Runway loan and $1.25M exit fee repaid (Dec 18 2026); before deal costs"
ev(r, "Dec 18 Oaktree $65M facility ($32.5M drawn) refinanced the $25M Runway loan to 2031; debt $33.1M, cash ~$28.6M.")

# DRTS: Israel pancreatic approval (not the lead), warrant expiry +1 day
r = IX["DRTS"]
for c in r.get("cat_sched") or []:
    if "IMPACT pancreatic" in c.get("e", "") and "1H27" not in c["e"]:
        c["e"] = "REGAIN recurrent GBM additional interim data (1Q27); IMPACT pancreatic initial data now guided 1H27"
ev(r, "Dec 28 Israel approved Alpha DaRT in advanced pancreatic cancer (ex-US, not the cSCC lead); public warrants now expire Mar 8 2027.")

# NTHI: FDA preliminary comments; meeting Jan 7
r = IX["NTHI"]
for c in r.get("cat_sched") or []:
    if "NEO100 Type B" in c.get("e", "") and c.get("st") == "up":
        c.update({"t": "Jan 7 '27", "s": "2027-01-07", "d": "2027-01-07", "lab": "Jan 7",
                  "note": "FDA preliminary comments (Dec 23): accelerated approval via a randomized Ph3 on response rate, OS for full approval; minutes to follow",
                  "src": "https://www.sec.gov/Archives/edgar/data/1979414/000182912626013858/neonctechnologies_ex99-1.htm"})
ev(r, "Dec 23 FDA preliminary comments: a randomized Ph3 could support accelerated approval; meeting Jan 7. Odds unchanged.")

ev(IX["IRWD"], "Dec 23 8-K: Edward Myles named COO and CFO from Jan 1 2027; nothing changes inputs.")
ev(IX["AKBA"], "Dec 28 +16% vs XBI with no filing or release; nothing changes inputs.")
ev(IX["GOSS"], "Dec 14-28 +31% vs XBI with no release; only the Dec 22 resale S-3 for the Dec 7 PIPE (already in).")

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched DERM DRTS NTHI; signed off IRWD AKBA GOSS")

TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "DERM|2026-12-28|financing": ("updated", "$32.5M Oaktree loan repaid $25M older debt; debt now ~$33M, due 2031, no dilution; view same"),
    "DRTS|2026-12-28|FDA": ("no change", "Israel approved the seeds in pancreatic cancer; US skin-cancer lead and odds unchanged"),
    "NTHI|2026-12-28|FDA": ("updated", "FDA draft comments allow a randomized Ph3 path; meeting Jan 7, odds unchanged until minutes"),
    "AKBA|2026-12-28|price shock": ("no change", "+16% in a day with no filing or news; Dec 31 price reset is still the test"),
    "IRWD|2026-12-28|filing, no press release (items 5.02)": ("no change", "New CFO/COO from Jan 1 (ex-Scholar Rock); no effect on our short view"),
    "DRTS|2026-12-28|listing notice": ("no change", "Public warrants ($11.50) now expire Mar 8 2027, one day later; nothing changes"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES))

MH = root / "data/move-notes-hand.json"; m = json.load(open(MH))
why = "Dec 15 +11%, no release; drifted up to the $10.48 Dec 7 PIPE price; only a Dec 22 resale S-3"
assert len(why) <= 110, len(why)
m["GOSS"] = {"why": why, "kind": "no news", "src": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001728117&type=&dateb=&owner=include&count=40", "asof": TODAY}
json.dump(m, open(MH, "w"), ensure_ascii=False)
print("move note: GOSS")
