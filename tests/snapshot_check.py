"""Snapshot check (Dec 17 2026): the page's live Snapshot (window.SNAP, shortcut S) must equal scripts/snapshot.py's numbers
for the same build (calls in data/data.json are synced from the page by a full build). Also checks the overlay opens on
desktop and in iPhone 15 emulation with no page errors. Optional screenshot paths: --shots <desktop.png> <phone.png>.
Run from the repo root after a build: python3 tests/snapshot_check.py"""
import asyncio, json, os, sys, importlib.util, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("snapshot", root / "scripts/snapshot.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
from playwright.async_api import async_playwright
want = S.snap(json.load(open(root / "data/data.json")), json.load(open(root / "data/book.json")), "")
shots = sys.argv[sys.argv.index("--shots") + 1:] if "--shots" in sys.argv else []
URL = "file://" + str(root / "index.html")
async def main():
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1440, "height": 1000}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
        await pg.goto(URL); await pg.wait_for_timeout(6000)
        got = await pg.evaluate("window.SNAP()")
        for k in ("n", "book"):
            if got[k] != want[k]: bad.append((k, got[k], want[k]))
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
    print("snapshot:", json.dumps({"n": want["n"], "book": want["book"], "cap": want["cap"]}))
    print("mismatches", len(bad), bad, "page errors", len(errs), errs[:3])
    sys.exit(1 if bad or errs else 0)
asyncio.run(main())
