"""Turn cached ClinicalTrials.gov studies (data/ctgov) plus our own asset notes into one record per pipeline asset,
value each asset with the same model we use for lead programs, and score how attractive it would be to buy.
Output: data/pipeline_assets.json  (read by pipeline/assets.html at build time)

Valuation (same conventions as valParts in template.html):
  value = 3x peak sales x PoS / 1.15^years - 60% x development cost still to spend
  PoS: industry likelihood of approval from each stage (BIO/Informa 2011-2020), adjusted by therapy area
  peak: median peak-sales estimate of the lead programs in our universe that treat the same indication (comparables);
        therapy-area median when fewer than two comparables
Buy lenses (non-lead, not licensed to a large partner):
  carve-out    favours shelved or off-strategy assets with human data, owners short of cash, value the market ignores
  structured   favours live mid/late-stage assets that need a funded trial the owner cannot pay for alone
"""
import json, os, re, collections, statistics as st, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'data', 'data.json')))
BY = {r['ticker']: r for r in D}
TODAY = datetime.date.today()

PH_ORD = {'EARLY_PHASE1': 0.5, 'PHASE1': 1, 'PHASE1/PHASE2': 1.5, 'PHASE2': 2, 'PHASE2/PHASE3': 2.5, 'PHASE3': 3, 'PHASE4': 4, 'NA': 0}
STAGE_OF = {0: 'Preclinical', 0.5: 'Phase 1', 1: 'Phase 1', 1.5: 'Phase 1/2', 2: 'Phase 2', 2.5: 'Phase 2/3', 3: 'Phase 3', 3.5: 'Filed', 4: 'Approved'}
YRS = {'Approved': 0, 'Filed': 1, 'Phase 3': 3, 'Phase 2/3': 4, 'Phase 2': 6, 'Phase 1/2': 7, 'Phase 1': 8, 'Preclinical': 10}
LOA = {'Approved': 1.0, 'Filed': 0.906, 'Phase 3': 0.578, 'Phase 2/3': 0.40, 'Phase 2': 0.153, 'Phase 1/2': 0.11, 'Phase 1': 0.079, 'Preclinical': 0.04}
TA_ADJ = {'onc': 0.7, 'heme': 1.5, 'rare': 1.3, 'cns': 0.85, 'inf': 1.15, 'eye': 1.0, 'cardio': 0.9, 'metab': 1.0, 'immuno': 1.05, 'other': 1.0}
DEV_COST = {10: 280e6, 8: 250e6, 7: 220e6, 6: 200e6, 4: 160e6, 3: 120e6, 1: 50e6, 0: 0}
PS_MULT, DISC = 3.0, 0.15

NOISE = re.compile(r'^(placebo|matching placebo|vehicle|saline|normal saline|sham|standard of care|soc|best supportive care|usual care|'
                   r'investigator.?s choice|observation|no intervention|control|dextrose|water|sugar pill|diluent|sodium chloride)\b', re.I)
SOC = set('''pembrolizumab nivolumab atezolizumab durvalumab ipilimumab cemiplimab dostarlimab carboplatin cisplatin oxaliplatin paclitaxel
nab-paclitaxel docetaxel gemcitabine pemetrexed fluorouracil 5-fu capecitabine irinotecan etoposide doxorubicin cyclophosphamide
bendamustine rituximab dexamethasone prednisone prednisolone methylprednisolone lenalidomide pomalidomide bortezomib carfilzomib
daratumumab azacitidine decitabine venetoclax cytarabine ibrutinib trastuzumab bevacizumab cetuximab panitumumab leucovorin folfox
folfiri fulvestrant letrozole anastrozole exemestane tamoxifen enzalutamide abiraterone osimertinib metformin insulin aflibercept
ranibizumab adalimumab methotrexate ustekinumab dupilumab semaglutide tirzepatide liraglutide atorvastatin rosuvastatin ezetimibe
aspirin acetaminophen ibuprofen midazolam rifampin itraconazole ketoconazole fluconazole omeprazole lansoprazole esomeprazole
warfarin heparin furosemide ondansetron filgrastim pegfilgrastim fludarabine busulfan melphalan tacrolimus mycophenolate
cyclosporine sirolimus temozolomide radiotherapy radiation sotorasib olaparib blinatumomab'''.split())
STOP = set('disease disorder disorders syndrome patients patient adult adults pediatric chronic acute advanced severe moderate mild with without and or of the in to for type stage refractory relapsed recurrent metastatic primary secondary healthy volunteers volunteer subjects participants cancer tumor tumors solid neoplasms carcinoma'.split())

def ta_class(text, ta=''):
    t = (text + ' ' + (ta or '')).lower()
    if re.search(r'cancer|tumou?r|carcinoma|lymphoma|leukemia|leukaemia|myeloma|sarcoma|melanoma|glioma|glioblastoma|neoplasm|oncolog|mds|myelodysplastic', t): return 'onc'
    if re.search(r'sickle|thalass|hemophilia|haemophilia|anemia|anaemia|neutropenia|thrombocytop|von willebrand|pnh|blood', t): return 'heme'
    if re.search(r'duchenne|rett|batten|lysosomal|fabry|pompe|gaucher|mps|hunter|cystinosis|rare|orphan|angioedema|amyloidosis|epidermolysis|menkes', t): return 'rare'
    if re.search(r'epilep|seizure|schizo|depress|bipolar|alzheimer|parkinson|als\b|neuropath|pain|migraine|adhd|sleep|psych|autism|neuro', t): return 'cns'
    if re.search(r'infect|viral|virus|hiv|hepatitis b|hbv|covid|influenza|bacter|fung|vaccine|rsv|cmv', t): return 'inf'
    if re.search(r'macular|retin|ocular|eye|glaucoma|uveitis|presbyopia|dry eye|stargardt', t): return 'eye'
    if re.search(r'heart|cardi|hypertension|atrial|lipid|cholesterol|triglycer|thrombo|stroke', t): return 'cardio'
    if re.search(r'obesity|diabet|mash|nash|metabolic|kidney|renal|ckd|liver|hepat', t): return 'metab'
    if re.search(r'psoriasis|dermatitis|eczema|lupus|arthritis|colitis|crohn|asthma|copd|hidradenitis|sclerosis|myasthenia|immun|celiac|urticaria|alopecia|vitiligo', t): return 'immuno'
    return 'other'

CODE = re.compile(r'\b([A-Z]{1,6}-?\d{2,}[A-Z0-9]*(?:-[A-Z0-9]+)?)\b')
GENERIC = re.compile(r'chemotherap|regimen|therapy$|standard|hidac|aromatase inhibitor|antibiotic|steroid|vitamin|supplement|cocktail|probe|midazolam|caffeine|digoxin|rosuvastatin|bupropion|omeprazole|warfarin|repaglinide|dextromethorphan|metoprolol|oral contraceptive|ethinyl|levonorgestrel', re.I)
def core(name):
    n = re.sub(r'^\s*\[?\s*\d{1,3}\s*[A-Z][a-z]?[\d,\sA-Za-z]*\]?\s*-?\s*(?=[A-Za-z])', '', name or '')  # [14C]-, 13C6-, 177Lu-
    n = re.split(r':|\bor placebo\b|\bversus\b|\bvs\.?\b', n, flags=re.I)[0]
    n = re.sub(r'\b(test|reference|new|final|commercial|clinical|prototype)?\s*formulation\s*\w*', '', n, flags=re.I)
    m = CODE.search(n)
    if m and not re.match(r'^(COVID|SARS|CD|IL|HLA|HER|PD|GLP|TNF|FAP|BCMA|KRAS|EGFR|ROR)-?\d', m.group(1)):
        return re.sub(r'^([A-Z]{1,6}-?\d{2,}[A-Z]?)-\d{3,4}$', r'\1', m.group(1))  # trial-number suffix: RGX-121-3102 -> RGX-121
    return n.strip()
MOA_RE = re.compile(r'inhibitor|agonist|antagonist|antibod|monoclonal|bispecific|targeting|targets|degrader|modulator|activator|blocker|gene therapy|gene editing|CRISPR|siRNA|antisense|oligonucleotide|mRNA|CAR[- ]?T|cell therapy|vaccine|conjugate|ADC|enzyme replacement|radioligand|peptide|fusion protein|small molecule|AAV|lentivir', re.I)
def norm(s):
    s = re.sub(r'\((.*?)\)', ' ', s or '').lower()
    s = re.sub(r'\b\d+(\.\d+)?\s*(mg|mcg|µg|ug|g|ml|mg/kg|iu|units?|%|x10\^?\d+|vg/kg|vg)\b.*$', '', s)
    s = re.sub(r'\b(tablets?|capsules?|injection|oral solution|infusion|iv|sc|subcutaneous|intravenous|low dose|high dose|dose \w+|cohort \w+|arm \w+|part \w+)\b', ' ', s)
    return re.sub(r'[^a-z0-9]', '', s)

def split_combo(name):
    return [p.strip() for p in re.split(r'\s+(?:\+|and|plus|with|in combination with|combined with|/)\s+|\s*\+\s*', name) if p.strip()]

def ph_of(study):
    ps = study['protocolSection'].get('designModule', {}).get('phases') or ['NA']
    return max(PH_ORD.get(p, 0) for p in ps)

def date(s):
    try:
        p = (s or '').split('-'); return datetime.date(int(p[0]), int(p[1]) if len(p) > 1 else 6, int(p[2]) if len(p) > 2 else 15)
    except Exception: return None

ACTIVE = {'RECRUITING', 'ACTIVE_NOT_RECRUITING', 'NOT_YET_RECRUITING', 'ENROLLING_BY_INVITATION'}
BIGCO = re.compile(r'ultragenyx|biomarin|sarepta|neurocrine|exelixis|alexion|horizon therapeutics|grifols|csl |thea|santen|bausch|pfizer|novartis|roche|genentech|merck|msd|astrazeneca|sanofi|gsk|glaxo|bristol|bms|lilly|abbvie|amgen|gilead|takeda|bayer|boehringer|'
                   r'johnson|janssen|novo nordisk|regeneron|vertex|biogen|daiichi|astellas|otsuka|eisai|ono pharma|chugai|servier|ipsen|jazz|incyte|'
                   r'shionogi|kyowa|sumitomo|teva|viatris|ucb|lundbeck|alnylam|biontech|moderna|beigene|hengrui|innovent|zai lab|norgine|corxel|tenacia|sun pharma', re.I)

# 1. gather candidate interventions per company -------------------------------------------------------------------------
raw = {}
ACROSS = collections.Counter()
for t in BY:
    p = os.path.join(ROOT, 'data', 'ctgov', t + '.json')
    if not os.path.exists(p): continue
    js = json.load(open(p)); q = (js.get('query') or '').lower()
    tok = q.split()[0] if q and len(q.split()[0]) >= 4 else q
    items, seen_norm = [], set()
    for s in js['studies']:
        ps = s['protocolSection']; sp = ps.get('sponsorCollaboratorsModule', {})
        lead = (sp.get('leadSponsor') or {}).get('name', '')
        colls = [c.get('name', '') for c in sp.get('collaborators') or []]
        own = tok and tok in lead.lower()
        iit = (not own) and any(tok in c.lower() for c in colls)
        if not own and not iit: continue
        arms = ps.get('armsInterventionsModule', {})
        exp = set()
        for a in arms.get('armGroups') or []:
            if a.get('type') in ('EXPERIMENTAL', None):
                for nm in a.get('interventionNames') or []: exp.add(re.sub(r'^\w[\w ]*?:\s*', '', nm).strip().lower())
        for iv in arms.get('interventions') or []:
            if iv.get('type') not in ('DRUG', 'BIOLOGICAL', 'GENETIC', 'COMBINATION_PRODUCT', 'OTHER'): continue
            nm = iv.get('name', '')
            if exp and nm.lower() not in exp: continue
            for part in split_combo(nm):
                part = core(part)
                if NOISE.match(part) or re.search(r'placebo|sham|vehicle|^(experimental|active|treatment|cohort|arm|group|part|dose)\b', part, re.I) or len(part) < 3 or GENERIC.search(part): continue
                k = norm(part)
                if not k or k in SOC or any(k.startswith(x) for x in ('pembrolizumab', 'nivolumab')): continue
                items.append(dict(name=part, key=k, desc=iv.get('description') or '', others=[norm(o) for o in iv.get('otherNames') or [] if norm(o)], study=s, own=own, iit=iit,
                                  lead=lead, colls=colls))
                if k not in seen_norm: seen_norm.add(k); ACROSS[k] += 1
    by_trial = collections.defaultdict(list)
    for it in items: by_trial[id(it['study'])].append(it)
    keep = []
    for grp in by_trial.values():
        has_code = any(CODE.search(i['name']) for i in grp)
        nkeys = len({i['key'] for i in grp})
        for i in grp:
            i['solo'] = nkeys == 1
            if has_code and not CODE.search(i['name']) and not i['others']: continue
            keep.append(i)
    raw[t] = keep
COMMON = {k for k, n in ACROSS.items() if n >= 4}  # an intervention in experimental arms at 4+ of our companies is a backbone drug

# 2. group into assets (union of names and other names) -----------------------------------------------------------------
def lead_keys(r):
    d = r.get('drug') or ''
    parts = [re.split(r'\s+—\s+|:', seg)[0] for seg in re.split(r'\s\+\s|;', d)]
    ks = set()
    for head in parts:
        for x in re.split(r'[/,]|\(|\)', head):
            k = norm(x)
            if len(k) >= 3 and (CODE.search(x) or len(k) >= 5): ks.add(k)
        ks |= {norm(c) for c in CODE.findall(head)}
    for a in r.get('assets') or []:
        if a.get('key'): ks |= {norm(x) for x in re.split(r'[/,;()]', a.get('name', '')) if len(norm(x)) >= 3}
    return {k for k in ks if len(k) >= 3}
import difflib
def is_lead(names, keys, lk):
    raw = [norm(n) for n in names] + [re.sub(r'[^a-z0-9]', '', n.lower()) for n in names] + list(keys)
    for k in lk:
        for x in raw:
            if not x: continue
            if k == x or (len(k) >= 5 and k in x) or (len(x) >= 5 and x in k) or (len(k) >= 6 and difflib.SequenceMatcher(None, k, x).ratio() >= 0.88): return True
    return False

assets_out = []
for t, items in raw.items():
    r = BY[t]
    parent = {}
    def find(x):
        while parent.get(x, x) != x: x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[rb] = ra
    for it in items:
        if it['key'] in COMMON: continue
        parent.setdefault(it['key'], it['key'])
        for o in it['others']:
            if o in COMMON or len(o) < 4: continue
            parent.setdefault(o, o); union(it['key'], o)
    groups = collections.defaultdict(list)
    for it in items:
        if it['key'] in COMMON: continue
        groups[find(it['key'])].append(it)
    lk = lead_keys(r)
    for g, its in groups.items():
        names = collections.Counter(i['name'] for i in its)
        keys = {i['key'] for i in its} | {o for i in its for o in i['others']}
        studies = {i['study']['protocolSection']['identificationModule']['nctId']: i for i in its}
        own_studies = [i for i in studies.values() if i['own']]
        pref = {re.match(r'[A-Za-z]+', c).group(0).upper() for c in re.findall(CODE, (r.get('drug') or '') + ' ' + ' '.join(a.get('name', '') for a in r.get('assets') or []))}
        codeok = any((re.match(r'[A-Za-z]+', CODE.search(i['name']).group(1)).group(0).upper() in pref) for i in its if CODE.search(i['name']))
        if not own_studies and not codeok: continue  # only other people's studies of a drug that is not one of the company's codes
        code = [n for n in names if re.search(r'[A-Za-z]{1,6}-?\d{2,}', n)]
        known = ' '.join([(r.get('drug') or '')] + [a2.get('name', '') for a2 in r.get('assets') or []]).lower()
        if not code and not any(i['solo'] and i['own'] for i in its) and not any(n.lower() in known for n in names): continue
        label = (sorted(code, key=lambda n: -names[n])[0] if code else names.most_common(1)[0][0]).strip()
        if len(label) > 44: label = label[:42].rsplit(' ', 1)[0] + '…'
        collc = collections.Counter()
        conds = collections.Counter(); phases = []; act = 0; last = None; res = False; enr = 0; partners = set(); first = None; trials = []
        for nct, i in studies.items():
            ps = i['study']['protocolSection']; stt = ps['statusModule']
            for c in ps.get('conditionsModule', {}).get('conditions') or []: conds[c.strip()] += 1
            ph = ph_of(i['study']); phases.append(ph)
            if stt.get('overallStatus') in ACTIVE: act += 1
            lu = date((stt.get('lastUpdatePostDateStruct') or {}).get('date')); last = max(last, lu) if last and lu else (lu or last)
            sd = date((stt.get('startDateStruct') or {}).get('date')); first = min(first, sd) if first and sd else (sd or first)
            res = res or bool(i['study'].get('hasResults'))
            enr += (ps.get('designModule', {}).get('enrollmentInfo') or {}).get('count') or 0
            if BIGCO.search(i['lead'] or ''): partners.add(i['lead'])
            for c in i['colls']:
                if BIGCO.search(c or ''): collc[c] += 1
            trials.append(dict(nct=nct, ph=STAGE_OF.get(min(ph, 3), 'Phase 1') if ph else 'n/a', st=stt.get('overallStatus', ''), t=ps['identificationModule'].get('briefTitle', '')[:140],
                               start=(stt.get('startDateStruct') or {}).get('date', ''), res=bool(i['study'].get('hasResults')), own=i['own']))
        partners |= {c for c, n in collc.items() if n >= max(2, 0.5 * len(studies))}
        conds = collections.Counter({c: n for c, n in conds.items() if not re.match(r'^(healthy|normal|hepatic impairment|renal impairment|drug interaction|bioavailability|bioequivalence|pharmacokinetic)', c, re.I)}) or conds
        mx = max(phases) if phases else 0
        moa_reg = ''
        for i in its:
            for sent in re.split(r'(?<=[.;])\s', i.get('desc') or ''):
                sent = re.sub(r'\s+', ' ', sent).strip()
                if not MOA_RE.search(sent) or re.match(r'^(it is|this|patients|participants|subjects|the study|in this|after|before|during|each|all|if)\b', sent, re.I): continue
                sent = re.sub(r'^.{0,40}?\b(is|are) (a|an|the)\s+', '', sent, count=1)
                sent = re.split(r'\s(?:comprised|consisting|administered|given|dosed|that will|which will|for the treatment)\b', sent)[0].strip(' ,.;')
                sent = sent.replace('\\[', '[').replace('\\]', ']').replace(' *', '')
                if 8 < len(sent) < 130 and not re.search(r'\bwill be\b|specifically', sent): moa_reg = sent[0].upper() + sent[1:]; break
            if moa_reg: break
        last_start = max((x['start'] for x in trials if x['start']), default='')
        assets_out.append(dict(ticker=t, asset=label, aliases=sorted({n for n in names if n != label})[:6], keys=sorted(keys),
                               lead=is_lead(list(names), keys, lk),
                               max_ph=mx, conds=[c for c, _ in conds.most_common(5)], n_trials=len(studies), n_active=act,
                               last_update=last.isoformat() if last else '', first_start=first.isoformat() if first else '',
                               has_results=res, enrollment=enr, moa_reg=moa_reg, partners=sorted(partners)[:4], last_start=last_start, trials=sorted(trials, key=lambda x: x['start'], reverse=True)[:12], src='ClinicalTrials.gov'))

for t in BY:
    xs = [a for a in assets_out if a['ticker'] == t]
    if not xs or any(a['lead'] for a in xs if (a['max_ph'] or 0) >= 2): continue
    r = BY[t]; lw = {w for w in re.findall(r'[a-z][a-z\-]{3,}', ' '.join([r.get('category') or '', r.get('indication') or '', r.get('ind_short') or '']).lower())} - STOP
    top = max((a['max_ph'] or 0) for a in xs)
    for a in xs:
        cw = {w for w in re.findall(r'[a-z][a-z\-]{3,}', ' '.join(a['conds']).lower())} - STOP
        if (a['max_ph'] or 0) >= top - 0.5 and lw and cw and len(lw & cw) / len(lw | cw) >= 0.15: a['lead'] = True; a['lead_by'] = 'indication'

for t in BY:
    xs = [a for a in assets_out if a['ticker'] == t]; leads = [a for a in xs if a['lead']]
    for a in xs:
        if a['lead']: continue
        cw = {c.lower() for c in a['conds']}
        for l in leads:
            lw = {c.lower() for c in l['conds']}
            if cw and lw and len(cw & lw) / len(cw | lw) >= 0.5 and abs((a['max_ph'] or 0) - (l['max_ph'] or 0)) <= 1:
                a['lead'] = True; a['lead_by'] = 'same indication as ' + l['asset']; break
OVR = json.load(open(os.path.join(ROOT, 'data', 'notes', 'asset_overrides.json')))

# 3. add our own asset notes (they carry stage, mechanism and indication for programs without registry trials) ------------
STG = lambda s: next((k for k in ['Approved', 'Filed', 'Phase 3', 'Phase 2/3', 'Phase 2', 'Phase 1/2', 'Phase 1', 'Preclinical'] if k.lower() in (s or '').lower()), 'Preclinical')
for r in D:
    for a in r.get('assets') or []:
        ks = {norm(x) for x in re.split(r'[/,;()]', a.get('name', '')) if len(norm(x)) >= 4}
        hit = next((x for x in assets_out if x['ticker'] == r['ticker'] and set(x['keys']) & ks), None)
        rec = dict(stage_note=a.get('stage'), moa=a.get('moa'), ind_note=a.get('indication'))
        if hit:
            hit.update({k: v for k, v in rec.items() if v}); hit['src'] = 'ClinicalTrials.gov + our notes'
            if a.get('key'): hit['lead'] = True
        else:
            assets_out.append(dict(ticker=r['ticker'], asset=a.get('name', ''), aliases=[], keys=sorted(ks), lead=bool(a.get('key')), max_ph=None,
                                   conds=[a.get('indication') or ''], n_trials=0, n_active=0, last_update='', first_start='', has_results=False,
                                   enrollment=0, partners=[], trials=[], src='Our notes', **rec))

# 3b. company pipeline pages (data/pipeline_pages/<T>.json, researched quarterly): fills preclinical and platform
#     programs the registry cannot see, gives the pipeline URL, and corrects stage, mechanism, partner and status.
PP = {}
PPDIR = os.path.join(ROOT, 'data', 'pipeline_pages')
if os.path.isdir(PPDIR):
    for f in os.listdir(PPDIR):
        if f.endswith('.json'):
            try: PP[f[:-5]] = json.load(open(os.path.join(PPDIR, f)))
            except Exception: pass
def pstage(st):
    t = (st or '').lower()
    if not t or t in ('unknown', 'n/a', 'na', 'none', 'undisclosed'): return None
    for k, v in [('approved', 'Approved'), ('market', 'Approved'), ('filed', 'Filed'), ('bla', 'Filed'), ('nda', 'Filed'), ('2/3', 'Phase 2/3'), ('3', 'Phase 3'),
                 ('1/2', 'Phase 1/2'), ('2', 'Phase 2'), ('1', 'Phase 1'), ('ind', 'Preclinical'), ('preclin', 'Preclinical'), ('discover', 'Preclinical'), ('research', 'Preclinical'), ('platform', 'Platform')]:
        if k in t: return v
    return 'Preclinical'
for t, pg in PP.items():
    if t not in BY: continue
    xs = [a for a in assets_out if a['ticker'] == t]
    for pr in pg.get('programs') or []:
        names = [pr.get('name') or ''] + list(pr.get('aliases') or [])
        ks = {norm(core(n)) for n in names if len(norm(core(n))) >= 3}
        hit = next((a for a in xs if ks & ({norm(a['asset'])} | {norm(x) for x in a['aliases']})), None)
        stg = 'Platform' if pr.get('platform') else pstage(pr.get('stage'))
        ind = '; '.join(pr.get('indications') or [])
        if stg is None and not hit: stg = 'Preclinical'
        rec = dict(moa=pr.get('moa') or None, page_stage=stg, page_src=pr.get('source') or pg.get('pipeline_url'), modality=pr.get('modality'))
        stt = (pr.get('status') or '').lower()
        if hit:
            hit.update({k: v for k, v in rec.items() if v}); hit['src'] = hit['src'] + ' + company page'
            if ind and not hit.get('ind_note'): hit['ind_note'] = ind
        else:
            hit = dict(ticker=t, asset=(pr.get('name') or '')[:44], aliases=[x for x in pr.get('aliases') or []][:4], keys=sorted(ks), lead=is_lead(names, ks, lead_keys(BY[t])),
                       max_ph=None, conds=list(pr.get('indications') or [])[:4], n_trials=0, n_active=0, last_update='', last_start='', has_results=False, enrollment=0,
                       partners=[], trials=[], src='Company pipeline page', stage_note=None if stg == 'Platform' else stg, ind_note=ind, **rec)
            assets_out.append(hit); xs.append(hit)
        if stg == 'Platform': hit['platform'] = True
        if pr.get('partner') and stt in ('partnered', 'out-licensed'): hit['partners'] = sorted(set(hit['partners']) | {pr['partner']})
        if stt == 'discontinued': hit['page_discontinued'] = True
    if pg.get('pipeline_url') and pg.get('url_source') != 'not found': BY[t]['_purl'] = pg['pipeline_url']

# 4. comparables for peak sales ---------------------------------------------------------------------------------------------
def words(s): return {w for w in re.findall(r'[a-z][a-z\-]{3,}', (s or '').lower()) if w not in STOP}
COMP = [(words(' '.join([r.get('category') or '', r.get('indication') or '', r.get('indgroup') or '', r.get('ind_short') or ''])), r.get('peak_sales'), ta_class(r.get('indication') or '', r.get('ta')), r['ticker'])
        for r in D if isinstance(r.get('peak_sales'), (int, float)) and r['peak_sales'] > 0]
TA_MED = {c: st.median([p for _, p, cc, _ in COMP if cc == c]) for c in {cc for _, _, cc, _ in COMP}}

def peak_for(conds, cls, own):
    w = words(' '.join(conds))
    if not w: return TA_MED.get(cls, 6e8), [], 'therapy-area median'
    sc = sorted(((len(w & cw) / len(w | cw), p, tk) for cw, p, _, tk in COMP if tk != own and w & cw), reverse=True)
    top = [x for x in sc if x[0] >= 0.15][:5]
    if len(top) >= 2: return st.median(p for _, p, _ in top), [tk for _, _, tk in top], 'comparables'
    return TA_MED.get(cls, 6e8), [], 'therapy-area median'

def dev_cost(y):
    ks = sorted(DEV_COST); lo = max([k for k in ks if k <= y], default=0); hi = min([k for k in ks if k >= y], default=10)
    return DEV_COST[lo] if lo == hi else DEV_COST[lo] + (DEV_COST[hi] - DEV_COST[lo]) * (y - lo) / (hi - lo)

# 5. value and score --------------------------------------------------------------------------------------------------------
for a in assets_out:
    r = BY[a['ticker']]
    stage = a['page_stage'] if a.get('page_stage') and a['page_stage'] != 'Platform' else STG(a.get('stage_note')) if a.get('stage_note') else STAGE_OF.get(min(a['max_ph'] or 0, 3) if (a['max_ph'] or 0) < 4 else 4, 'Preclinical')
    if (a['max_ph'] or 0) >= 4: stage = 'Approved'
    if a.get('platform'): stage = 'Platform'
    a['stage'] = stage
    text = ' '.join(a['conds'] + [a.get('ind_note') or ''])
    cls = ta_class(text); a['ta'] = cls
    pos = min(0.95, LOA.get(stage, 0.03) * TA_ADJ[cls]) if stage != 'Approved' else 1.0
    peak, comps, basis = peak_for(a['conds'] + [a.get('ind_note') or ''], cls, a['ticker'])
    y = YRS.get(stage, 10); df = 1 / (1 + DISC) ** y
    val = PS_MULT * peak * pos * df - 0.6 * dev_cost(y)
    mc = r.get('mc') or 0; cash = r.get('cash') or 0; debt = r.get('debt') or 0
    ev = mc - cash + debt
    a.update(pos=round(pos, 3), peak=peak, peak_basis=basis, comps=comps, yrs=y, value=val, ev=ev, mc=mc, cash=cash,
             runway_q=r.get('runway_q'), company=r.get('name'), call=r.get('call'), lead_ta=ta_class(r.get('indication') or '', r.get('ta')),
             lead_drug=(r.get('drug') or '').split(' — ')[0])
    age = (TODAY - datetime.date.fromisoformat(a['last_update'])).days if a['last_update'] else None
    a['shelved'] = (a['n_active'] == 0 and a['n_trials'] > 0 and age is not None and 540 < age <= 1460)
    ls = a.get('last_start') or ''
    a['dormant'] = a['src'] == 'ClinicalTrials.gov' and a['n_active'] == 0 and a['n_trials'] > 0 and ((age is not None and age > 1460) or (ls and ls < '2022-12'))
    if a['dormant']: a['shelved'] = False
    preclin = stage == 'Preclinical'
    human = (a['max_ph'] or 0) >= 1 or stage in ('Phase 1', 'Phase 1/2', 'Phase 2', 'Phase 2/3', 'Phase 3', 'Filed', 'Approved')
    partnered = bool(a['partners'])
    misfit = cls != a['lead_ta'] and cls != 'other'
    rw = r.get('runway_q'); short = isinstance(rw, (int, float)) and rw < 6
    rel = (val / ev) if ev > 5e7 else (val / max(mc, 5e7) * 2 if val > 0 else 0)
    crowd = sum(1 for cw, _, cc, tk in COMP if cc == cls and words(text) & cw and tk != a['ticker'])
    why_c, why_s = [], []
    c = s = 0.0
    if a.get('page_discontinued'): a['dormant'] = True
    if not a['lead'] and not partnered and (human or preclin) and stage not in ('Approved', 'Platform') and not a['dormant']:
        # carve-out
        if a['shelved']: c += 30; why_c.append('no active trial in the registry for 18+ months: may be deprioritized, so the owner may sell on good terms')
        if misfit: c += 18; why_c.append(f"outside the company's core area ({a['lead_ta']} vs {cls}): non-strategic to the owner")
        if short: c += 15; why_c.append(f"owner has about {rw:.0f} quarters of cash")
        if a['has_results']: c += 8; why_c.append('trial results posted: data to diligence')
        if stage in ('Phase 2', 'Phase 1/2', 'Phase 2/3'): c += 12; why_c.append(f'{stage}: a NewCo can run the next proof-of-concept')
        if stage == 'Phase 1': c += 4
        if preclin: c += 2; why_c.append('preclinical: a NewCo spin-out could fund IND-enabling work'); c -= 6
        c += min(20, max(0, rel) * 20); c -= min(12, crowd * 1.5)
        if rel > 0.3: why_c.append(f'risk-adjusted value is {rel:.0%} of the company\'s enterprise value')
        # structured financing (needs a clinical program)
        if preclin: s -= 100
        if stage in ('Phase 3', 'Phase 2/3'): s += 25; why_s.append(f'{stage}: late-stage spend suits milestone-based funding')
        elif stage == 'Phase 2': s += 14; why_s.append('Phase 2: fund the trial against milestones and a royalty')
        if short: s += 20; why_s.append(f'owner has about {rw:.0f} quarters of cash and a trial to pay for')
        elif isinstance(rw, (int, float)) and rw < 10: s += 8
        if a['has_results']: s += 6
        s += min(20, max(0, rel) * 20)
        if rel > 0.3: why_s.append(f'risk-adjusted value is {rel:.0%} of the owner\'s enterprise value: the market gives it little credit')
        if a['n_active'] > 0: s += 15; why_s.append(f"{a['n_active']} active trial{'s' if a['n_active'] > 1 else ''}: a live program that needs funding"); s -= min(10, crowd * 1.2)
        if a['shelved']: s -= 20
    if val <= 0: c -= 15; s -= 15
    o = next((v for k, v in (OVR.get(a['ticker']) or {}).items() if k.startswith('_') is False and (k in norm(a['asset']) or any(k in norm(x) for x in a['aliases']))), None)
    if o:
        a['override'] = o
        if o['status'] != 'keep': c = s = 0
        if o['status'] == 'lead': a['lead'] = True
    a['score_carve'] = round(max(0, min(100, c)), 1); a['score_struct'] = round(max(0, min(100, s)), 1)
    a['score'] = max(a['score_carve'], a['score_struct'])
    a['deal'] = ('Carve-out' if a['score_carve'] >= a['score_struct'] else 'Structured financing') if a['score'] > 0 else ''
    a['why'] = why_c if a['deal'] == 'Carve-out' else why_s
    if stage == 'Platform' and not a.get('override'): a['override'] = {'status': 'platform', 'note': 'technology platform: valued through its programs, not on its own'}
    a['excluded'] = (a['override']['status'] + ': ' + a['override']['note'] if a.get('override') and a['override']['status'] not in ('lead', 'keep') else 'lead program' if a['lead'] else f"no new trial since {(a.get('last_start') or a['last_update'])[:4]}: likely divested or discontinued" if a['dormant'] else 'licensed to ' + ', '.join(a['partners'][:2]) if partnered else 'no human data' if not human else 'already approved' if stage == 'Approved' else '')
    a['crowd'] = crowd; a['value_rel'] = round(rel, 3)
    for k in ('keys',): a.pop(k, None)

assets_out.sort(key=lambda a: (-a['score'], a['ticker']))
json.dump({'built': TODAY.isoformat(), 'assets': assets_out}, open(os.path.join(ROOT, 'data', 'pipeline_assets.json'), 'w'))
cnt = collections.Counter(a['ticker'] for a in assets_out)
print(len(assets_out), 'assets across', len(cnt), 'companies;', sum(1 for a in assets_out if a['score'] > 0), 'buyable;', sum(1 for a in assets_out if a['lead']), 'leads')

# 6. compact copy for the dashboard view (data/pipeline_assets_view.json) ------------------------------------------------
STEMS = [(r'mab$', 'antibody'), (r'(tinib|rafenib|anib|lisib|ciclib)$', 'kinase inhibitor'), (r'nib$', 'small-molecule inhibitor'), (r'(cel|leucel|autoleucel)$', 'cell therapy'),
         (r'(gene|vec|parvovec|deparvovec)\b', 'gene therapy'), (r'siran$', 'siRNA'), (r'rsen$|sen$', 'antisense oligonucleotide'), (r'tide$', 'peptide'),
         (r'cept$', 'fusion protein'), (r'ase( alfa)?$', 'enzyme'), (r'vimab|ximab|zumab|umab', 'antibody'), (r'degrad', 'protein degrader')]
def best_moa(a):
    r = BY[a['ticker']]
    if a.get('moa'): return a['moa'], 'notes'
    if a['lead'] and r.get('moa_short'): return r['moa_short'], 'notes'
    if a.get('moa_reg'): return a['moa_reg'][:150], 'registry'
    nm = (a['asset'] + ' ' + ' '.join(a['aliases'])).lower()
    for pat, lab in STEMS:
        if any(re.search(pat, w) for w in nm.split()): return lab + ' (from the drug name)', 'stem'
    return '', ''
PURL = {t: r['website'] for t, r in BY.items() if 'pipeline' in (r.get('website') or '').lower()}
PURL.update({t: r['_purl'] for t, r in BY.items() if r.get('_purl')})
PURL.update(json.load(open(os.path.join(ROOT, 'data', 'notes', 'pipeline_urls.json'))) if os.path.exists(os.path.join(ROOT, 'data', 'notes', 'pipeline_urls.json')) else {})
SITE = {t: re.match(r'https?://[^/]+', r.get('website') or '').group(0) for t, r in BY.items() if re.match(r'https?://[^/]+', r.get('website') or '')}
V = []
for a in assets_out:
    full = a['score'] > 0
    V.append({'t': a['ticker'], 'a': a['asset'], 'al': a['aliases'][:3] if full else [], 'ld': int(a['lead']), 'st': a['stage'], 'ta': a['ta'],
              'c': a['conds'][:3 if full else 2], 'nt': a['n_trials'], 'na': a['n_active'], 'lu': a['last_update'][:7], 'res': int(a['has_results']),
              'pr': a['partners'][:2], 'pos': a['pos'], 'pk': round(a['peak'] / 1e6), 'pb': a['peak_basis'], 'cp': a['comps'][:4] if full else [],
              'y': a['yrs'], 'v': round(a['value'] / 1e6), 'vr': a['value_rel'], 'sc': a['score'], 'scc': a['score_carve'], 'scs': a['score_struct'],
              'd': a['deal'], 'w': a['why'], 'x': a['excluded'], 'moa': best_moa(a)[0], 'ms': best_moa(a)[1], 'src': a['src'], 'dm': int(bool(a.get('dormant'))),
              'tr': [[x['nct'], x['ph'], x['st'], x['start'][:7], x['t'][:90], int(x['res'])] for x in a['trials'][:5]] if full else []})
nq = TODAY.replace(day=1); nq = datetime.date(nq.year + (nq.month + 2) // 12, (nq.month + 2) % 12 + 1, 1)
json.dump({'built': TODAY.isoformat(), 'next': nq.isoformat(), 'n_co': len({a['ticker'] for a in assets_out}), 'purl': PURL, 'site': SITE, 'pp': {t: (PP[t].get('checked') or '') for t in PP}, 'assets': V}, open(os.path.join(ROOT, 'data', 'pipeline_assets_view.json'), 'w'), separators=(',', ':'))
print('view', os.path.getsize(os.path.join(ROOT, 'data', 'pipeline_assets_view.json')) // 1024, 'KB')
