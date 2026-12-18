"""Partner-terms watch (Dec 18 2026) -> data/partner-flags.json.

data/partners.json holds the lead program's partner economics (territory, profit split, royalties in/out, development cost
share, milestones) read from filings by hand. Deal terms change through 8-Ks: a new license, an amended collaboration, an
opt-in/opt-out, a terminated agreement or a royalty sale. This flags every recent 8-K (data/8k.json, plus the plain headline
in data/8k-headlines.json when present) whose items or headline say so, so the weekly digest lists the names whose
partners.json entry needs a re-read (or a new entry).
Run: python3 scripts/partners_watch.py   (weekly.py runs it after the 8-K scan; no network)
"""
import json, pathlib, re, datetime as dt

ROOT = pathlib.Path(__file__).resolve().parents[1]
KEY = re.compile(r"licens|collaborat|co-?commerciali|co-?develop|royalt|profit[- ]shar|opt[- ](in|out)|option exercise|partner", re.I)


def main():
    K = json.load(open(ROOT / "data/8k.json")).get("rows", []) if (ROOT / "data/8k.json").exists() else []
    H = json.load(open(ROOT / "data/8k-headlines.json")) if (ROOT / "data/8k-headlines.json").exists() else {}
    P = json.load(open(ROOT / "data/partners.json"))
    since = (dt.date.today() - dt.timedelta(days=21)).isoformat()
    flags = []
    for r in K:
        if r.get("date", "") < since:
            continue
        h = H.get(r.get("url"), {}) if isinstance(H, dict) else {}
        head = " ".join(str(x) for x in [r.get("plain"), r.get("title"), h.get("plain") if isinstance(h, dict) else h] if x)
        items = " ".join(r.get("item_l", []))
        agree = bool(re.search(r"material agreement|agreement ended", items))
        if KEY.search(head) or (agree and (r["t"] in P or not head)):
            flags.append({"t": r["t"], "date": r["date"], "url": r.get("url"), "headline": head[:160],
                          "known": r["t"] in P, "why": "terms on file: re-read" if r["t"] in P else "no terms on file: add if the lead is affected"})
    json.dump({"built": dt.date.today().isoformat(), "flags": flags}, open(ROOT / "data/partner-flags.json", "w"), indent=1, ensure_ascii=False)
    print(len(flags), "8-Ks with license/collaboration language;", sum(f["known"] for f in flags), "for names with terms on file")


if __name__ == "__main__":
    main()
