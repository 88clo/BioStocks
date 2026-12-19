"""Freeze what we expect from every name's next lead-program event -> data/expect/<date>.json (Nov 27 2026).
One row per covered name: call, price, conviction, Top-20 rank, our one-line view (why: Dec 15 2026, so a graded event can
show why our odds differed from the price's), and the next event with our probability of a good outcome
(pe), the move we expect if it goes well (up) or badly (dn), the expected return (ev), its date window and type.
These frozen expectations are what scripts/postmortem.py later grades against what happened. Run weekly (scripts/weekly.py).

Pre-catalyst odds (Dec 18 2026, so EVERY resolved binary event can be graded, not only each name's next event in a weekly
snapshot): every run also freezes, once (the first time it is seen), each dated binary catalyst whose window ends within the
next 45 days (or starts within them and spans at most a quarter) - a readout / topline / data, a PDUFA or approval decision, an AdCom, a CHMP opinion -
into data/expect/precat.json, keyed "TICKER|event text". Stored: our odds for the lead (pos), the odds the model used
(blended, sc.p), the framework odds (r.pos_fw, when the odds framework has set it), the price-implied odds (sc.pImp), and,
when the event is the name's next event in the setups, the event-level probabilities (pe ours, pm the price's).
lead = the event is about the lead program (it is the next setup event, or names no drug other than the lead), so the lead's odds apply;
only lead events are graded against pos / framework / price-implied odds.
Run: python3 scripts/snapshot_expect.py            (weekly snapshot + pre-catalyst freeze)
     python3 scripts/snapshot_expect.py --precat   (pre-catalyst freeze only; daily.py runs this after the build)"""
import json, pathlib, datetime as dt, sys
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parents[1]
JS = r"""(()=>{const T=TOP20(),rk={};T.allL.forEach((p,i)=>rk[p.x.t]='L'+(i+1));T.allS.forEach((p,i)=>rk[p.x.t]='S'+(i+1));const C=CONVICTION().m;
 return DATA.filter(r=>r.ta!=='Acquired / Inactive').map(r=>{const o=tocOf(r.ticker),c=C[r.ticker];return {t:r.ticker,call:r.call,price:r.price,mc:r.mc,rank:rk[r.ticker]||null,why:String(r.ol_sum||r.val_note||'').replace(/<[^>]+>/g,'').slice(0,240),
  conv:c?{l:c.l,s:c.s}:null,sc:(function(){r._sc=undefined;const q=scen(r);return q?{p:q.p??null,pImp:q.pImp??null,pu:q.pu??null,Vs:q.Vs??null,Vf:q.Vf??null,ER:q.ER,ERo:q.ERo??null,W:q.W,bin:q.binary,stage:r.stage}:null;})(),ev:o?{pe:o.pe,pm:(o.up>0&&o.dn<0)?-o.dn/(o.up-o.dn):null,up:o.up,dn:o.dn,ev:o.ev,d:o.d,lab:o.lab,e:o.e,ty:o.ty,view:o.view}:null};});})()"""
# binary catalysts: a result or a regulatory decision, not a trial start, an enrolment, a launch or sales update
BIN = r"/topline|top-line|readout|read-out|\bdata\b|results?\b|PDUFA|approval decision|FDA decision|FDA action|\bAdCom\b|advisory committee|CHMP|EC decision|approval\b/i"
NOT = r"/initiat|first (patient|participant)|dosed|dosing|enrol|enroll|launch|sales|revenue|earnings|quarter|IND\b|filing\b|submission|submit|start\b|begin/i"
JS_PRE = r"""((arg)=>{const today=arg.today,lim=arg.lim,BIN=%s,NOT=%s,out=[];
 DATA.filter(r=>r.ta!=='Acquired / Inactive').forEach(r=>{let q=null;try{r._sc=undefined;q=scen(r);}catch(e){}const o=(typeof tocOf==='function')?tocOf(r.ticker):null;
  (r.cat_sched||[]).forEach(e=>{if(/done/i.test(e.st||''))return;const s=String(e.s||''),d=String(e.d||'');if(!s||!d||d<today||s>lim)return;if(d>lim&&(new Date(d)-new Date(s))/864e5>92)return;
   const x=String(e.e||'');if(!BIN.test(x)||NOT.test(x)&&!/PDUFA|CHMP|AdCom|advisory|decision|topline|top-line|readout/i.test(x))return;
   const same=o&&o.e&&String(o.e).slice(0,40)===x.slice(0,40);const tk=String(r.drug||'').split(/\s[—–-]\s|\(|;|,/)[0].match(/[A-Za-z]*\d[A-Za-z0-9-]*|[A-Za-z]{5,}/g)||[];const tl=tk.filter(w=>w.length>=4&&!/^(with|plus|and|oral|dose|weekly|therapy|vaccine)$/i.test(w)).map(w=>w.toLowerCase());const other=(x.match(/\b(?:[A-Z]{2,5}-?\d{2,5}[A-Za-z]?|[a-z]{3,}(?:mab|nib|cel|gene|tide|stat|sen|cept|tug|ast|lisib|sertib|mig|tamig|vec)(?:-[a-z]+)?)\b/gi)||[]).some(m=>!tl.includes(m.toLowerCase()));const lead=same||!other;
   out.push({t:r.ticker,e:x.slice(0,200),s:s,d:d,lab:e.lab||null,stage:r.stage||null,call:r.call||null,price:r.price||null,mc:r.mc||null,
    pos:typeof r.pos==='number'?r.pos:null,fw:typeof r.pos_fw==='number'?r.pos_fw:null,used:q&&q.p!=null?q.p:null,mkt:q&&q.pImp!=null?q.pImp:null,
    lead:!!lead,pe:same?o.pe:null,pm:same&&o.up>0&&o.dn<0?-o.dn/(o.up-o.dn):null,ty:same?o.ty:null});});});return out;})""" % (BIN, NOT)
def page(fn):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); pg = b.new_page()
        pg.goto((root / "index.html").resolve().as_uri(), wait_until="load", timeout=120000); pg.wait_for_timeout(3000)
        r = fn(pg); b.close(); return r
def freeze_precat(pg):
    today = dt.date.today(); arg = {"today": today.isoformat(), "lim": (today + dt.timedelta(days=45)).isoformat()}
    rows = pg.evaluate(JS_PRE, arg)
    f = root / "data/expect/precat.json"; P = json.load(open(f)) if f.exists() else {"about": "Pre-catalyst odds, frozen once per event (scripts/snapshot_expect.py)", "events": {}}
    new = 0
    for r in rows:
        k = r["t"] + "|" + r["e"][:60]
        if k in P["events"]: continue
        r["frozen"] = today.isoformat(); P["events"][k] = r; new += 1
    P["built"] = today.isoformat(); json.dump(P, open(f, "w"), ensure_ascii=False, separators=(",", ":"))
    return new, len(rows), len(P["events"])
if __name__ == "__main__":
    (root / "data/expect").mkdir(exist_ok=True)
    if "--precat" in sys.argv:
        n, seen, tot = page(freeze_precat); print(f"pre-catalyst odds: {n} new events frozen ({seen} in the next 45 days, {tot} stored)"); sys.exit()
    def both(pg): return pg.evaluate(JS), freeze_precat(pg)
    R, (n, seen, tot) = page(both)
    asof = json.load(open(root / "data/asof-baked.json"))["snapshot"]["asof"]
    json.dump({"asof": asof, "taken": dt.date.today().isoformat(), "rows": R}, open(root / "data/expect" / f"{asof}.json", "w"), separators=(",", ":"))
    print("expectations frozen for", len(R), "names as of", asof, "->", f"data/expect/{asof}.json;", f"pre-catalyst: {n} new ({tot} stored)")
