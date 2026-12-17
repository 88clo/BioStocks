# Run from the repo root after a build: python3 tests/phone_ellipsis_audit.py 0 400  (or list tickers after "0 0")
# Opens the phone sheet and the Full card for every covered name (iPhone 15) and reports any "…"/"..." in visible text or clipped element.
import asyncio,sys,os,json
from playwright.async_api import async_playwright
CHK="""(full)=>{const S=document.querySelector('#phS .sh');const R=S.getBoundingClientRect();const out={ell:[],clip:[]};
 S.querySelectorAll('details').forEach(d=>d.open=true);
 const tw=document.createTreeWalker(S,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){const t=n.nodeValue;if(/…|\\.\\.\\./.test(t)){const el=n.parentElement;if(el&&el.offsetParent!==null&&getComputedStyle(el).visibility!=='hidden'&&!el.closest('.mx'))out.ell.push(t.trim().slice(0,90));}}
 S.querySelectorAll('*').forEach(e=>{const cs=getComputedStyle(e);if(cs.display==='none'||e.closest('.mx'))return;const r=e.getBoundingClientRect();if(!r.width||!r.height)return;
   if(cs.textOverflow==='ellipsis'&&e.scrollWidth>e.clientWidth)out.clip.push('ell-css:'+e.tagName+'.'+e.className);
   if(e.scrollWidth>e.clientWidth+1&&e.clientWidth>0&&!/^(svg|path|line|circle|text|g|rect|polyline)$/i.test(e.tagName)&&cs.overflowX!=='visible')out.clip.push('sw:'+e.tagName+'.'+e.className);
   if(r.right>R.right+1)out.clip.push('out:'+e.tagName+'.'+String(e.className).slice(0,30));});
 out.ell=[...new Set(out.ell)].slice(0,6);out.clip=[...new Set(out.clip)].slice(0,6);return out;}"""
async def main():
    lo,hi=int(sys.argv[1]),int(sys.argv[2]);only=sys.argv[3:] 
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(**p.devices['iPhone 15']);pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
        await pg.goto('file://'+os.getcwd()+'/index.html');await pg.wait_for_timeout(6000)
        T=only or (await pg.evaluate("[...new Set(BRF.DA.filter(r=>r&&r.ticker&&r.ta&&!/Acquired/.test(r.ta)).map(r=>r.ticker))].sort()"))[lo:hi]
        fails=0
        for t in T:
            errs.clear();res={}
            ok=await pg.evaluate(f"(()=>{{const x=document.querySelector('#ph .ph-q');x.value='{t}';x.dispatchEvent(new Event('input'));return 1}})()");await pg.wait_for_timeout(200)
            el=await pg.query_selector(f'#ph .ph-r[data-t="{t}"]')
            if not el: print(t,'NOT IN LIST');continue
            await el.click();await pg.wait_for_timeout(250)
            res['sheet']=await pg.evaluate(CHK,False)
            await pg.evaluate("document.querySelector('#phS .full').click()");await pg.wait_for_timeout(250)
            res['full']=await pg.evaluate(CHK,True)
            await pg.evaluate("document.querySelector('#phS .x').click()");await pg.wait_for_timeout(120)
            bad=any(res[k]['ell'] or res[k]['clip'] for k in res) or errs
            if bad: fails+=1;print(t,json.dumps(res,ensure_ascii=False),errs,flush=True)
        print('RESULT',lo,hi,'names',len(T),'fails',fails,flush=True)
        await b.close()
asyncio.run(main())
