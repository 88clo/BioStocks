"""Snapshot check (Dec 17 2026): the page's live Snapshot (window.SNAP, shortcut S) must equal scripts/snapshot.py's numbers
for the same build (calls in data/data.json are synced from the page by a full build). Also checks the overlay opens on
desktop and in iPhone 15 emulation with no page errors. Optional screenshot paths: --shots <desktop.png> <phone.png>.
Run from the repo root after a build: python3 tests/snapshot_check.py"""
import asyncio, json, os, sys, importlib.util, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
# independent recount from data/data.json (calls synced by a full build) and data/book.json
def recount(D, BK):
    A = [r for r in D if r.get("ta") and "Acquired" not in str(r["ta"])]; LONG, SHORT = {"STRONG BUY", "LONG"}, {"STRONG SHORT", "SHORT"}
    book = {q["t"]: q.get("side") or ("s" if q.get("w", 0) < 0 else "l") for q in BK.get("positions", [])}
    srt = lambda X, st: sorted(X, key=lambda r: (r.get("call") != st, r["ticker"]))
    L = srt([r for r in A if r.get("call") in LONG], "STRONG BUY"); Sh = srt([r for r in A if r.get("call") in SHORT], "STRONG SHORT")
    mc = lambda R: sum(r.get("mc") or 0 for r in R); caps = sorted(r["mc"] for r in A if r.get("mc")); m = len(caps)
    return {"n": {"long": len(L), "short": len(Sh), "total": len(A)}, "book": {"long": sum(v == "l" for v in book.values()), "short": sum(v == "s" for v in book.values())},
            "cap": {"total": mc(A), "long": mc(L), "short": mc(Sh), "median": (caps[m // 2] if m % 2 else (caps[m // 2 - 1] + caps[m // 2]) / 2)},
            "longs": [{"t": r["ticker"], "book": r["ticker"] in book} for r in L], "shorts": [{"t": r["ticker"], "book": r["ticker"] in book} for r in Sh]}
from playwright.async_api import async_playwright
want = recount(json.load(open(root / "data/data.json")), json.load(open(root / "data/book.json")))
STORED = json.load(open(root / "data/snapshot-latest.json"))
shots = sys.argv[sys.argv.index("--shots") + 1:] if "--shots" in sys.argv else []
URL = "file://" + str(root / "index.html")
async def main():
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1440, "height": 1000}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
        await pg.goto(URL); await pg.wait_for_timeout(6000)
        got = await pg.evaluate("window.SNAP()")
        if {k: got["n"][k] for k in want["n"]} != want["n"]: bad.append(("n", got["n"], want["n"]))
        if got["book"] != want["book"]: bad.append(("book", got["book"], want["book"]))
        # the stored snapshot (scripts/snapshot.py, from the same page code) must match the live page: flavors and causes
        if STORED.get("n") != got["n"]: bad.append(("stored n", STORED.get("n"), got["n"]))
        for sd in ("long", "short"):
            a_ = [(f["k"], f["n"], f["ex"]) for f in got["flav"][sd]["top"]]; b_ = [(f["k"], f["n"], f["ex"]) for f in STORED["flav"][sd]["top"]]
            if a_ != b_: bad.append(("flavors " + sd, a_, b_))
        # every long and every short appears exactly once across the theme groups (top 3 + other), and group counts add up
        for sd, lst in (("long", "longs"), ("short", "shorts")):
            F = got["flav"][sd]; seen = [x["t"] for f in F["top"] for g in f["groups"] for x in g["tk"]] + [x["t"] for g in F["other"]["groups"] for x in g["tk"]]
            if sorted(seen) != sorted(x["t"] for x in got[lst]) or len(seen) != len(set(seen)): bad.append(("groups " + sd, len(seen), len(got[lst])))
            for f in F["top"]:
                if sum(g["n"] for g in f["groups"]) != f["n"] or any(g["n"] != len(g["tk"]) for g in f["groups"]): bad.append(("group counts", f["k"]))
        dd = await pg.evaluate("window.SNAP_DIFF()")
        if dd and sum(len(c["items"]) for c in dd["causes"]) != len(dd["flips"]): bad.append(("cause items", sum(len(c["items"]) for c in dd["causes"]), len(dd["flips"])))
        if STORED.get("diff") and dd and [(c["k"], c["n"]) for c in dd["causes"]] != [(c["k"], c["n"]) for c in STORED["diff"]["causes"]]: bad.append(("causes", dd["causes"], STORED["diff"]["causes"]))
        if any(abs(got["cap"][k] - want["cap"][k]) > 1e6 for k in want["cap"]): bad.append(("cap", got["cap"], want["cap"]))  # within $1M (float sum order)
        for k in ("longs", "shorts"):
            if [x["t"] for x in got[k]] != [x["t"] for x in want[k]] or [x["book"] for x in got[k]] != [x["book"] for x in want[k]]: bad.append((k, "lists differ"))
        await pg.click("#n5snapBtn"); await pg.wait_for_timeout(500)
        if not await pg.query_selector("#snapOv .sc"): bad.append(("desktop", "overlay did not open"))
        if shots: await (await pg.query_selector("#snapOv .sc")).screenshot(path=shots[0])
        await pg.keyboard.press("Escape"); await pg.wait_for_timeout(200)
        await pg.keyboard.press("s"); await pg.wait_for_timeout(300)
        if not await pg.query_selector("#snapOv"): bad.append(("desktop", "shortcut S did not open"))
        ctx = await b.new_context(**p.devices["iPhone 15"]); ph = await ctx.new_page(); ph.on("pageerror", lambda e: errs.append("phone: " + str(e)[:160]))
        await ph.goto(URL); await ph.wait_for_timeout(6000)
        await ph.click("[data-snapopen]"); await ph.wait_for_timeout(600)
        if not await ph.query_selector("#snapOv .sc"): bad.append(("phone", "sheet did not open"))
        w = await ph.evaluate("[document.documentElement.scrollWidth, innerWidth]")
        if w[0] > w[1]: bad.append(("phone", "horizontal scroll", w))
        if len(shots) > 1: await ph.screenshot(path=shots[1])
        t = (await ph.query_selector("#snapOv [data-snapt]"))
        if t: await t.click(); await ph.wait_for_timeout(1000)
        await b.close()
    print("snapshot:", json.dumps({"n": want["n"], "book": want["book"]}), "flavor coverage", STORED["flav"]["long"]["coverage"], STORED["flav"]["short"]["coverage"])
    print("mismatches", len(bad), bad, "page errors", len(errs), errs[:3])
    sys.exit(1 if bad or errs else 0)
asyncio.run(main())
