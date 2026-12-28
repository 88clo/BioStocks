"""Split a dashboard index.html into data/*.json + pipeline/template.html.
Every <script type="application/json" id="X"> block becomes data/X.json and is
replaced by a {{DATA:X}} placeholder. build.py reverses this."""
import re, json, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else root / "index.html")
s = src.read_text(encoding="utf-8")
# Dec 28 2026: undo build.py's compression first (data-z JSON blocks, x-zjs code, the zboot/fflate scripts at the top)
import zlib, base64
_unz = lambda b64: zlib.decompress(base64.b64decode(b64.strip()), -15).decode("utf-8")
s = re.sub(r'(<script type="application/json" id="[^"]+") data-z="1">(.*?)</script>', lambda m: m.group(1) + ">" + _unz(m.group(2)).replace("</", "<\\/") + "</script>", s, flags=re.S)
s = re.sub(r'<script type="text/x-zjs" id="zjs-\d+">(.*?)</script><script>ZRUN\(\'zjs-\d+\'\)</script>', lambda m: "<script>" + _unz(m.group(1)) + "</script>", s, flags=re.S)
s = re.sub(r'<script>!function\(f\)\{typeof module.*?</script><script>/\* Dec 28 2026: data blocks ship compressed.*?</script>', "", s, count=1, flags=re.S)
pat = re.compile(r'(<script type="application/json" id="([^"]+)"[^>]*>)(.*?)(</script>)', re.S)
n = 0
def rep(m):
    global n
    k, body = m.group(2), m.group(3)
    out = root / "data" / f"{k}.json"
    if body.strip():
        try:
            out.write_text(json.dumps(json.loads(body), ensure_ascii=False, indent=1), encoding="utf-8")
        except json.JSONDecodeError:
            out.write_text(body, encoding="utf-8")
    else:
        out.write_text("", encoding="utf-8")
    n += 1
    return m.group(1) + "{{DATA:" + k + "}}" + m.group(4)
t = pat.sub(rep, s)
(root / "pipeline" / "template.html").write_text(t, encoding="utf-8")
print(f"extracted {n} blocks; template {len(t)//1024} KB")
