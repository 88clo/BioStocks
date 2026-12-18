"""Dec 18 2026: text that quoted pre-review numbers after the long/short review, plus two launch-odds judgements the
widened wholeco check raised. Text only, except CHRS and ZVRA pos_comm (with reasons)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); I = {r["ticker"]: r for r in D}
def rep(t, k, a, b):
    s = I[t].get(k) or ""
    if a in s: I[t][k] = s.replace(a, b)
rep("VSTM", "val_note", "valued separately at a $150M peak", "valued separately as a marketed product (US$150M sales peak)")
rep("WVE", "val_note", "Peak $1.0B (~1,000 US exon-53 boys at ~$800K net, with share) is unchanged.", "Peak $600M: ~2.5K exon-53 patients US+EU at ~$800K net; approved exon-53 drugs sell ~$0.5B a year.")
rep("GHRS", "ol_sum", "priced at ~23% odds vs our 57%.", "priced at ~23% odds vs our 45% (Phase 3 not yet started; EOP2 meeting 1Q27).")
rep("MPLT", "val_note", "35% odds, efficacy 3, peak $2B:", "35% odds, peak $1.2B (later entrant at ~$15K net, about half KarXT's PANSS effect):")
I["CHRS"]["pos_comm"] = 0.6
I["CHRS"]["pos_comm_why"] = "LOQTORZI runs at ~$56M/yr, ~47% of a $120M peak and growing; the gap to peak is modest, the risk is the company's cash, not the launch"
I["ZVRA"]["pos_comm"] = 0.7
I["ZVRA"]["pos_comm_why"] = "MIPLYFFA runs at ~$151M/yr, half of a US-only $300M peak, after the EU's negative CHMP opinion"
json.dump(D, open(p, "w"), ensure_ascii=False)
tp = root / "data/theses.json"; T = json.load(open(tp)); a = T["theses"].get("ABSI") or {}
if "a $2.5B peak" in (a.get("th_miss") or ""): a["th_miss"] = a["th_miss"].replace("a $2.5B peak", "a $1.2B hair-loss peak")
json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("text after review fixed")
