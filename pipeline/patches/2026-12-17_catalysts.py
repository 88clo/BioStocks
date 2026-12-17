"""Stale catalyst clean-up (Dec 17 2026).
Scope: active names whose next catalyst window had passed, cat_sched entries marked 'late', and events labelled only by a
quarter / half / year-end (4Q26, 2H26, YE26, Dec '26) ending by Dec 31 2026. Each was checked against the company's 8-K
press releases since the window start (cache/8k, SEC EDGAR) and, for passed windows and the book / long / short names,
a news search. Book, then longs/shorts, then the rest.
Per event: happened -> st 'done' + one-line outcome ('out'), date ('dd') and source ('src'); re-guided -> new window and
label + note; still guided with no update -> kept with note "guided, no update as of Dec 17"; dropped -> st 'done' with
"dropped" outcome. Windows that ended before today with nothing found are kept 'late' with a note.
Then next_cat / cat_lab / nc are recomputed for the touched rows (first upcoming event, same ordering as
scripts/normalize_catalysts.py). Odds (pos) and efficacy are NOT changed here; thesis-impact items are listed in
data/catalyst-review-2026-12-17.json. Idempotent.
Usage: python3 pipeline/patches/2026-12-17_catalysts.py [data/data.json]"""
import json, sys, datetime as dt
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
TODAY = '2026-12-17'
SEC = 'SEC 8-K Ex.99.1'
# ticker -> list of (substring of the event text, action, payload)
# actions: done (outcome, date, src) · reguide (s, d, lab, note, src) · guided (note) · late (note) · drop (note)
#          add (event text, s, d, lab) -> new upcoming event
X = {
 # ---- book
 'GPCR': [('obesityweek', 'done', ('Aleniglipron posters presented at ObesityWeek', '2026-11-15', 'Q3 release Nov 9')),
          ('q4 2026 topline', 'guided', None)],
 'LYCA': [('elevated-ige participants', 'done', ('Initial Ph1: 96% mean max IgE reduction after one 70 mg dose; elevated-IgE / food-allergy data still to come', '2026-12-02', SEC + ' Dec 2'))],
 'XENE': [('nda filing acceptance', 'late', 'NDA submitted Sep 2026; FDA acceptance not announced as of Dec 17'),
          ('x-nova2', 'done', ('X-NOVA2 MDD Ph3 met primary: HAMD-17 −3.94 vs placebo at wk 6 (p=5e-7)', '2026-12-16', SEC + ' Dec 16'))],
 'AGIO': [('ag-236', 'guided', None)], 'ALLO': [('allo-329', 'guided', None)], 'ACHV': [('resubmission', 'guided', None)],
 'RGNX': [('sura-vec', 'guided', None), ('rgx-202', 'guided', None)],
 'ABVX': [('nda filing', 'drop', 'duplicate of the NDA submission entry'), ('nda submission', 'guided', None)],
 'AVTX': [('program initiation', 'reguide', ('2027-01-01', '2027-06-30', '1H27', 'Ph3 start re-guided to 1H 2027', 'Q3 release Nov 5')),
          ('fda feedback', 'guided', None)],
 # ---- longs / shorts
 'COAG': [('sutacimig fviid', 'done', ('Sutacimig FVII-deficiency data presented at ASH (no 8-K with results)', '2026-12-14', 'company ASH announcement (finviz 415513)')),
          ('hmb-003', 'done', ('First participant dosed in HMB-003 Ph1', '2026-11-10', 'Q3 release Nov 10')),
          ('solara', 'guided', None), ('hmb-002', 'guided', None)],
 'NRIX': [('ash poster', 'done', ('Updated Ph1 at ASH: durable responses in R/R CLL, activity in treatment-naive', '2026-12-15', SEC + ' Dec 15')),
          ('pivotal ph2', 'guided', None), ('ph3', 'guided', None)],
 'LYEL': [('80+ pts', 'done', ('ASH: 2L ronde-cel ORR 93%, CR 73% (n=40); 3L PiNACLE update; stock −16% on the day', '2026-12-14', 'RTTNews Dec 14; company release')),
          ('3l+ lbcl data update', 'done', ('PiNACLE 3L update presented at ASH', '2026-12-14', 'company release')),
          ('lyl273', 'guided', None)],
 'SNDX': [('frontline-aml combo', 'done', ('Frontline combo data at ASH; comparison claim vs Komzifti met a negative reaction', '2026-12-13', 'company ASH release (finviz 433009)')),
          ('niktimvo', 'guided', None), ('sndx-62122', 'guided', None)],
 'KURA': [('ash dec 2026 orals', 'done', ('KOMET-007 zifto + quizartinib + 7+3: CR 92% (24/26); ven/aza arm CR 75% (n=40)', '2026-12-14', 'OncoDaily Dec 15; company ASH release')),
          ('1l npm1m aml combos', 'done', ('KOMET-007 frontline combos presented at ASH', '2026-12-14', 'company ASH release'))],
 'ARVN': [('arv-393', 'done', ('ARV-393 Ph1: ORR 53%, CR 33% in nTFHL-AI', '2026-12-12', 'company ASH release (finviz 433191)')),
          ('arv-102', 'guided', None)],
 'PYXS': [('corporate update', 'done', ('1L MICVO + pembrolizumab: cORR 70% (n=10)', '2026-12-15', SEC + ' Dec 15')), ('dose-expansion', 'guided', None)],
 'CRBP': [('crb-913', 'done', ('CANYON-1 Ph1b: 5% mean weight loss at 60 mg, 12 weeks', '2026-11-16', SEC + ' Nov 16')), ('crb-701', 'guided', None)],
 'BBOT': [('monotherapy updates', 'done', ('BBO-11818 ORR 24% in G12D PDAC; BBO-10203 DCR 56% in CRC; stock −30%', '2026-11-30', SEC + ' Nov 30')),
          ('bbo-8520', 'done', ('BBO-8520 + pembrolizumab ORR 75% at 500 mg (2L+ G12Ci-experienced NSCLC)', '2026-11-10', 'Q3 release Nov 10'))],
 'LRMR': [('bla completion', 'done', ('Rolling BLA completed (accelerated approval, Friedreich ataxia)', '2026-11-09', SEC + ' Nov 9'))],
 'SGMT': [('ph3 acne initiation', 'done', ('AURORA Ph3 underway; topline 2H 2027', '2026-11-12', 'Q3 release Nov 12'))],
 'DERM': [('emrosi commercial ramp', 'done', ('Q3 Emrosi revenue $9.0M (+84% y/y)', '2026-11-12', 'Q3 release Nov 12'))],
 'SRZN': [('first patient dosing', 'done', ('First patient dosed in DUET Ph1b (DME)', '2026-11-09', 'Q3 release Nov 9'))],
 'LENZ': [('interim ceo', 'done', ('Interim CEO from Dec 1 (reorganization)', '2026-12-01', 'Q3 release Oct 28')), ('reorganization', 'guided', None)],
 'ZBIO': [('bla review', 'reguide', ('2027-05-27', '2027-05-27', "May 27 '27", 'BLA accepted; PDUFA May 27 2027', 'Q3 release Nov 5'))],
 'VIR': [('eclipse-1', 'done', ('ECLIPSE-1 Ph3 met its primary endpoint; $150M offering followed', '2026-11-12', 'data/lessons-notes.json; offering 8-K Nov 12'))],
 'PCVX': [('opus-1', 'done', ('OPUS-1 adult Ph3 met all primary endpoints vs PCV20', '2026-10-05', SEC + ' Oct 5'))],
 'UNCY': [('re-resubmission', 'done', ('OLC NDA resubmission accepted by FDA', '2026-11-16', 'Q3 release Nov 16'))],
 'VCRE': [('52-week topline', 'reguide', ('2027-04-01', '2027-09-30', 'mid-27', 'ASPIRE 52-week topline guided mid-2027', 'event text'))],
 'MNPR': [('rolling nda', 'late', 'Rolling NDA completion guided within weeks of Nov 12; not confirmed as of Dec 17')],
 'RZLT': [('full topline call', 'done', ('Full primary: 14 of 16 responders (88%)', '2026-12-16', SEC + ' Dec 16')),
          ('ersodetug uplift ph3 topline', 'done', ('Positive (preliminary Nov 13, full Dec 16)', '2026-12-16', SEC + ' Dec 16')),
          ('topline mid-dec', 'done', ('Positive (full analysis Dec 16)', '2026-12-16', SEC + ' Dec 16')),
          ('bla (tumor', 'guided', None)],
 'CADL': [('bla submission', 'reguide', ('2027-04-01', '2027-09-30', 'mid-27', 'FDA minutes: data package insufficient (Nov 30); BLA pushed to mid-2027', 'monthly-notes / Nov 30 8-K'))],
 'OLMA': [('opera-01', 'reguide', ('2027-01-01', '2027-03-31', '1Q27', 'OPERA-01 topline re-guided to 1Q 2027', 'Q3 release Nov 10'))],
 'CPIX': [('type b meeting', 'done', ('Plans NDA for ifetroban in DMD after FDA feedback', '2026-11-10', 'Q3 release Nov 10')),
          ('ph3 plan', 'drop', 'company now plans an NDA instead of a Ph3')],
 'BNTC': [('esgct', 'done', ('Positive interim Ph1b/2a high-dose BB-301 data', '2026-10-28', SEC + ' Oct 28')),
          ('pivotal-study alignment', 'done', ('Type C: pivotal start on track for mid-2027', '2026-10-05', SEC + ' Oct 5'))],
 'RAPP': [('open-label long-term safety', 'done', ('RAP-219 OLE: well tolerated, sustained seizure reductions (>6 months)', '2026-12-01', SEC + ' Dec 1'))],
 'DSGN': [('12-week frataxin', 'reguide', ('2027-01-01', '2027-03-31', '1Q27', '12-week RESTORE-FA data re-guided to 1Q 2027', 'Q3 release Nov 4')),
          ('registrational-path', 'guided', None)],
 'QURE': [('bla acceptance', 'done', ('BLA accepted with priority review; PDUFA May 1 2027', '2026-11-02', SEC + ' Nov 2'))],
 'CING': [('nda resubmission', 'reguide', ('2026-12-01', '2027-01-31', "Dec '26–Jan '27", 'Resubmission guided Dec 2026–Jan 2027', 'Q3 release Nov 13'))],
 'CTY': [('city-fxi ph1 sad', 'done', ('CITY-FXI Ph1: up to 95% FXI knockdown after one dose (ASH)', '2026-12-14', SEC + ' Dec 14')), ('tfr2', 'guided', None)],
 'GLSI': [('flamingo-01', 'guided', None)],
 # ---- rest: events that clearly happened (8-K headline) or passed with an outcome
 'SLS': [('regal', 'done', ('REGAL Ph3 positive (galinpepimut-S, CR2 AML maintenance)', '2026-11-17', SEC + ' Nov 17'))],
 'RIGL': [('r289', 'done', ('Updated R289 Ph1b data in lower-risk MDS at ASH', '2026-12-14', SEC + ' Dec 14'))],
 'CGON': [('pivot-006 ph3 topline', 'done', ('PIVOT-006 Ph3: RFS improvement in intermediate-risk NMIBC', '2026-11-16', SEC + ' Nov 16')),
          ('suo late-breaker', 'done', ('PIVOT-006 presented at SUO', '2026-12-02', 'company release'))],
 'RLAY': [('reinspire data in pik3ca', 'done', ('Zovegalisib vascular anomalies: 75% response (up from 60%)', '2026-12-14', SEC + ' Dec 14; STAT Dec 14')),
          ('reinspire data and regulatory', 'done', ('ReInspire update at ASH; Ph3 triplet design FDA meeting done Dec 7', '2026-12-14', SEC + ' Dec 7 / Dec 14')),
          ('rediscover updated', 'guided', None)],
 'ALXO': [('alx2004', 'done', ('ALX2004 Ph1 dose-escalation: initial safety/activity data', '2026-12-08', SEC + ' Dec 8'))],
 'ACRV': [('arms 3+4', 'done', ('ACR-368 interim without patient selection did not meet the clinical bar', '2026-12-09', SEC + ' Dec 9'))],
 'FTH': [('piktor ph2 topline', 'done', ('PIK-201 Ph2: positive preliminary topline (PIKTOR + paclitaxel)', '2026-11-09', SEC + ' Nov 9'))],
 'BBIO': [('bbp-418 lgmd2i/r9 fda decision', 'done', ('Approved (Welgemda, traditional approval)', '2026-11-23', SEC + ' Nov 23')),
          ('pdufa: bbp-418', 'done', ('Approved (Welgemda)', '2026-11-23', SEC + ' Nov 23'))],
 'DBVT': [('filing acceptance', 'done', ('BLA accepted (Viaskin Peanut, ages 4–7)', '2026-11-30', SEC + ' Nov 30')),
          ('bla acceptance', 'done', ('BLA accepted', '2026-11-30', SEC + ' Nov 30'))],
 'AQST': [('classification', 'done', ('Anaphylm resubmission accepted; PDUFA Mar 16 2027', '2026-11-03', 'Q3 release Nov 3'))],
 'VRDN': [('vrdn-008', 'done', ('Positive VRDN-008 Ph1 (every-8-week dosing profile)', '2026-11-09', SEC + ' Nov 9'))],
 'IPSC': [('cnty-813', 'done', ('IND submitted for CNTY-813', '2026-12-17', SEC + ' Dec 17'))],
 'SABS': [('safeguard full enrollment', 'done', ('SAFEGUARD pivotal enrollment complete', '2026-12-17', SEC + ' Dec 17')),
          ('enrollment complete', 'done', ('SAFEGUARD pivotal enrollment complete', '2026-12-17', SEC + ' Dec 17')),
          ('prise-hatg', 'done', ('First patient dosed in PRISE-hATG', '2026-12-01', SEC + ' Dec 1'))],
 'DNTH': [('momentum', 'done', ('Positive MoMeNtum Ph2 data (claseprubart, MMN)', '2026-12-09', SEC + ' Dec 9'))],
 'IVVD': [('declaration', 'done', ('Positive DECLARATION data (VYD2311)', '2026-11-23', SEC + ' Nov 23'))],
 'GYRE': [('hydronidone', 'done', ('CONPRAY (hydropirfenidone) approved in China for liver fibrosis', '2026-12-16', SEC + ' Dec 16'))],
 'MLTX': [('fda acceptance of sonelokimab', 'done', ('BLA accepted; PDUFA goal date announced', '2026-12-15', SEC + ' Dec 15'))],
 'ZURA': [('tibushield', 'done', ('TibuSHIELD Ph2 in HS missed primary and key secondary endpoints', '2026-11-09', SEC + ' Nov 9'))],
 'ORKA': [('52-wk data', 'done', ('Positive EVERLAST-A week-52 results', '2026-12-14', SEC + ' Dec 14')),
          ('everlast-a wk28', 'done', ('Week-52 durability reported', '2026-12-14', SEC + ' Dec 14'))],
 'ACRS': [('admiration', 'done', ('Bosakitug Ph2 AD topline reported', '2026-11-16', SEC + ' Nov 16'))],
 'ARTV': [('allonk (car-nk) ph3', 'drop', 'AlloNK development discontinued Oct 27 2026'), ('strategic alternatives', 'late', 'Strategic review ongoing; Pinnacle merger announced (see deal drivers)')],
 'ROIV': [('immunovant readouts', 'done', ('Investor Day updates incl. early positive PHactor data and completed Graves’ enrollment', '2026-12-09', SEC + ' Dec 9'))],
 'PBYI': [('alisca-breast1', 'done', ('SABCS: confirmed ORR 25.4% at 50 mg, mPFS 5.7 months (n=174 evaluable)', '2026-12-10', 'company SABCS release (finviz 432211)'))],
 'TLX': [('shareholder vote', 'done', ('General meeting held Dec 1; closing conditional on ITM-11 NDA resubmission', '2026-12-01', 'ASX Dec 1 addresses'))],
 'PRME': [('raise', 'done', ('$143.7M raise closed (funded through 2027)', '2026-11-30', 'event text'))],
 'SMMT': [('ivonescimab bla', 'done', ('FDA rejected ivonescimab BLA (EGFRm post-TKI NSCLC)', '2026-11-14', 'Fierce / BioSpace Nov 16'))],
 'CYTK': [('maple-hcm snda', 'done', ('Label expanded with MAPLE-HCM data', '2026-11-14', 'company release Nov 16'))],
 'COGT': [('pdufa: bezuclastinib gist', 'done', ('Approved (Ekitna + sunitinib, GIST after imatinib)', '2026-11-24', 'Fierce Pharma Nov 24'))],
 'GOSS': [('filing acceptance', 'done', ('NDA accepted; PDUFA Sep 17 2027', '2026-11-22', 'company release (finviz 428061)'))],
 'ANAB': [('imsidolimab gpp pdufa', 'late', 'PDUFA Dec 12 (Vanda now owns imsidolimab); outcome not found as of Dec 17')],
 'SLGL': [('patidegib gel ph3 topline', 'done', ('Gorlin Ph3 met primary: 53% fewer new facial BCCs (p=0.0135); stock +254%', '2026-11-30', 'company release Nov 30'))],
 'ERAS': [('ena nov 20', 'done', ('ERAS-0015 AURORAS-1 oral at ENA', '2026-11-20', 'Q3 release Nov 12')), ('eras-4001', 'guided', None)],
 'CRSP': [('aha nov 9', 'done', ('CTX310 sHTG Ph1b presented at AHA', '2026-11-09', 'Q3 release Nov 2'))],
 'LKFT': [('ash poster dec 13', 'done', ('Gamgertamig Ph1b ITP/AIHA poster at ASH', '2026-12-13', 'event text'))],
 'OCS': [('r&d day', 'done', ('R&D Day held', '2026-12-08', 'event text'))],
 'ENGN': [('legend update delivered', 'done', ('LEGEND update delivered', '2026-11-30', 'event text'))],
 'PYPD': [('pdufa: d-plex100', 'done', ('FDA decision Nov 28; US launch by Azurity planned early 2027', '2026-11-28', 'next event text (BACFENSSI launch)'))],
}


def act(r, e, a, pl):
    e.pop('note', None)
    if a == 'done':
        out, dd, src = pl; e.update(st='done', out=out, dd=dd, src=src)
    elif a == 'reguide':
        s, d, lab, note, src = pl; e.update(s=s, d=d, lab=lab, t=lab, st='up' if d >= TODAY else 'late', note=note, src=src)
    elif a == 'guided':
        if e.get('st') == 'up': e['note'] = 'guided, no update as of Dec 17'
    elif a == 'late':
        e.update(st='late', note=pl)
    elif a == 'drop':
        e.update(st='done', out='dropped: ' + pl, dd=TODAY)


def order(o):
    if o['st'] == 'up':
        s = max(dt.date.fromisoformat(o['s']), dt.date.fromisoformat(TODAY)); d = dt.date.fromisoformat(o['d'])
        return (0, (s + (d - s) / 2).isoformat(), -o.get('p', 0))
    return ({'und': 1, 'late': 2, 'done': 3}.get(o['st'], 3), o.get('d') or '', 0)


D = json.load(open(path))
log = {'date': TODAY, 'rows': {}, 'thesis_impact': [
    'XENE: X-NOVA2 MDD Ph3 positive Dec 16 (long; odds/peak for MDD may be too low)',
    'LYEL: ASH 2L data strong (ORR 93%, CR 73%) but stock −16% (long)',
    'SNDX: ASH frontline data met a negative reaction (long)',
    'CADL: FDA called the BLA package insufficient; BLA pushed to mid-2027 (long)',
    'BBOT: Nov 30 RAS-program data read as mediocre, stock −30% (long)',
    'RZLT: upLIFT Ph3 positive, 88% responders (short)',
    'COAG: sutacimig FVII data presented at ASH, results not in our files (short)',
    'SMMT: ivonescimab BLA rejected Nov 14 (watch)',
    'ACRV: ACR-368 interim missed (hold)', 'ZURA: TibuSHIELD HS failed (watch; lead already re-set to SSc)',
    'SLGL: Gorlin Ph3 positive (watch)', 'PBYI: SABCS alisertib ORR 25% at 50 mg (watch)']}
for r in D:
    t = r['ticker']
    if r.get('ta') == 'Acquired / Inactive': continue
    S = r.get('cat_sched') or []
    rules = X.get(t, [])
    touched = []
    for e in S:
        txt = (e.get('e') or '').lower()
        hit = next(((a, pl) for sub, a, pl in rules if sub in txt), None)
        if hit:
            act(r, e, *hit); touched.append(e.get('e'))
        elif e.get('st') == 'up' and e.get('d') and e['d'] < TODAY:
            e.update(st='late', note='window passed; no update found as of Dec 17'); touched.append(e.get('e'))
        elif e.get('st') == 'late' and not e.get('note'):
            e['note'] = 'no update found as of Dec 17'; touched.append(e.get('e'))
        elif e.get('st') == 'up' and e.get('d') and e['d'] <= '2026-12-31' and e.get('lab') in ('4Q26', '2H26', 'YE26', "Dec '26") and not e.get('note'):
            e['note'] = 'guided, no update as of Dec 17'; touched.append(e.get('e'))
    if t == 'QURE' and not any('pdufa may 1' in (e.get('e') or '').lower() for e in S):
        S.append({'t': "May 1 '27", 'e': 'AMT-130 BLA PDUFA May 1 2027 (priority review)', 's': '2027-05-01', 'd': '2027-05-01', 'lab': "May 1 '27", 'p': 4, 'st': 'up', 'k': 1}); touched.append('added PDUFA')
    if t == 'BNTC' and not any('pivotal start' in (e.get('e') or '').lower() for e in S):
        S.append({'t': 'mid-27', 'e': 'BB-301 pivotal start (OPMD)', 's': '2027-04-01', 'd': '2027-09-30', 'lab': 'mid-27', 'p': 3, 'st': 'up'}); touched.append('added pivotal start')
    if not touched: continue
    S.sort(key=order); r['cat_sched'] = S
    up = [c for c in S if c['st'] == 'up']
    old = (r.get('next_cat') or {}).get('e')
    r['next_cat'] = ({'lab': up[0]['lab'], 'd': up[0]['d'], 's': up[0]['s'], 'e': up[0]['e'], 'k': up[0].get('k', 0), 'n': len(up)} if up else None)
    if r['next_cat'] and r['next_cat']['e'] != old:
        r['cat_lab'] = r['next_cat']['lab']; r['nc'] = r['next_cat']['lab'] + ' ' + r['next_cat']['e']
    log['rows'][t] = [{k: e.get(k) for k in ('e', 'st', 'lab', 'out', 'dd', 'note', 'src') if e.get(k)} for e in S if e.get('e') in touched or e.get('out') or e.get('note')]
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(log, open('data/catalyst-review-2026-12-17.json', 'w'), ensure_ascii=False, indent=1)
st = {'done': 0, 'reguide': 0, 'guided': 0, 'late': 0, 'drop': 0}
for rows in X.values():
    for _, a, _ in rows: st[a] = st.get(a, 0) + 1
print('patched', len(log['rows']), 'rows; explicit decisions', st)
