"""Pull every interventional trial led by each covered company from ClinicalTrials.gov (API v2) and cache it.
Usage: python3 scripts/fetch_ctgov_pipelines.py [--limit N]
Writes data/ctgov/<TICKER>.json (raw studies, trimmed fields). Re-runs skip cached tickers younger than 7 days."""
import json, os, re, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'ctgov'); os.makedirs(OUT, exist_ok=True)
D = json.load(open(os.path.join(ROOT, 'data', 'data.json')))
UA = 'BioStocks research dashboard (88clo) contact@example.com'
SUFFIX = r'(,?\s+(inc\.?|incorporated|corp\.?|corporation|ltd\.?|limited|plc|n\.?v\.?|s\.?a\.?|a/s|ag|se|société anonyme|holdings?|group|co\.?))+$'

def sponsor_name(name):
    n = re.sub(r'\(.*?\)', '', name or '').strip()
    n = re.sub(SUFFIX, '', n, flags=re.I).strip(' ,.')
    return n

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
    for i in range(4):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:
            time.sleep(2 + 3 * i)
    return None

FIELDS = ','.join(['NCTId', 'BriefTitle', 'Phase', 'OverallStatus', 'Condition', 'InterventionName', 'InterventionType',
                   'InterventionOtherName', 'InterventionDescription', 'ArmGroupType', 'ArmGroupInterventionName', 'ArmGroupLabel', 'LeadSponsorName', 'CollaboratorName',
                   'StartDate', 'PrimaryCompletionDate', 'LastUpdatePostDate', 'HasResults', 'EnrollmentCount', 'StudyType'])

def fetch(t, name):
    q = sponsor_name(name) if ' ' in (name or '') and re.search(SUFFIX, name or '', re.I) else (name or '')
    studies, token = [], None
    while True:
        url = ('https://clinicaltrials.gov/api/v2/studies?' + urllib.parse.urlencode({
            'query.spons': q, 'filter.advanced': 'AREA[StudyType]INTERVENTIONAL', 'pageSize': 200, 'fields': FIELDS,
            **({'pageToken': token} if token else {})}))
        js = get(url)
        if js is None: return None
        studies += js.get('studies', [])
        token = js.get('nextPageToken')
        if not token or len(studies) > 1500: break
    return {'ticker': t, 'query': q, 'fetched': time.strftime('%Y-%m-%d'), 'studies': studies}

if __name__ == '__main__':
    lim = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    n = 0
    for r in D:
        t = r['ticker']; p = os.path.join(OUT, t + '.json')
        if os.path.exists(p) and time.time() - os.path.getmtime(p) < float(os.environ.get('CTG_MAX_AGE_H', 168)) * 3600: continue
        res = fetch(t, r.get('name') or t)
        if res is None: print('FAIL', t); continue
        if not res['studies']:  # registry sponsor names are often shorter ("Autolus" for "Autolus Therapeutics plc")
            w = res['query'].split()
            for q in ([' '.join(w[:2])] if len(w) > 2 else []) + ([w[0]] if len(w[0]) > 5 else []):
                alt = fetch(t, q)
                if alt and alt['studies']: alt['query'] = q; res = alt; break
        json.dump(res, open(p, 'w'))
        n += 1
        print(t, res['query'], len(res['studies']), flush=True)
        time.sleep(0.35)
        if lim and n >= lim: break
