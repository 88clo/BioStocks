"""Universe sweep, Dec 17 2026: 8-K news filed Dec 12-17 (items 7.01/8.01/2.02/1.01/1.02/2.01/3.01/5.02) and one-week
price moves >=15% vs XBI, checked against our inputs. Material items applied below; sources are the SEC filing indexes.

RYTM  Definitive agreement Dec 15: AstraZeneca to acquire for $128.00 cash per share + one CVR of $14.00 on a regulatory
      milestone (~$10.1B equity, 48% premium to the Nov 3 unaffected close); close 1H27, needs shareholder and regulatory
      approval. The page treats r.deal names as WATCH (price tracks the terms). .../1649904/000110465926137100/
HRMY  Dec 16: to acquire Neurelis (VALTOCO diazepam nasal spray; $311M 2025 net sales, $272M through Q3 2026) for $585M
      cash plus milestones. Cash $1,052M -> $467M; VALTOCO added as an acquired program, peak $400M (about today's run-rate,
      limited growth; generic exposure later in the decade), odds 95% (closing pending), 1 year out.
      .../1802665/000110465926137591/
ARWR  Dec 14: sold its rare-pediatric PRV for $210M (HSR pending); plozasiran sHTG review via the STAR pilot (6-month review)
      without the voucher. Cash +$210M (close expected; flagged as pending). .../879407/000087940726000086/
SRRK  Dec 14 (8-K 2.01): PRV sale to BioNTech closed Dec 8 for $205M cash. Cash +$205M (Sep 30 balance sheet predates it).
      .../1727196/000119312526496036/
DNTH  Dec 10 offering: 3,888,889 shares at $90.00 plus the full 583,333 option = 4,472,222 shares, ~$402.5M gross, ~$378M
      net (est. 6% fees). Cash +$378M, diluted shares +4.47M. .../1690585/000119312526495213/
PRAX  Dec 15: FDA complete response for relutrigine (SCN2A/SCN8A DEE): EMBOLD not adequate and well-controlled; EMERALD
      (broad DEE) may support resubmission; no safety or CMC issues; EMERALD unblinding moved to 1Q27. Ulixacaltamide
      (essential tremor) still on track for Jan 29 2027. Relutrigine program odds 55% -> 35% (approval now rides on a
      second, broader study the FDA has not yet seen, plus a resubmission cycle) and 2 -> 3 years out; the Dec 27 PDUFA
      is marked done (CRL). Lead (ulixacaltamide) unchanged. .../1689548/000168954826000099/
ALKS  Dec 16: Vibrance-3 Ph2 in idiopathic hypersomnia positive: alixorexton met primary (ESS) and secondary (IHSS)
      endpoints at week 8, nominally significant vs placebo at all doses, generally well tolerated; supports Ph3 in IH.
      Efficacy and catalyst updated; lead odds unchanged (narcolepsy Ph3 is the lead test). .../1520262/000119312526498464/
ORKA  Dec 14: EVERLAST-A week 52: 89% retained PASI 100 with no active dose since induction; 71% PASI 100 and 90% PASI 90
      across groups at week 52; Ph3 to start Q1 2027 (was 1H27). Efficacy text updated; odds left for PM judgement.
      .../907654/000121390026129117/
FHTX  Dec 14 (8-K 1.02): Lilly terminated the 2021 collaboration without cause, effective Feb 12 2027 (joint programs incl.
      selective SMARCA2 revert or wind down). Text only. .../1822462/000162828026079689/
GYRE  Dec 16: China NMPA approved CONPRAY (hydronidone) for significant liver fibrosis / early cirrhosis in chronic
      hepatitis B, with antivirals. Stage Filed -> Approved (China); approval odds 45% -> 100%; launch odds stay unjudged
      (model default). .../1124105/000114036126048350/
ANAB  Dec 11 (8-K Dec 14): FDA complete response to Vanda's imsidolimab BLA (GPP). ANAB's 10% royalty asset; Jemperli
      royalty is the value. Catalyst marked done. .../1370053/000119312526495615/
KRYS  Dec 16: HALITE-1 (KB111, Hailey-Hailey) positive: improvement in all 5 patients, 90% of treated lesions improved >=2
      points at week 12; registrational study 2H27. Secondary program; catalyst marked done. .../1711279/000171127926000076/

Immaterial (one line each): CHRS Nasdaq $1 bid-price notice (cure by Jun 9 2027); CMPX option repricing; OCGN
special meeting re-called for a smaller share authorisation; CLYM license amendment (GBP100K upfront); VXRT Medigen
license with a $2M equity investment; AURA, TNYA (CMO), AXSM (CCO) and CLDX (CFO) personnel; ZYME charter amendment;
CRVS ALPS Ph2 initial data (secondary indication); RIGL R289 plans; ATYR osteosarcoma IND plan; IPSC IND; SABS and PVLA
enrolment; LTGO inducement plan; PRLD preclinical; IRON presentation; CRMD Medicare Advantage agreement; PDSB $11M PIPE
milestone closing (micro); RGNX board appointment. Price moves >=15% vs XBI with no company filing since Dec 4: NKTX
(-21%), NERV (-18%), KURA (-15%), COGT (-29%), VKTX (+27%), BIOA (+44%), IVVD, VYGR - no news found; left unchanged.
No call_override set."""
import json, sys
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
D = json.load(open(path))
TODAY = '2026-12-17'
def done(r, pat, out, d=None):
    for e in r.get('cat_sched') or []:
        if pat.lower() in str(e.get('e', '')).lower() and e.get('st') != 'done':
            e['st'] = 'done'; e['out'] = out
            if d: e['d'] = d; e['s'] = d
def add(r, ev):
    if not any(ev['e'] == e.get('e') for e in r.get('cat_sched') or []): r.setdefault('cat_sched', []).append(ev)
def nxt(r):
    up = sorted([e for e in r.get('cat_sched') or [] if e.get('st') in ('up', None) and e.get('d') and e['d'] >= TODAY], key=lambda e: e['d'])
    if up:
        e = up[0]; r['next_cat'] = {'lab': e.get('lab'), 'd': e['d'], 's': e.get('s', e['d']), 'e': e['e'], 'k': e.get('k', 0), 'n': len(up)}
        r['cat_lab'] = e.get('lab'); r['nc'] = f"{e.get('lab')} {e['e']}"
MARK = '[sweep 2026-12-17]'
def applied(r): return MARK in str((r.get('inputs') or {}).get('events') or '')
def stamp(r):
    inp = r.setdefault('inputs', {})
    if MARK not in str(inp.get('events') or ''): inp['events'] = (str(inp.get('events') or '') + ' ' + MARK).strip()
def cash(r, add_usd):
    if applied(r): return
    r['cash'] = round((r.get('cash') or 0) + add_usd)
def shares(r, add_m):
    if applied(r): return
    inp = r.setdefault('inputs', {})
    if inp.get('fd_shares_m'):
        inp['fd_shares_m'] = round(inp['fd_shares_m'] + add_m, 4)
        if r.get('price'): r['mc'] = r['price'] * inp['fd_shares_m'] * 1e6
for r in D:
    t = r['ticker']
    if t == 'RYTM':
        r['deal'] = 'AstraZeneca: $128.00 cash + $14.00 CVR per share (definitive, Dec 15 2026; close 1H27)'
        r['call_reason'] = 'Being acquired by AstraZeneca for $128 cash + a $14 CVR (definitive Dec 15); the price tracks the deal terms.'
        r['ol_me'] = 'Deal: AZ $128 + $14 CVR; close 1H27.'
        add(r, {'t': '1H27', 'e': 'AstraZeneca acquisition close (shareholder + regulatory approval)', 's': '2027-01-01', 'd': '2027-06-30', 'lab': '1H27', 'p': 3, 'st': 'up', 'k': 1})
        nxt(r)
    elif t == 'HRMY':
        cash(r, -585e6)
        P = r.get('programs') or []
        if not any('VALTOCO' in p.get('name', '') for p in P):
            P.append({'name': 'VALTOCO (diazepam nasal spray; Neurelis acquisition, closing pending)', 'peak': 4.0e8, 'pos': 0.95, 'y': 1, 'kind': 'contributor'})
        r['programs'] = P
        r['call_reason'] = 'Buying Neurelis (VALTOCO, $311M 2025 sales) for $585M cash: a second commercial product beside WAKIX; cash drops to ~{cash}.'
        r['value_driver'] = 'WAKIX plus VALTOCO (acquired Dec 2026): two CNS products funding the pipeline (EPX-100, pitolisant GR).'
        add(r, {'t': '1Q27', 'e': 'Neurelis acquisition close', 's': '2027-01-01', 'd': '2027-03-31', 'lab': '1Q27', 'p': 2, 'st': 'up'})
        nxt(r)
    elif t == 'ARWR':
        cash(r, 210e6)
        if not applied(r): r['val_note'] = (str(r.get('val_note') or '') + ' PRV sold Dec 14 for $210M (HSR pending; counted in cash).').strip()
    elif t == 'SRRK':
        cash(r, 205e6)
        if not applied(r): r['val_note'] = (str(r.get('val_note') or '') + ' PRV sale to BioNTech closed Dec 8: +$205M cash.').strip()
    elif t == 'DNTH':
        cash(r, 378e6); shares(r, 4.472222)
        if not applied(r): r['val_note'] = (str(r.get('val_note') or '') + ' Dec 10 raise: 4.47M shares at $90 (~$402M gross).').strip()
    elif t == 'PRAX':
        for p in r.get('programs') or []:
            if p.get('name', '').startswith('relutrigine'):
                p['pos'] = 0.35; p['y'] = 3; p['name'] = 'relutrigine (SCN2A/SCN8A DEE; CRL Dec 15, resubmission on EMERALD)'
        done(r, 'Relutrigine NDA PDUFA', 'CRL Dec 15: FDA says EMBOLD is not adequate and well-controlled; EMERALD may support resubmission; no safety/CMC issues', '2026-12-15')
        for e in r.get('cat_sched') or []:
            if 'EMERALD' in e.get('e', '') and e.get('st') != 'done':
                e.update({'e': 'EMERALD broad-DEE topline (unblinding 1Q27; basis for relutrigine resubmission)', 's': '2027-01-01', 'd': '2027-03-31', 'lab': '1Q27'})
        r['call_reason'] = 'Ulixacaltamide PDUFA Jan 29 2027 stays on track; relutrigine got a CRL Dec 15 (EMBOLD not adequate), so it now rides on EMERALD (1Q27).'
        nxt(r)
    elif t == 'ALKS':
        done(r, 'VIBRANCE-3', 'Positive Dec 16: met primary (ESS) and secondary (IHSS) endpoints at week 8 vs placebo, all doses; well tolerated; Ph3 in IH next', '2026-12-16')
        r['eff_short'] = 'Ph2 Vibrance-1 (NT1): MWT/ESS improved (p<0.0001); Vibrance-3 (IH, Dec 2026): ESS and IHSS improved vs placebo at week 8, all doses.'
        if not applied(r): r['efficacy'] = str(r.get('efficacy') or '') + ' Vibrance-3 Ph2 (idiopathic hypersomnia, Dec 16 2026): met primary (ESS) and secondary (IHSS) endpoints at week 8, nominally significant at all doses, generally well tolerated; supports Ph3 in IH.'
        nxt(r)
    elif t == 'ORKA':
        r['eff_short'] = 'EVERLAST-A wk52: 89% kept PASI 100 with no dose since induction; 71% PASI 100, 90% PASI 90 across groups; Ph3 Q1 2027.'
        if not applied(r): r['efficacy'] = str(r.get('efficacy') or '') + ' EVERLAST-A week 52 (Dec 14 2026): 89% of patients retained PASI 100 with no active dose since induction; 71% PASI 100 and 90% PASI 90 at week 52 across dosing groups; safety consistent with IL-23p19; Ph3 start Q1 2027.'
        for e in r.get('cat_sched') or []:
            if 'Ph3 start' in e.get('e', '') and e.get('st') != 'done': e.update({'s': '2027-01-01', 'd': '2027-03-31', 'lab': '1Q27'})
        nxt(r)
    elif t == 'FHTX':
        r['call_reason'] = 'Near cash; Lilly ended the 2021 collaboration (effective Feb 12 2027), so the SMARCA2 programs and funding revert.'
        if not applied(r): r['val_note'] = (str(r.get('val_note') or '') + ' Lilly terminated the collaboration Dec 14 2026 (effective Feb 12 2027).').strip()
    elif t == 'GYRE':
        r['stage'] = 'Approved'; r['pos'] = 1.0
        r['stage_full'] = 'Approved in China (NMPA, Dec 16 2026): CONPRAY (hydronidone) for significant liver fibrosis / early cirrhosis in chronic hepatitis B; MASH expansion'
        done(r, 'Hydronidone China NDA', 'Approved Dec 16 2026 (NMPA) as CONPRAY', '2026-12-16')
        add(r, {'t': '2027', 'e': 'CONPRAY China launch', 's': '2027-01-01', 'd': '2027-06-30', 'lab': '1H27', 'p': 2, 'st': 'up'})
        r['call_reason'] = 'CONPRAY (hydronidone) approved in China Dec 16 for hepatitis-B liver fibrosis with no approved competitor; launch is the test.'
        nxt(r)
    elif t == 'ANAB':
        done(r, 'PDUFA: imsidolimab', 'CRL Dec 11 (Vanda): imsidolimab BLA in GPP not approved; ANAB 10% royalty asset', '2026-12-11')
        done(r, 'Imsidolimab GPP PDUFA', 'CRL Dec 11 (Vanda)', '2026-12-11')
        nxt(r)
    elif t == 'KRYS':
        done(r, 'KB111 HALITE-1', 'Positive Dec 16: improvement in all 5 patients, 90% of lesions >=2 points at week 12; registrational study 2H27', '2026-12-16')
        nxt(r)
    else:
        continue
    r['inputs_reviewed'] = TODAY; stamp(r)
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('sweep patched: RYTM HRMY ARWR SRRK DNTH PRAX ALKS ORKA FHTX GYRE ANAB KRYS')
