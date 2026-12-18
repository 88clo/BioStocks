"""Fetch quarterly balance-sheet / cash-flow lines from Yahoo's fundamentals-timeseries endpoint.
Cached to cache/fund/<TICKER>.json (git-ignored)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from yahoo import get as yget, Blocked   # sequential, paced, honest UA, stops at the first refusal (Dec 18 2026)
root = pathlib.Path(__file__).resolve().parents[1]
cache = root / "cache" / "fund"; cache.mkdir(parents=True, exist_ok=True)
TYPES = ["quarterlyCashCashEquivalentsAndShortTermInvestments", "quarterlyCashAndCashEquivalents",
         "quarterlyOtherShortTermInvestments", "quarterlyLongTermInvestments", "quarterlyTotalDebt",
         "quarterlyOrdinarySharesNumber", "quarterlyShareIssued", "quarterlyNetIncome", "quarterlyOperatingCashFlow",
         "quarterlyFreeCashFlow", "quarterlyTotalRevenue", "quarterlyDilutedAverageShares",
         "quarterlyIssuanceOfCapitalStock"]
def get(tk):
    url = ("https://query2.finance.yahoo.com/ws/fundamentals-timeseries/v1/finance/timeseries/"
           f"{tk.replace('.','-')}?type={','.join(TYPES)}&period1=1690000000&period2=1800000000")
    try:
        body = yget(url, timeout=25)
        if body is None: return tk, "404"
        j = json.loads(body)
        out = {}
        for res in j["timeseries"]["result"] or []:
            ty = res["meta"]["type"][0]
            vals = [v for v in res.get(ty) or [] if v]
            out[ty.replace("quarterly", "")] = {v["asOfDate"]: v["reportedValue"]["raw"] for v in vals}
        (cache/f"{tk}.json").write_text(json.dumps(out)); return tk, "ok" if out else "empty"
    except Blocked: return tk, "blocked"
    except Exception: return tk, "fail"
if __name__ == "__main__":
    ts = sys.argv[1:] or sorted({r["ticker"] for r in json.load(open(root/"data/data.json"))})
    res = {}
    for t in ts:
        k, v = get(t); res[k] = v
        if v == "blocked": print("stopped: Yahoo refused or cooling down; the rest keep their cached data"); break
    bad = {k: v for k, v in res.items() if v != "ok"}
    print(f"{len(ts)} tickers, {len(ts)-len(bad)} ok; problems: {bad}")
