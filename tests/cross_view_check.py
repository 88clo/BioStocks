"""Cross-view consistency check (Dec 17 2026). Run from the repo root after a build:  python3 tests/cross_view_check.py [TICKERS...]
For ~40 names (the book, the top longs/shorts, and a fixed set) it reads the same metrics from every view that shows them and
reports any disagreement: expected return, works / fails, our odds, the price's odds, next event date, size, call.
Views: desktop card strip, key insights and Pitch Q&A; management one-pager; Today (next four weeks); Ideas table; Book;
phone card (tiles, trade, at a glance). Desktop at 1440 wide, phone in iPhone 15 emulation. Exit code 1 on any mismatch."""
import asyncio, os, re, sys, json
from playwright.async_api import async_playwright
CHROME = '/usr/bin/google-chrome'
FIXED = ['MLYS', 'XENE', 'ABSI', 'IMUX', 'REPL', 'NTLA', 'RZLT']
def num(s):
    return None if s is None else int(str(s).replace('−', '-').replace('+', ''))
def pcts(t):
    return [num(x) for x in re.findall(r'([+−-]?\d+)%', t)]
def P(rx, t, g=1):
    m = re.search(rx, t or '')
    return m.group(g) if m else None
def parse_strip(t):
    d = {}
    m = re.search(r'([+−-]\d+)%\s*(?:stock )?expected', t); d['er'] = num(m.group(1)) if m else None
    m = re.search(r'works ([+−-]\d+)% / fails ([+−-]\d+)%', t)
    if m: d['works'], d['fails'] = num(m.group(1)), num(m.group(2))
    m = re.search(r'launch odds (\d+)%', t)
    if m: d['ours'] = num(m.group(1)); d['launch'] = 1
    else:
        m = re.search(r'odds (\d+)% ours\s*(\d+)% price', t)
        if m: d['ours'], d['price'] = num(m.group(1)), num(m.group(2))
        else:
            m = re.search(r'odds (\d+)% ours', t)
            if m: d['ours'] = num(m.group(1))
    m = re.search(r'([\d.]+)%\s*(held|size)', t)
    if m: d['size'] = float(m.group(1))
    return d
async def main():
    names = sys.argv[1:]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 1000}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.goto('file://' + os.getcwd() + '/index.html'); await pg.wait_for_timeout(6000)
        if not names:
            names = await pg.evaluate("""(()=>{const BK=JSON.parse(document.getElementById('book-data').textContent||'{}');const held=(BK.positions||[]).map(x=>x.t);
              const R=BRF.DA.filter(r=>r&&r.ticker&&r.mc&&/LONG|BUY|SHORT/.test(r.call||''));const er=r=>{try{r._sc=undefined;const s=scen(r);return s&&s.ER!=null?s.ER:0;}catch(e){return 0;}};
              const L=R.filter(r=>/LONG|BUY/.test(r.call)).sort((a,b)=>er(b)-er(a)).slice(0,10).map(r=>r.ticker),S=R.filter(r=>/SHORT/.test(r.call)).sort((a,b)=>er(a)-er(b)).slice(0,10).map(r=>r.ticker);
              return [...new Set(held.concat(L,S))];})()""")
            names = list(dict.fromkeys(names + FIXED))
        V = {t: {} for t in names}
        # ---- desktop card, insights, Q&A, one-pager
        for t in names:
            ok = await pg.evaluate(f"(()=>{{const i=DATA.findIndex(r=>r.ticker==='{t}');if(i<0)return false;openDrawer(i);return true;}})()")
            if not ok: continue
            await pg.wait_for_timeout(350)
            strip = await pg.evaluate("(document.querySelector('#drawer .c3-head')||{}).innerText||''")
            ins = await pg.evaluate("(document.querySelector('#drawer .c3-ins')||{}).innerText||''")
            qa = await pg.evaluate("(document.querySelector('#drawer [data-cp=qa]')||{}).innerText||''")
            d = parse_strip(strip.replace('\n', ' '))
            d['call'] = P(r'^(S\.BUY|LONG|SHORT|S\.SHORT|WATCH|AVOID|HOLD|STRONG BUY|STRONG SHORT)', strip.strip())
            ev = await pg.evaluate("(document.querySelector('#drawer .c3-head .c3-ev')||{}).innerText||''")
            d['date'] = P(r'([A-Z][a-z]{2} \d{1,2})(?!\d)', ev)
            d['event'] = (ev.split('\n')[0].strip() or None) if ev else None
            V[t]['desk_strip'] = d
            i = {}
            m = re.search(r'(\d+)% ours vs (\d+)% price', ins)
            if m: i['ours'], i['price'] = num(m.group(1)), num(m.group(2))
            m = re.search(r'Launch odds (\d+)%', ins)
            if m: i['ours'] = num(m.group(1)); i['launch'] = 1
            V[t]['desk_insights'] = i
            q = {}
            m = re.search(r'We see\s*(\d+)% (launch odds|odds)', qa)
            if m: q['ours'] = num(m.group(1)); q['launch'] = 1 if 'launch' in m.group(2) else 0
            m = re.search(r'→ ([+−-]\d+)% expected', qa); q['er'] = num(m.group(1)) if m else None
            m = re.search(r'Price says\s*(\d+)% odds', qa)
            if m: q['price'] = num(m.group(1))
            m = re.search(r'size ([\d.]+)%', qa)
            if m: q['size'] = float(m.group(1))
            V[t]['desk_qa'] = q
            # one-pager
            has = await pg.evaluate("!!document.querySelector('#drawer .c3-op')")
            if has:
                await pg.evaluate("document.querySelector('#drawer .c3-op').click()"); await pg.wait_for_timeout(300)
                op = await pg.evaluate("(document.querySelector('.op-doc')||{}).innerText||''")
                o = {}
                row = P(r'Peak / odds\n(.*)', op)
                cells = (row or '').split('\t')
                if len(cells) >= 6:
                    o['er'] = num(P(r'\(([+−-]\d+)%\)', cells[2])); o['works'] = num(P(r'\(([+−-]\d+)%\)', cells[1]))
                    o['ours'] = num(P(r'/ (\d+)%', cells[5])); o['launch'] = 1 if 'launch' in cells[5] else 0
                V[t]['one_pager'] = o
                await pg.evaluate("(document.getElementById('opClose')||{click(){}}).click()")
            await pg.evaluate("(document.querySelector('#drawer .dclose,#drawer .close,#drawer [aria-label=Close]')||{click(){}}).click()")
        # ---- Today, Ideas, Book
        async def rows(tab, lens):
            await pg.evaluate(f"navGo('{tab}','{lens}')"); await pg.wait_for_timeout(2500)
            return await pg.evaluate("""(()=>[...document.querySelectorAll('#brf tr')].map(tr=>[...tr.cells].map(c=>c.innerText.replace(/\\s+/g,' ').trim())))()""")
        today = await rows('today', 'today')
        for r in today:
            if len(r) < 7: continue
            for t in names:
                if r[1].startswith(t) and re.match(r'^[A-Z][a-z]{2} \d|^\d', r[0] or ''):
                    o = {}
                    if 'launch odds' in ' '.join(r): o['ours'] = num(P(r'launch odds (\d+)%', ' '.join(r))); o['launch'] = 1
                    else:
                        m = re.search(r'(\d+)% vs (\d+)%', ' '.join(r))
                        if m: o['ours'], o['price'] = num(m.group(1)), num(m.group(2))
                    m = re.search(r'([+−-]\d+)% \( ?([+−-]\d+)% / ([+−-]\d+)% ?\)', ' '.join(r))
                    if m: o['er'], o['works'], o['fails'] = num(m.group(1)), num(m.group(2)), num(m.group(3))
                    if t not in V or 'today' in V[t] or not o: continue
                    V[t]['today'] = o
        ideas = await rows('invest', 'ideas')
        for r in ideas:
            if len(r) < 7: continue
            for t in names:
                if re.match(re.escape(t) + r'[A-Z][a-z]', r[1] if len(r) > 1 else '') or (len(r) > 1 and r[1].split(' ')[0] == t):
                    j = ' | '.join(r); o = {}
                    m = re.search(r'launch odds (\d+)%', j)
                    if m: o['ours'] = num(m.group(1)); o['launch'] = 1
                    else:
                        m = re.search(r'(\d+)% vs (\d+)%', j)
                        if m: o['ours'], o['price'] = num(m.group(1)), num(m.group(2))
                    m = re.search(r'\| ([+−-]\d+)% \| ([\d.]+)%', j)
                    if m: o['er'] = num(m.group(1)); o['model_size'] = float(m.group(2))
                    V[t].setdefault('ideas', o)
        book = await rows('invest', 'book')
        BK = await pg.evaluate("JSON.parse(document.getElementById('book-data').textContent||'{}').positions||[]")
        for x in BK:
            if x['t'] in V: V[x['t']]['book'] = {'size': round(abs(x['w']) * 100, 1)}
        for t in V:  # Ideas shows the model's size; for a name we do not hold that is also what the card shows
            if 'ideas' in V[t] and 'book' not in V[t] and V[t]['ideas'].get('model_size') is not None: V[t]['ideas']['size'] = V[t]['ideas']['model_size']
        # ---- phone
        ctx = await b.new_context(**p.devices['iPhone 15']); ph = await ctx.new_page()
        ph.on('pageerror', lambda e: errs.append('phone ' + str(e)[:200]))
        await ph.goto('file://' + os.getcwd() + '/index.html'); await ph.wait_for_timeout(6000)
        for t in names:
            O = await ph.evaluate(f"""(()=>{{const i=BRF.IDX['{t}'];if(i==null)return null;const r=BRF.DA[i];const O=c3one(r);const tx=h=>String(h||'').replace(/<[^>]+>/g,'');
              return {{er:O.er,tiles:O.tiles.map(x=>x.map(tx).join(' | ')),trade:tx(O.trade),glance:(O.glance||[]).map(x=>x[0]+': '+tx(x[1])),call:tx(O.call)}};}})()""")
            if not O: continue
            o = {'er': round(O['er'] * 100) if O['er'] is not None else None}
            for tl in O['tiles']:
                if tl.startswith('Launch odds'): o['ours'] = num(P(r'\| (\d+)%', tl)); o['launch'] = 1
                elif tl.startswith('Odds'):
                    m = re.search(r'\| (\d+) / (\d+)%', tl)
                    if m: o['ours'], o['price'] = num(m.group(1)), num(m.group(2))
                    else:
                        m = re.search(r'\| (\d+)%', tl)
                        if m: o['ours'] = num(m.group(1))
                elif tl.startswith('Works'):
                    m = re.search(r'([+−-]\d+) / ([+−-]\d+)%', tl)
                    if m: o['works'], o['fails'] = num(m.group(1)), num(m.group(2))
                elif tl.startswith('Next'):
                    o['date'] = P(r'([A-Z][a-z]{2} \d{1,2})', tl); o['event'] = tl.split(' | ')[1].strip() if ' | ' in tl else None
            m = re.search(r'([\d.]+)% of NAV', O['trade'])
            if m: o['size'] = float(m.group(1))
            o['call'] = O['call'].strip()
            V[t]['phone'] = o
        await b.close()
    # ---- compare
    MET = ['er', 'works', 'fails', 'ours', 'price', 'launch', 'date', 'event', 'size', 'call']
    mism = []
    for t, views in V.items():
        for k in MET:
            vals = {v: d[k] for v, d in views.items() if isinstance(d, dict) and d.get(k) is not None}
            if k == 'size' and 'book' in views:  # a held name shows the book's weight
                pass
            if len(set(map(str, vals.values()))) > 1:
                mism.append((t, k, vals))
    for m in mism: print('MISMATCH', m[0], m[1], json.dumps(m[2], ensure_ascii=False))
    print('names', len(V), 'mismatches', len(mism), 'page errors', len(errs))
    for e in errs[:5]: print('ERR', e)
    if '--dump' in os.environ.get('CVC', ''): print(json.dumps(V, ensure_ascii=False, indent=0))
    sys.exit(1 if mism or errs else 0)
asyncio.run(main())
