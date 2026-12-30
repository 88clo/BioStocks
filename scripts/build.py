"""Rebuild index.html from pipeline/template.html + data/*.json (compact JSON)."""
import re, json, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
import sys; sys.path.insert(0, str(root / "scripts")); import north_star; north_star.build()
import subprocess as _sp0; _sp0.run([sys.executable, str(root / "scripts/build_outreach.py")], capture_output=True); _sp0.run([sys.executable, str(root / "scripts/build_friends.py")], capture_output=True)  # CFO outreach page data  # NORTH_STAR.md -> data/north-star.json
import subprocess as _sp; _sp.run([sys.executable, str(root / "scripts/ol_summary.py")], capture_output=True); _sp.run([sys.executable, str(root / "scripts/event_px.py")], capture_output=True)  # one-liners take (ol_sum) from the notes
t = (root / "pipeline" / "template.html").read_text(encoding="utf-8")
# strip any previously saved copy of the Brief overlay (a "save notes" copy re-imported via extract.py), then inject the current one
t = re.sub(r"<!-- (BRIEF|NAV|SYNTH2?)-START.*?<!-- (BRIEF|NAV|SYNTH2?)-END -->\n?", "", t, flags=re.S)
brief = (root / "pipeline" / "brief.html").read_text(encoding="utf-8") + (root / "pipeline" / "synth.html").read_text(encoding="utf-8") + (root / "pipeline" / "synth2.html").read_text(encoding="utf-8") + (root / "pipeline" / "assets.html").read_text(encoding="utf-8") + (root / "pipeline" / "outreach.html").read_text(encoding="utf-8") + (root / "pipeline" / "friends.html").read_text(encoding="utf-8") + (root / "pipeline" / "review.html").read_text(encoding="utf-8") + (root / "pipeline" / "dcftool.html").read_text(encoding="utf-8") + (root / "pipeline" / "nav.html").read_text(encoding="utf-8") + (root / "pipeline" / "v3.html").read_text(encoding="utf-8") + ((root / "pipeline" / "phone.html").read_text(encoding="utf-8") if (root / "pipeline" / "phone.html").exists() else "") + ((root / "pipeline" / "snapshot.html").read_text(encoding="utf-8") if (root / "pipeline" / "snapshot.html").exists() else "") + "<style>.v3-srcline{margin:28px 14px 8px;padding-top:10px;border-top:1px solid rgba(128,128,128,.25);font-size:11px;color:#8a8f98}.v3-notesbtn{opacity:.75}.v3-int-x{}body.v3-clean .callane .calta{white-space:normal!important;overflow:visible!important;text-overflow:clip!important;line-height:1.15;font-size:12px}body.v3-clean .v3-ol-x span{white-space:normal}body.v3-clean .v3-g1{grid-template-columns:1fr!important}body.v3-clean #brf svg{overflow:visible}.v3-gline{font-size:13px;color:#5b6270;margin:6px 0 14px}body.v3-clean svg.v3-halo text{paint-order:stroke;stroke:var(--panel,#fff);stroke-width:3px;stroke-linejoin:round}body:not(.v3-clean) .v3-srcline{display:none}body.v3-clean .v3-int{display:none!important}body.v3-clean .v3-ol-x{white-space:normal!important;overflow:visible!important;text-overflow:clip!important}body.v3-clean .v3-tile .v{white-space:nowrap}</style><script>" + (root / "pipeline" / "guest.js").read_text(encoding="utf-8") + "</script>" + "<style>@media (max-width:1240px){#nav5{flex-wrap:wrap!important;height:auto!important;min-height:46px;white-space:normal!important;overflow:visible!important;row-gap:4px;padding:6px 12px!important}}.tab-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;position:relative;overscroll-behavior-x:contain}.tab-scroll.more-right{-webkit-mask-image:linear-gradient(to right,#000 calc(100% - 36px),rgba(0,0,0,.25));mask-image:linear-gradient(to right,#000 calc(100% - 36px),rgba(0,0,0,.25))}.touch-tip{position:fixed;z-index:100000;max-width:min(380px,90vw);background:#1f2937;color:#fff;font-size:13px;line-height:1.45;padding:8px 11px;border-radius:8px;display:none;box-shadow:0 8px 24px rgba(0,0,0,.25);white-space:pre-line;pointer-events:auto}.is-touch select,.is-touch input,.is-touch textarea{font-size:16px!important}@media (pointer:coarse){#nav5 button,#nav5 .n5-lens,#nav5 .n5-tab{min-height:38px}#brf button,#brf select,#brf input{min-height:38px}#brf .tk,.drawer .tk{display:inline-block;padding:4px 1px}#brf summary{min-height:34px;display:flex;align-items:center}}#brf{-webkit-overflow-scrolling:touch;overscroll-behavior:contain}@supports (height:100dvh){#n5pop{max-height:calc(100dvh - 60px)!important}}</style><script>" + (root / "pipeline" / "tablet.js").read_text(encoding="utf-8") + "</script>"
i = t.rfind("</body>")
# Dec 30 2026: PM-review model changes (no free stop option, trial-size cost, odds by development type, verdict flags, lead-asset rows on cards,
# final calls agreed with the PM). Runtime overlay, last so it sees every other script; idempotent. See changelog/2026-12-29.md in the artifact.
_ov = root / "pipeline" / "overlay_v18.html"
t = t[:i] + brief + (_ov.read_text(encoding="utf-8") if _ov.exists() else "") + t[i:]
def rep(m):
    p = root / "data" / f"{m.group(1)}.json"
    raw = p.read_text(encoding="utf-8") if p.exists() else ""
    if not raw.strip(): return ""
    try: txt = json.dumps(json.loads(raw), ensure_ascii=False, separators=(",", ":"))
    except json.JSONDecodeError: txt = raw
    return txt.replace("</", "<\\/")
out = re.sub(r"\{\{DATA:([A-Za-z0-9_-]+)\}\}", rep, t)
# Dec 21 2026: build stamp in the page and in version.json; the phone app compares them and reloads when the site is newer
import datetime as _dt; _v = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
out = out.replace("{{BUILD}}", _v); (root / "version.json").write_text(json.dumps({"v": _v}) + "\n")
# Dec 28 2026: ship large data blocks compressed (raw deflate, base64), inflated on first read by pipeline/zboot.js.
# 16.0 MB -> about a third. --raw keeps every block as plain JSON (for debugging or scripts/extract.py on old habits).
if "--raw" not in sys.argv:
    import zlib, base64
    _raw_n = len(out.encode())
    def _z(m):
        body = m.group(2)
        if len(body) < 8192: return m.group(0)
        c = zlib.compressobj(9, zlib.DEFLATED, -15); zb = c.compress(body.replace("<\\/", "</").encode("utf-8")) + c.flush()
        return m.group(1)[:-1] + ' data-z="1">' + base64.b64encode(zb).decode() + "</script>"
    out = re.sub(r'(<script type="application/json" id="[^"]+">)(.*?)</script>', _z, out, flags=re.S)
    _zn = [0]
    def _zj(m):
        attrs, body = m.group(1), m.group(2)
        if len(body) < 20000 or "type=" in attrs or "src=" in attrs: return m.group(0)
        _zn[0] += 1; c = zlib.compressobj(9, zlib.DEFLATED, -15); zb = c.compress(body.encode("utf-8")) + c.flush()
        return f'<script type="text/x-zjs" id="zjs-{_zn[0]}">' + base64.b64encode(zb).decode() + f"</script><script>ZRUN('zjs-{_zn[0]}')</script>"
    out = re.sub(r"<script([^>]*)>(.*?)</script>", _zj, out, flags=re.S)
    _boot = "<script>" + (root / "pipeline/vendor/fflate-0.8.2.umd.js").read_text(encoding="utf-8") + "</script><script>" + (root / "pipeline/zboot.js").read_text(encoding="utf-8") + "</script>"
    _hi = out.find('<meta charset="UTF-8">'); _hi = _hi + len('<meta charset="UTF-8">') if _hi >= 0 else out.find("<head>") + 6  # charset must stay in the first 1 KB
    out = out[:_hi] + _boot + out[_hi:]
    print(f"compressed data blocks: {_raw_n/1e6:.1f} MB -> {len(out.encode())/1e6:.1f} MB")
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

# NOSCRIPT_BANNER: previews that do not run scripts (e.g. the iPad file preview) show a pointer instead of an empty table
_ix = root / "index.html"
_h = _ix.read_text(encoding="utf-8")
_nb = ('<noscript><div style="position:sticky;top:0;z-index:99999;background:#fff4d6;color:#4a3a00;'
       'font:15px/1.5 -apple-system,system-ui,sans-serif;padding:14px 18px;border-bottom:1px solid #e6cf8a">'
       '<b>This preview does not run the dashboard.</b> Open the file in Safari or Chrome, or use the published link, '
       'to see the live dashboard. The numbers below are a stale placeholder.</div></noscript>')
if "This preview does not run the dashboard" not in _h:
    _h = _h.replace("<body", "\x00", 1)
    _i = _h.index("\x00"); _j = _h.index(">", _i)
    _h = _h[:_i] + "<body" + _h[_i+1:_j+1] + _nb + _h[_j+1:]
    _ix.write_text(_h, encoding="utf-8")
