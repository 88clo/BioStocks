"""Rebuild index.html from pipeline/template.html + data/*.json (compact JSON)."""
import re, json, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
import sys; sys.path.insert(0, str(root / "scripts")); import north_star; north_star.build()  # NORTH_STAR.md -> data/north-star.json
import subprocess as _sp; _sp.run([sys.executable, str(root / "scripts/ol_summary.py")], capture_output=True); _sp.run([sys.executable, str(root / "scripts/event_px.py")], capture_output=True)  # one-liners take (ol_sum) from the notes
t = (root / "pipeline" / "template.html").read_text(encoding="utf-8")
# strip any previously saved copy of the Brief overlay (a "save notes" copy re-imported via extract.py), then inject the current one
t = re.sub(r"<!-- (BRIEF|NAV|SYNTH2?)-START.*?<!-- (BRIEF|NAV|SYNTH2?)-END -->\n?", "", t, flags=re.S)
brief = (root / "pipeline" / "brief.html").read_text(encoding="utf-8") + (root / "pipeline" / "synth.html").read_text(encoding="utf-8") + (root / "pipeline" / "synth2.html").read_text(encoding="utf-8") + (root / "pipeline" / "assets.html").read_text(encoding="utf-8") + (root / "pipeline" / "nav.html").read_text(encoding="utf-8") + (root / "pipeline" / "v3.html").read_text(encoding="utf-8") + "<style>.v3-srcline{margin:28px 14px 8px;padding-top:10px;border-top:1px solid rgba(128,128,128,.25);font-size:11px;color:#8a8f98}.v3-notesbtn{opacity:.75}.v3-int-x{}body.v3-clean .callane .calta{white-space:normal!important;overflow:visible!important;text-overflow:clip!important;line-height:1.15;font-size:12px}body.v3-clean .v3-ol-x span{white-space:normal}body.v3-clean .v3-g1{grid-template-columns:1fr!important}body.v3-clean #brf svg{overflow:visible}.v3-gline{font-size:13px;color:#5b6270;margin:6px 0 14px}body.v3-clean svg.v3-halo text{paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round}body:not(.v3-clean) .v3-srcline{display:none}body.v3-clean .v3-int{display:none!important}body.v3-clean .v3-ol-x{white-space:normal!important;overflow:visible!important;text-overflow:clip!important}body.v3-clean .v3-tile .v{white-space:nowrap}</style><script>" + (root / "pipeline" / "guest.js").read_text(encoding="utf-8") + "</script>"
i = t.rfind("</body>")
t = t[:i] + brief + t[i:]
def rep(m):
    p = root / "data" / f"{m.group(1)}.json"
    raw = p.read_text(encoding="utf-8") if p.exists() else ""
    if not raw.strip(): return ""
    try: txt = json.dumps(json.loads(raw), ensure_ascii=False, separators=(",", ":"))
    except json.JSONDecodeError: txt = raw
    return txt.replace("</", "<\\/")
out = re.sub(r"\{\{DATA:([A-Za-z0-9_-]+)\}\}", rep, t)
(root / "index.html").write_text(out, encoding="utf-8")
print(f"built index.html {len(out)//1024} KB")

# Thesis audit on every build (Nov 25 2026): calls are computed live from price, so a written thesis can drift out of step
# with its call. tests/thaudit.py loads the page headless and counts stale caps, missing lines, generic CEO notes and any
# hand-written thesis whose direction disagrees with the page's call. Skipped quietly if Playwright/Chrome is missing.
import subprocess, sys
if "--no-audit" not in sys.argv and (root / "tests/thaudit.py").exists():
    try:
        r = subprocess.run([sys.executable, str(root / "tests/thaudit.py")], capture_output=True, text=True, timeout=180)
        lines = [l for l in r.stdout.splitlines() if l.strip()]
        bad = [l for l in lines[1:] if l.split() and l.split()[0] in ("stale_cap", "call_mismatch", "generic_ceo", "odd_phrase", "err") and len(l.split()) > 1 and l.split()[1] != "0"]
        print("audit:", lines[0] if lines else (r.stderr.strip().splitlines() or ["no output"])[-1])
        for l in bad: print("  AUDIT WARNING:", l)
    except Exception as e:
        print("audit skipped:", e)
# Keep data.json's stored calls in step with the page (Nov 26 2026): offline scripts read data.json.
if "--no-audit" not in sys.argv and (root / "scripts/sync_calls.py").exists():
    try:
        r = subprocess.run([sys.executable, str(root / "scripts/sync_calls.py")], capture_output=True, text=True, timeout=180)
        print((r.stdout.strip().splitlines() or [r.stderr.strip()[-200:]])[-1])
    except Exception as e:
        print("sync_calls skipped:", e)

