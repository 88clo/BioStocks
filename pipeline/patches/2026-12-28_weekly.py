"""Dec 28 2026 weekly run: stale-input reviews, a past catalyst on a book name, one balance fix, triage notes. Idempotent.

TLSA  Flagged "tier-1 M&A" by the stale scan, but the two Dec 24 6-Ks (Ex.99.1) are insider share purchases: Executive
      Chairman Gabriele Cerrone (via Panetta Partners) bought 724,637 shares, now 45.5M / 34.29%; CEO Ivor Elrifi bought 42,270
      shares (now ~6.0M). No deal, no change to the program or cash. Signed off unchanged.
      Source: https://www.sec.gov/Archives/edgar/data/1723069/000121390026132769/ea031657401ex99-1.htm and
      https://www.sec.gov/Archives/edgar/data/1723069/000121390026132766/ea031657301ex99-1.htm
LEGN  Book name whose next catalyst (competitor anito-cel FDA decision, Dec 23) had passed. FDA granted Gilead's Zenddmya
      (anito-cel) accelerated approval on Dec 22 in 4L+ multiple myeloma (iMMagine-1: ORR 95%, CR 61%; FDA-adjudicated ORR 83%;
      no parkinsonism or GBS on the label). LEGN -12% that day (XBI -1.7%). The late-line competitor was already in our inputs
      (Dec 14 events note), so peak, odds and call are unchanged; the event is recorded as done and the next dated item becomes
      CARTITUDE-5/-6 timing (1H27). Source: https://www.fiercepharma.com/pharma/gilead-myeloma-car-t-zenddmya-anito-cel-wins-fda-nod-rival-jj-legends-carvykti
NMRA  Consistency 'balance' flag: our cash $57.4M with no debt vs the 10-Q's $85.7M cash and $53.3M term debt at Sep 30.
      Restated on one basis: Sep 30 cash $85.7M + the Dec 10 PIPE $30.0M gross (4.8M shares + 83.3M pre-funded at $0.3407,
      already in fd_shares) = $115.7M, debt $53.3M. Net cash $62.4M (was $57.4M).
      Source: https://www.sec.gov/Archives/edgar/data/1885522/ (8-K Dec 10 2026, 10-Q Nov 16 2026)
IONS  Partner-terms flag (8-K Dec 23): after its Aug 1 opt-out, AstraZeneca pays Ionis $374M ($187M in 2026, $187M mid-2027),
      royalties up to mid-single digits on eplontersen, a $50M US cardiomyopathy milestone and up to $575M sales milestones.
      Not the lead (olezarsen). Recorded in the events note only; the cash will show in the Dec 31 balance sheet. Owner to judge
      whether the $374M (~8% of the cap) should be valued before then on a SHORT.
      Source: https://www.sec.gov/Archives/edgar/data/874015/000114036126049478/ef20088499_8k.htm"""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
TODAY = "2026-12-28"
def note(r, why):
    ev = (r.get("inputs") or {}).get("events") or ""
    if ev in ("None", "none"): ev = ""
    if "Dec 28:" not in ev:
        r["inputs"] = dict(r.get("inputs") or {}, events=(ev + " Dec 28: " + why).strip())

r = IX["TLSA"]; r["inputs_reviewed"] = TODAY
note(r, "Dec 24 6-Ks are insider share purchases (Exec Chairman to 34.3%, CEO 42K shares), not a deal; inputs unchanged.")

r = IX["LEGN"]
done = {"t": "Dec 22", "e": "Competitor anito-cel (Gilead Zenddmya) FDA decision, 4L+ multiple myeloma", "s": "2026-12-22", "d": "2026-12-22",
        "lab": "Dec 22", "p": 5, "st": "done", "k": 1,
        "out": "Approved (accelerated) Dec 22 in 4L+ MM; ORR 95% (FDA-adjudicated 83%); no parkinsonism on label. LEGN -12% that day",
        "dd": "2026-12-22", "src": "https://www.fiercepharma.com/pharma/gilead-myeloma-car-t-zenddmya-anito-cel-wins-fda-nod-rival-jj-legends-carvykti"}
cs = [c for c in (r.get("cat_sched") or []) if "anito-cel" not in (c.get("e") or "")]
r["cat_sched"] = [done] + cs
nxt = next((c for c in cs if c.get("st") == "up"), None)
if nxt:
    r.update({"catalyst": "CARTITUDE-5/-6 (frontline MM) readout timing, not yet disclosed; Carvykti sales vs the new Zenddmya launch",
              "cat_timing": "1H27", "cat_date": nxt["d"], "cat_lab": nxt["lab"], "cat_mos": 7.391590013140604,
              "next_cat": {"lab": nxt["lab"], "d": nxt["d"], "s": nxt["s"], "e": nxt["e"], "k": nxt.get("k", 1), "n": 2},
              "nc": nxt["lab"] + " " + nxt["e"]})
r["inputs_reviewed"] = TODAY
note(r, "Gilead's Zenddmya (anito-cel) approved Dec 22 in 4L+ MM (already expected in inputs); LEGN -12%. Peak and odds unchanged.")

r = IX["NMRA"]
r["cash"] = 85654000.0 + 30.0e6; r["debt"] = 53301000.0
r["inputs"] = dict(r.get("inputs") or {}, cash_note="Sep 30 2026 cash $85.7M (10-Q) + Dec 10 PIPE $30.0M gross; term debt $53.3M (10-Q)")
r["inputs_reviewed"] = TODAY
note(r, "cash restated as Sep 30 cash + Dec 10 $30M PIPE, with the $53.3M term loan as debt (net $62.4M, was $57.4M).")

r = IX["IONS"]
note(r, "AZ opt-out terms (8-K Dec 23): $374M ($187M 2026, $187M mid-2027), eplontersen royalty up to mid-single digits, $50M CM milestone, $575M sales milestones. Not yet in value.")

json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("patched TLSA, LEGN, NMRA, IONS")

TH = root / "data/triage-handled.json"; h = json.load(open(TH))
NOTES = {"TLSA|2026-12-28|M&A": ("no change", "Not a deal: the chairman and CEO bought shares on Dec 24; nothing changes our view")}
for k, (s, n) in NOTES.items():
    assert len(n) <= 100, (k, len(n))
    h[k] = {"status": s, "note": n, "asof": TODAY}
json.dump(h, open(TH, "w"), ensure_ascii=False)
print("triage-handled:", len(NOTES))
