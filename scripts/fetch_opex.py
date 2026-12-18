"""Operating costs for the rNPV (Dec 18 2026): data/opex.json, from SEC XBRL company concepts.

For every covered company that sells something (quarterly revenue in our data, or an approved lead), the trailing-twelve-month
(TTM) R&D, SG&A and revenue, so the DCF can charge a commercial company's real cost base instead of the category's
percent-of-sales assumption alone (see dcf-assumptions.json "commercial_costs").

TTM = latest fiscal year + current year-to-date - prior year-to-date (10-K and 10-Q values); a 10-K alone when it is the latest.
SG&A = SellingGeneralAndAdministrativeExpense, else GeneralAndAdministrativeExpense + SellingAndMarketingExpense.
Revenue = Revenues, else RevenueFromContractWithCustomerExcludingAssessedTax, else RevenueFromContractWithCustomerIncludingAssessedTax.
Foreign filers (20-F, IFRS) usually have none of these us-gaap tags and get no entry (the model then uses the category
assumptions only, as before).
Run: python3 scripts/fetch_opex.py   (about 4 requests per company with revenue, ~2 minutes)
"""
import datetime, json, pathlib, time, urllib.error, urllib.request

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


def d(s):
    return datetime.date.fromisoformat(s)


def ttm(js):
    """Trailing twelve months from a duration concept; None if nothing recent."""
    if not js:
        return None
    rows = {}
    for u, xs in js.get("units", {}).items():
        if u != "USD":
            continue
        for x in xs:
            if not x.get("start") or not x.get("form", "").startswith(("10-K", "10-Q")):
                continue
            rows[(x["start"], x["end"])] = x["val"]  # later filings overwrite restated values
    if not rows:
        return None
    dur = {k: (d(k[1]) - d(k[0])).days for k in rows}
    E = max(k[1] for k in rows)
    if d(E) < datetime.date.today() - datetime.timedelta(days=500):
        return None
    cur = [k for k in rows if k[1] == E]
    yr = [k for k in cur if 350 <= dur[k] <= 380]
    if yr:
        return {"val": rows[yr[0]], "end": E, "how": "FY"}
    ytd = max(cur, key=lambda k: dur[k])
    n = dur[ytd]
    # prior-year YTD of the same length and the fiscal year that ended in between
    prev = [k for k in rows if abs((d(ytd[1]) - d(k[1])).days - 365) <= 10 and abs(dur[k] - n) <= 10]
    fy = [k for k in rows if 350 <= dur[k] <= 380 and d(ytd[0]) - datetime.timedelta(days=10) <= d(k[1]) <= d(ytd[0]) + datetime.timedelta(days=10)]
    if prev and fy:
        return {"val": rows[fy[0]] + rows[ytd] - rows[prev[0]], "end": E, "how": "TTM"}
    if 80 <= n <= 100:  # a lone quarter: annualise
        return {"val": 4 * rows[ytd], "end": E, "how": "4x quarter"}
    return {"val": rows[ytd] * 365 / n, "end": E, "how": "annualised YTD"}


def first(base, names):
    for nm in names:
        v = ttm(get(base + nm + ".json"))
        time.sleep(0.12)
        if v:
            return v, nm
    return None, None


def main():
    tick = {v["ticker"].upper(): v["cik_str"] for v in json.load(open(ROOT / "cache" / "company_tickers.json")).values()}
    D = json.load(open(ROOT / "data" / "data.json"))
    out = {}
    for r in D:
        t = r["ticker"]
        sells = (r.get("rev_q") or 0) > 0 or str(r.get("stage") or "").startswith("Approved")
        if not sells or "Acquired" in (r.get("ta") or "") or t.upper() not in tick:
            continue
        base = f"https://data.sec.gov/api/xbrl/companyconcept/CIK{int(tick[t.upper()]):010d}/us-gaap/"
        rd, _ = first(base, ["ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"])
        sg, nm = first(base, ["SellingGeneralAndAdministrativeExpense"])
        if not sg:
            g, _ = first(base, ["GeneralAndAdministrativeExpense"])
            s, _ = first(base, ["SellingAndMarketingExpense", "SellingExpense"])
            if g:
                sg = {"val": g["val"] + (s["val"] if s and s["end"] == g["end"] else 0), "end": g["end"], "how": g["how"]}
        rv, _ = first(base, ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "RevenueFromContractWithCustomerIncludingAssessedTax"])
        if not (rd or sg):
            continue
        out[t] = {"rd": rd and rd["val"], "sga": sg and sg["val"], "rev": rv and rv["val"],
                  "end": max(x["end"] for x in (rd, sg, rv) if x), "how": (rd or sg)["how"], "src": "SEC XBRL (10-K/10-Q)"}
    json.dump(out, open(ROOT / "data" / "opex.json", "w"), indent=0, sort_keys=True)
    print(len(out), "companies with R&D/SG&A")


if __name__ == "__main__":
    main()
