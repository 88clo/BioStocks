"""Polite access to Yahoo Finance's unofficial endpoints (Dec 18 2026).

Why: on Dec 18 2026 Yahoo answered every request with HTTP 429 for 6+ hours. We had been pulling 5 years of history
for ~430 tickers on every run (the cache is git-ignored, so each fresh container started empty), plus a second sweep
of ~400 requests 8-at-a-time with a browser user agent (moves_since.py), twice a night. Every Yahoo call now goes
through this module:
  - one request at a time, at least MIN_GAP seconds apart, across the whole process;
  - an honest user agent (never a browser's);
  - the first 429 / 403 stops ALL further Yahoo calls in this process (raises Blocked), and is recorded in
    data/yahoo-status.json (committed, so the next fresh checkout knows);
  - for COOLDOWN_H hours after a block, no Yahoo calls at all (raises Blocked at once) unless YAHOO_FORCE=1;
  - one retry for a transient network error, none for a refusal.
Usage: from yahoo import get, Blocked  ->  body = get(url)  (bytes, or None on 404)"""
import json, os, time, threading, pathlib, datetime as dt, urllib.request, urllib.error
root = pathlib.Path(__file__).resolve().parents[1]
UA = "BioStocks-dashboard/1.0 (research script; low volume)"
STATUS = root / "data/yahoo-status.json"
MIN_GAP = 1.0      # seconds between requests
COOLDOWN_H = 12    # hours to leave Yahoo alone after a refusal
_lock = threading.Lock(); _last = [0.0]; _blocked = [None]

class Blocked(Exception):
    pass

def _now(): return dt.datetime.now(dt.timezone.utc)
def status():
    try: return json.load(open(STATUS))
    except Exception: return {}
def _write(s):
    try: json.dump(s, open(STATUS, "w"), indent=1)
    except Exception: pass

def cooling_down():
    """The recorded block, if it is younger than COOLDOWN_H hours (and YAHOO_FORCE is not set)."""
    if os.environ.get("YAHOO_FORCE"): return None
    s = status(); b = s.get("blocked_at")
    if not b: return None
    try: age = (_now() - dt.datetime.fromisoformat(b)).total_seconds() / 3600
    except Exception: return None
    return s if age < COOLDOWN_H else None

def _block(code, url, who):
    _blocked[0] = f"HTTP {code}"
    s = status(); s.update(blocked_at=_now().isoformat(timespec="seconds"), code=code, by=who, url=url.split("?")[0])
    _write(s)

def get(url, timeout=20, who=None):
    who = who or pathlib.Path(os.sys.argv[0]).name
    if _blocked[0]: raise Blocked(f"Yahoo refused earlier in this run ({_blocked[0]})")
    cd = cooling_down()
    if cd: raise Blocked(f"Yahoo refused us at {cd['blocked_at']} (HTTP {cd.get('code')}); cooling down {COOLDOWN_H}h (YAHOO_FORCE=1 overrides)")
    for attempt in range(2):
        with _lock:
            wait = MIN_GAP - (time.time() - _last[0])
            if wait > 0: time.sleep(wait)
            _last[0] = time.time()
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=timeout) as r: body = r.read()
                s = status()
                if s.get("blocked_at"):   # first success after a block: clear it
                    s["cleared_at"] = _now().isoformat(timespec="seconds"); s.pop("blocked_at", None); _write(s)
                return body
            except urllib.error.HTTPError as e:
                if e.code == 404: return None
                if e.code in (429, 403):
                    _block(e.code, url, who); raise Blocked(f"Yahoo refused (HTTP {e.code})")
                err = e
            except Exception as e:
                err = e
        if attempt == 0: time.sleep(5)
    raise err
