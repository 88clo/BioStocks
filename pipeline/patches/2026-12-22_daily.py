"""Dec 22 2026 daily run: filings since the Dec 21 weekly that change (or confirm) inputs. Idempotent.

SANA  $100M registered direct priced Dec 21 at $2.26 (8-K Dec 21; 424B5 d206605d424b5): 29,735,314 shares + 14,513,114 pre-funded
      = 44.248M; net ~$99.5M (424B5 Use of Proceeds). Cash $121.7M (Sep 30) -> $221.2M; FD 307.0M -> 351.25M (the balance step had
      added only the common shares to the cover count). Runway ~3.4 -> ~6.2 quarters (into 2028); financing-risk factor 0.8 -> 0.9.
MGNX  Lorigerlimab (PD-1xCTLA-4) discontinued Dec 21 after SAEs incl. two Grade 4 immune events in the LINNET 3 mg/kg cohort; FDA
      partial clinical hold (8-K Item 8.01). Not in our value (lead is MGC026); catalyst row closed as bad.
TRDA  Partner Vertex's VX-670 (DM1) GALILEO interim (8-K Dec 21): safe; no splicing correction up to 8 mg/kg; 12 mg/kg 24.5% at day
      15 (n=4) and 38.6% at day 120 (n=3). All OLE patients move to 12 mg/kg; next update 2H27. Program odds unchanged (mixed,
      tiny n); note and schedule updated.
AUTL  FY2026 AUCATZYL net revenue ~$160M (+115%), above the raised >=$150M guide (8-K Ex.99.1 Dec 21). $300M ALL peak stands.
GLSI  $1.0M insider placement (Chairman, 62,305 shares at $16.05; closes ~Dec 30): cash $5.9M -> $6.9M, FD +0.062M. Going-concern
      financing risk unchanged.
ANNX  Call text only: the model call moved to SHORT on the price (+14%); the reason still opened "Long".
Theses: views on names the model moved to WATCH/AVOID on the price no longer open with "Long:"/"Short:" (thesis audit).
ZLAB  New undrawn RMB300M (~$45M) Industrial Bank revolver replacing the one that expired in May (8-K Dec 21): no change."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-22"; SEC = "https://www.sec.gov/Archives/edgar/data/"

def setbal(r, cash, fd, note):
    r["inputs"] = dict(r.get("inputs") or {}, fd_shares_m=round(fd, 4))
    r["cash"] = cash; r["mc"] = r["price"] * fd * 1e6; r["cash_pct_mc"] = round(cash / r["mc"], 4); r["cash_note"] = note

# ---------------------------------------------------------------- SANA
r = IX["SANA"]; src = SEC + "1770121/000119312526505350/sana-20261221.htm"; src2 = SEC + "1770121/000119312526505312/d206605d424b5.htm"
if r.get("cash", 0) < 200e6:
    burn = 121.7e6 / 3.4
    setbal(r, 121.7e6 + 99.5e6, 307.0 + 29.735314 + 14.513114,
           "Sep 30 $121.7M + ~$99.5M net from the Dec 21 $100M registered direct at $2.26 (closes ~Dec 22)")
    r["runway_q"] = round(r["cash"] / burn, 1)
for e in r.get("odds_ev", []):
    if e["f"] == "financing_risk":
        e.update({"lr": 0.9, "why": "~$221M after the Dec 21 $100M raise funds into 2028; SC451 data needs more", "src": src2})
if not any("registered direct" in c.get("e", "") for c in r["cat_sched"]):
    r["cat_sched"].append({"t": "Dec '26", "e": "$100M registered direct offering", "s": "2026-12-21", "d": "2026-12-21", "lab": "Dec 21", "p": 1, "st": "done",
                           "dd": "2026-12-21", "out": "29.7M shares + 14.5M pre-funded at $2.26, net ~$99.5M, the day the SC451 IND was cleared", "src": src})
r.update({
    "call_reason": "Short: the 14-month islet result that drives the stock is one patient given donor cells (UP421). SC451 was cleared for its first human trial on Dec 21 and has no human data; the same-day $100M raise at $2.26 funds the company into 2028.",
    "pitch": "The 14-month UP421 result is one patient with donor islets, not SC451; a {cap} cap on a product with no human data, Vertex far ahead, and {cash} of cash after the Dec 21 raise.",
    "sci_risk": "Very early; hypoimmune durability and tumorigenicity unproven at scale.",
    "val_note": "Odds from the framework at Phase 1 (IND cleared Dec 21 2026): islet replacement is validated (Lantidra; UP421 in one patient), first product of its kind. Dec 21 $100M raise (net ~$99.5M, 44.2M shares incl. pre-funded) is in cash and shares. Peak $2.5B kept.",
    "last_verified": TODAY, "inputs_reviewed": TODAY})
r["inputs"] = dict(r["inputs"], date=TODAY, src_bal=src2, events="Dec 21 2026: SC451 IND cleared; $100M registered direct at $2.26 (29.7M shares + 14.5M pre-funded, net ~$99.5M). Cash $221.2M pro forma, runway into 2028.")

# ---------------------------------------------------------------- MGNX
r = IX["MGNX"]; src = SEC + "1125345/000112534526000083/mgnx-20261221.htm"
for c in r["cat_sched"]:
    if c["e"].startswith("Lorigerlimab 3 mg/kg") and c.get("st") != "done":
        c.update({"st": "done", "k": 0, "s": "2026-12-21", "d": "2026-12-21", "lab": "Dec 21", "dd": "2026-12-21", "outcome": "bad", "src": src,
                  "out": "Discontinued: SAEs incl. two Grade 4 immune events in 17 of 20 patients; FDA partial clinical hold; partnering explored"})
sf = str(r.get("stage_full") or "")
if "discontinued Dec 21" not in sf:
    r["stage_full"] = sf.replace("Lorigerlimab no longer pursued in platinum-resistant ovarian cancer.", "").rstrip() + " Lorigerlimab discontinued Dec 21 2026 (Grade 4 immune events, FDA partial hold); partnering explored."
r["inputs_reviewed"] = TODAY; r["last_verified"] = TODAY
r["inputs"] = dict(r.get("inputs") or {}, events="Dec 21 2026: lorigerlimab discontinued after Grade 4 immune SAEs (LINNET), FDA partial clinical hold; it was not in our value.")

# ---------------------------------------------------------------- TRDA
r = IX["TRDA"]; src = SEC + "1689375/000110465926139617/tm2632498d1_8k.htm"
for pg in r.get("programs", []):
    if pg["name"].startswith("VX-670"):
        pg["note"] = "Dec 21 2026 GALILEO interim (Vertex): safe; no splicing correction up to 8 mg/kg; 12 mg/kg 38.6% mean correction at day 120 (n=3). All OLE patients move to 12 mg/kg; next update 2H27."
if not any("GALILEO" in c.get("e", "") for c in r["cat_sched"]):
    r["cat_sched"] += [
        {"t": "Dec '26", "e": "VX-670 (Vertex, DM1) GALILEO Ph1/2 interim", "s": "2026-12-21", "d": "2026-12-21", "lab": "Dec 21", "p": 3, "st": "done", "dd": "2026-12-21",
         "out": "Mixed: no splicing correction up to 8 mg/kg; 12 mg/kg 38.6% at day 120 (n=3); safe", "src": src},
        {"t": "2H27", "e": "VX-670 12 mg/kg multi-dose splicing update (Vertex)", "s": "2027-07-01", "d": "2027-12-31", "lab": "2H27", "p": 2, "st": "up", "src": src}]
r["inputs_reviewed"] = TODAY; r["last_verified"] = TODAY
r["inputs"] = dict(r.get("inputs") or {}, events="Dec 21 2026: Vertex VX-670 GALILEO interim mixed (only 12 mg/kg corrects splicing, n=3); next update 2H27. ELEVATE-44 Cohort 1 data still due by YE2026.")

# ---------------------------------------------------------------- AUTL
r = IX["AUTL"]; src = SEC + "1730463/000173046326000156/autlex-991pr211226.htm"
for pg in r.get("programs", []):
    if pg["name"].startswith("AUCATZYL"):
        pg["note"] = "FY2026 ~$160M net revenue (+115%, preliminary, Dec 21), above the >=$150M guide; Q3 $41.2M, 57% gross margin; peak $300M judged (~700 treated a year US+EU at ~$450K); 80% odds of reaching it while loss-making"
r["inputs_reviewed"] = TODAY
r["inputs"] = dict(r.get("inputs") or {}, events="Dec 21 2026: preliminary FY2026 AUCATZYL revenue ~$160M, above guidance; 2027 guidance in early January.")

# ---------------------------------------------------------------- GLSI
r = IX["GLSI"]; src = SEC + "1799788/000149315226057775/ex99-1.htm"
if r.get("cash", 0) < 6.5e6:
    setbal(r, 5.9e6 + 1.0e6, (r["inputs"].get("fd_shares_m") or 14.678) + 0.062305,
           "Sep 30 $5.9M + $1.0M Chairman placement (62,305 shares at $16.05, closes ~Dec 30)")
r["inputs_reviewed"] = TODAY
r["inputs"] = dict(r["inputs"], events=str(r["inputs"].get("events") or "") + " Dec 22: $1.0M placement to the Chairman at $16.05 (6-month lock-up); financing risk unchanged.")

# ---------------------------------------------------------------- ZLAB
r = IX["ZLAB"]; src = SEC + "1704292/000162828026080654/zlab-20261217.htm"
r["inputs_reviewed"] = TODAY
r["inputs"] = dict(r.get("inputs") or {}, events="Dec 17 2026: new RMB300M (~$45M) Industrial Bank revolver replacing the expired one; undrawn, so cash and debt unchanged.")

# ---------------------------------------------------------------- ANNX: call text (model call moved WATCH -> SHORT on the price; text still opened "Long")
r = IX["ANNX"]
if r.get("call_reason", "").startswith("Long:"):
    r["call_reason"] = "At {cap} the price pays for a GBS-only drug: tanruprubart beat placebo with one infusion (Ph3, n=241), but the US filing slipped to 1Q27 because FDA wants IGOS data beside the single trial, and the peak is only {peak}."

THP = root / "data/theses.json"; THJ = json.load(open(THP)); th = THJ["theses"].get("ANNX") or {}
if str(th.get("th_view", "")).startswith("Long:"):
    th["th_view"] = IX["ANNX"]["call_reason"]; json.dump(THJ, open(THP, "w"), ensure_ascii=False, indent=1)

# Thesis views that still open with a long/short stance after the model call moved to WATCH/AVOID on the price (thesis audit
# call_mismatch): drop the stance word only; the fact that follows stays.
import re
for t, th in THJ["theses"].items():
    r = IX.get(t); v = str(th.get("th_view") or "")
    if not r or str(r.get("call") or "").upper() not in ("WATCH", "AVOID"): continue
    m = re.match(r"(?:strong\s+)?(?:long|short)\b[^:]{0,20}:\s*", v, re.I)
    if m:
        rest = v[m.end():]; th["th_view"] = rest[:1].upper() + rest[1:]; print("thesis stance dropped:", t)
json.dump(THJ, open(THP, "w"), ensure_ascii=False, indent=1)

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched SANA MGNX TRDA AUTL GLSI ZLAB")

# ---------------------------------------------------------------- triage handled + move notes
TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {
    "ZLAB|2026-12-21|financing": ("no change", "New ~$45M bank credit line replaces an expired one; undrawn, so cash and debt are unchanged"),
    "GLSI|2026-12-22|financing": ("updated", "$1.0M from the Chairman at $16.05 lifts cash to ~$7M; still needs a real raise for the Ph3"),
    "SRRK|2026-12-22|filing, no press release (items 1.01)": ("no change", "New Cambridge HQ sublease from Apr 2027; an operating cost, nothing new on value"),
    "AUTL|2026-12-21|guidance": ("updated", "FY2026 AUCATZYL ~$160M (+115%), above guidance; our $300M ALL peak stands"),
    "CTY|2026-12-21|price shock": ("no change", "-18% with no company filing since Dec 14; nothing new on value"),
    "EBS|2026-12-21|price shock": ("no change", "+12% with no company filing; nothing new on value"),
    "EIKN|2026-12-21|price shock": ("no change", "+16% with no company filing or release found; nothing new on value"),
    "MGNX|2026-12-21|other news": ("updated", "Lorigerlimab dropped after Grade 4 immune events and an FDA hold; it was not in our value"),
    "SANA|2026-12-21|conference data": ("updated", "$100M raise at $2.26 (44M shares): cash ~$221M, runway into 2028; short case unchanged"),
    "FTH|2026-12-21|price shock": ("no change", "+17% with no company filing; nothing new on value"),
    "GYRE|2026-12-21|price shock": ("no change", "+18% with no new filing (last 8-K Dec 16); nothing new on value"),
    "NRXP|2026-12-21|price shock": ("no change", "+16%; only an annual-meeting vote filing (Dec 18); nothing new on value"),
    "VKTX|2026-12-21|price shock": ("no change", "-28%: AbbVie licensed a rival obesity drug (Raynovent), denting takeover hopes"),
}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)

MH = root / "data/move-notes-hand.json"; m = json.load(open(MH))
MOVES = {
    "DERM": {"why": "Dec 9: Emrosi added to the largest US PBM's commercial formulary from Jan 1; Dec 15 +13% with no release", "kind": "signal",
             "src": "https://www.rttnews.com/3721847/journey-medical-derm-expands-rosacea-drug-emrosi-coverage-effective-january-2027.aspx"},
    "TRDA": {"why": "Dec 8 −17% with no filing, selling ahead of YE ELEVATE-44 data; Dec 21 partner VX-670 data mixed", "kind": "flow",
             "src": SEC + "1689375/000110465926139617/tm2632498d1_8k.htm"},
    "SANA": {"why": "Dec 21: FDA cleared the SC451 IND (+32%); a $100M direct offering at $2.26 was priced the same day", "kind": "signal",
             "src": SEC + "1770121/000119312526504334/sana-20261221.htm"},
}
for t, v in MOVES.items():
    assert len(v["why"]) <= 110, (t, len(v["why"]))
    m[t] = dict(v, asof=TODAY)
json.dump(m, open(MH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES), "move notes:", len(MOVES))
