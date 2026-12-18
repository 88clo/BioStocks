"""Tax losses for the rNPV (Dec 18 2026): data/nol.json, from SEC XBRL company concepts.

For each covered company:
  - nol: the latest disclosed federal net operating loss carryforward (us-gaap OperatingLossCarryforwards, the largest value
    reported for the latest period end; it can mix federal and state when the filer tags them together, so it is an upper
    bound) -> src "10-K tax note";
  - else deficit: the latest accumulated deficit (RetainedEarningsAccumulatedDeficit < 0). The model then estimates NOLs as 70%
    of it (stock comp, R&D capitalisation under Sec. 174 and Sec. 382 limits after ownership changes mean NOLs are usually
    below the deficit) and flags it as an estimate.
Foreign filers (20-F, IFRS) usually have neither tag; they get no NOL credit.
Run: python3 scripts/fetch_nols.py   (about 2 requests per company, ~2 minutes)
"""
import json, pathlib, time, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parents[1]
UA = {"User-Agent": "BioStocks research admin@example.com"}


def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as f:
                return json.loads(f.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(1 + i)
        except Exception:
            time.sleep(1 + i)
    return None


def latest(js, sign=None):
    if not js:
        return None
    rows = [x for u in js.get("units", {}).values() for x in u if x.get("form", "").startswith(("10-K", "10-Q", "20-F"))]
    if sign == "neg":
        rows = [x for x in rows if x["val"] < 0]
    if not rows:
        return None
    end = max(x["end"] for x in rows)
    v = [x["val"] for x in rows if x["end"] == end]
    return {"val": max(v, key=abs), "end": end}


def main():
    tick = {v["ticker"].upper(): v["cik_str"] for v in json.load(open(ROOT / "cache" / "company_tickers.json")).values()}
    D = json.load(open(ROOT / "data" / "data.json"))
    out = {}
    for r in D:
        t = r["ticker"]
        if "Acquired" in (r.get("ta") or "") or t.upper() not in tick:
            continue
        cik = f"{int(tick[t.upper()]):010d}"
        base = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik}/us-gaap/"
        n = latest(get(base + "OperatingLossCarryforwards.json"))
        time.sleep(0.12)
        if n and n["val"] > 0 and n["end"] >= "2023-01-01":
            out[t] = {"nol": n["val"], "end": n["end"], "src": "10-K tax note"}
            continue
        d = latest(get(base + "RetainedEarningsAccumulatedDeficit.json"), "neg")
        time.sleep(0.12)
        if d and d["end"] >= "2023-01-01":
            out[t] = {"deficit": -d["val"], "end": d["end"], "src": "accumulated deficit"}
    json.dump(out, open(ROOT / "data" / "nol.json", "w"), indent=0, sort_keys=True)
    print(len(out), "companies;", sum("nol" in v for v in out.values()), "with disclosed NOLs")


if __name__ == "__main__":
    main()
