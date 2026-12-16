/* Guest presentation layer (Dec 2 2026). Runs after every render while notes are off (body.v3-clean, the default):
   hides internal notes, how-to hints and caveats (class v3-int, shown again by the Notes toggle), rewords internal labels,
   swaps reviewer notes for the published one-line take, hides tiny-sample rows, de-overlaps chart labels and adds a source
   line. It changes no data, calculation, filter or tooltip. */
(function(){
  var G=function(){return document.body.classList.contains('v3-clean');};
  var OL={};try{(typeof DATA!=='undefined'?DATA:[]).forEach(function(r){if(r.ol_sum)OL[r.ticker]=r.ol_sum;});}catch(e){}
  var ASOF='';try{var P=JSON.parse(document.getElementById('pitch-data').textContent||'{}'),AB={};try{AB=JSON.parse(document.getElementById('asof-baked').textContent||'{}');}catch(_){}var pd=(AB.snapshot&&AB.snapshot.asof)||P.prices_asof;/* Dec 15 2026: the price snapshot, not the pitch's frozen date */if(pd)ASOF=new Date(pd+'T00:00:00').toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'});}catch(e){}
  var SRC='Source: company releases and SEC filings (8-K, 10-Q, prospectuses, 13F, 13D/G), FDA, market data'+(ASOF?' · prices as of '+ASOF:'');
  var ROOTS='#brf,#n5ol,#n5pitch,.drawer,#drawer,.drw,#n5pop';
  // ---- text rewrites (display only) ----
  var RW=[
    [/\blive size (\d+(?:\.\d+)?%)/g,'sized to current conviction'],[/\bnow ranked #(\d+)/g,'fell to #$1 in the ranking'],
    [/\blive rank #(\d+), score [\d.]+/g,'ranked #$1'],[/no longer a Long call/g,'no longer a long'],[/no longer a Short call/g,'no longer a short'],
    [/^\s*Agree[.:]\s*/,''],[/^(\s*·\s*)Agree[.:]\s*/,'$1'],[/Is the current model working\?/g,'Are the current calls working?'],
    [/How would today’s model have done since September\?/g,'How would today’s calls have done since September? (backtest)'],
    [/What am I seeing in the space\?/g,'What are we seeing in the space?'],[/ \(live\)/g,''],[/[,;] live\)/g,')'],[/^([12] names? · \$[\d.]+[MBK]) · median ours [^·]*· 12M [^·]*· /,'$1 · '],[/\(live\)/g,''],
    [/\bModel book\b/g,'Model portfolio'],[/\bmodel book\b/g,'model portfolio'],[/^noise so far$/,'not significant'],[/^suggestive$/,'not yet significant'],
    [/^[−-]0\.00$/,'0.00'],[/\b1 areas\b/g,'1 area'],[/\b1 names\b/g,'1 name'],[/^Our up\.$/,'Our upside'],[/^Street up\.$/,'Street upside'],[/^Sci$/,'Science'],[/^Conv\.$/,'Conviction'],
    [/^Export HTML$/,'Download'],[/^Export Markdown$/,'Download as text'],[/a quarter of full Kelly:\s*/g,'suggested size: '],
    [/quarter-Kelly (\d+%) of the book before caps/g,'suggested size $1 of the book before caps'],[/ ?\(the market sees a much smaller drug, or doubts the odds: which is it\?\)/g,''],
    [/ ?\(the default for the stage; not yet written for this company\)/g,''],[/we bet on (\d+%) \(50% weight on our view, set by our track record\)/g,'blended $1'],
    [/ \(per company press release\)/g,''],[/ \(per portfolio news\)/g,''],[/ \(sole book-running manager, as printed\)/g,' (sole book-runner)'],[/, as printed\b/g,''],
    [/^·\s+/,''],[/^(\d+ mo)\*$/,'$1'],[/^mo\*$/,'mo'],[/\/DE\b/g,''],[/ · colours are keyed in the rows below/g,''],
    [/^Each month · hover a theme for examples$/,'Each month'],[/;?\s*click to collapse$/,''],[/^quality of the bet \(any fund size\)$/,'risk/reward (any fund size)'],
    [/^How they differ from other specialists.*$/,'How they differ from other specialists'],
    [/^Default sort: copy-the-book return over 4 quarters/,'Sorted by the 4-quarter return of each fund’s biotech holdings'],
    [/^Other filings(\d+) \(.*\)$/,'Other filings ($1)'],[/^\s*(\d+) \((management changes|[^)]*not yet summarized)[^)]*\)\s*$/,'($1)'],[/^The answer, as of (\S+) \(the last full quarter\)$/,'As of $1, the last full quarter'],
    [/ Our way = .*$/,''],[/^\d+ events · with odds, moves, skew and financing; the timeline on Today covers the next three weeks$/,'with odds, expected moves, skew and financing'],[/we bet on (\d+%) \(our view weighted 50% against the market[’']s, from our track record\)/g,'blended odds $1'],[/Grouped like the dashboard: area, then sub-area, both by market cap/,'Grouped by area and sub-area, largest first'],[/ Call and upside are live from the model\./,''],[/ Click a company for its card\./,''],[/ Shortcut: O\./,''],
    [/The top of the one ranking \(Kelly growth of each company[’']s scenarios\), with what you need to pitch each in 90 seconds\. Click a name for its full card\./,'The top of the ranking.'],[/^Our way \/ mo$/,'Call return / mo'],[/^Our way$/,'Call return'],[/^\s*·?\s*hover a theme for examples\s*$/,''],[/\s*Units: share of NAV.*$/,''],[/^[−-]0%$/,'0%'],[/^\+0%$/,'0%'],[/^[−-]0\.0%$/,'0.0%'],
    [/^annual totals ÷ 4 \(\* = partly estimated\)$/,'Annual average per quarter (* partly estimated)'],
    [/^, from every 13F filed for 30-JUN-2026 .*$/,', by share of shares outstanding: 13F filings as of June 30, 2026, plus 5%+ holders from 13D/G filings.'],[/ Green = right .*$/,''],[/^none$/,'No shorts']
  ];
  var UPN=/^[A-Z0-9 &.,'’\-\/()]+$/, UPW=/\b(INC|CORP|LLC|L\.L\.C\.|LP|L\.P\.|AG|PLC|SA|PARTNERS|PARTNERSHIP|CAPITAL|THERAPEUTICS|PHARMACEUTICALS|BIOSCIENCES|BIOTHERAPEUTICS|BIO|COMPANIES|GROUP|HOLDINGS|MANAGEMENT|ASSOCIATES|HERMES|ADVISORS|INVESTMENTS|LIMITED)\b/;
  var KEEP={LLC:1,'L.L.C.':1,LP:1,'L.P.':1,AG:1,PLC:'Plc',SA:1,GP:1,USA:1,II:1,III:1,IV:1,VI:1};
  function tcase(s){return s.toLowerCase().replace(/(^|[\s\-\/(&])([a-z])/g,function(m,a,c){return a+c.toUpperCase();}).replace(/\b(Llc|L\.l\.c\.|Lp|L\.p\.|Ag|Sa|Gp|Usa|Ii|Iii|Iv|Vi)\b/g,function(w){return w.toUpperCase();}).replace(/\bInc\b\.?/g,'Inc.').replace(/\bCo\b/g,'Co.').replace(/\.\./g,'.');}
  function rewriteText(n){var t=n.nodeValue,o=t;if(!t||!t.trim())return;
    for(var i=0;i<RW.length;i++)t=t.replace(RW[i][0],RW[i][1]);
    var tt=t.trim();if(tt.length>6&&UPN.test(tt)&&/[A-Z]{3,}/.test(tt)&&tt.indexOf(' ')>0&&UPW.test(tt)&&!(n.parentElement&&/^(TH|SUMMARY)$/.test(n.parentElement.tagName)))t=t.replace(tt,tcase(tt));
    if(t!==o){if(n.__g==null)n.__g=o;n.nodeValue=t;}}
  // ---- blocks that are notes, hints or caveats ----
  var NOTE=[/^Names we hold or have a call on that moved/,/^or open Research › Companies for every name/,/^How the ranking picks ideas/,/^The first forward read needs/,
    /^Read with care: this is hindsight/,/^Two ways to read it/,/^How to read it/,/^annual totals ÷ 4/,/^IPOs and how they have traded are now on/,
    /with no size in the filing are hidden/,/^Added to the specialist set this month/,/^Click any quarter to see/,/^Click a label at the right to drill in/,
    /^areas within each cluster sorted by/,/^click a cluster line, dot or label/,/^answered from the model and the filings/,/^Awaiting data — column ready to populate/,
    /^Sep 12 snapshot \(/,/^Input judgement\./,/^If asked: lead with what the record taught us/,/^marks start with the next weekly run/,/ — vs passed /,/^Units: /,/^▲ more \/ ▼ less of their biotech book/,/^Names frozen each week/,/^Start every session here/];
  function markNotes(root){root.querySelectorAll('div,p,li,span,summary,details,small').forEach(function(e){if(e.__gn)return;var t=(e.textContent||'').trim();if(!t||t.length>900)return;
    for(var i=0;i<NOTE.length;i++){if(NOTE[i].test(t)){var tgt=e.tagName==='SUMMARY'?e.parentElement:e;var kids=e.tagName==='SUMMARY'?[]:tgt.querySelectorAll('div,p,li,span');var smaller=false;for(var j=0;j<kids.length;j++){if(NOTE[i].test((kids[j].textContent||'').trim())){smaller=true;break;}}
      if(!smaller){tgt.classList.add('v3-int');var card=tgt.closest('.v3-card');if(card&&/^(Two ways to read it|How to read it)/.test(t))card.classList.add('v3-int');}e.__gn=1;return;}}});}
  // ---- reviewer notes -> published take ----
  var WHYH=/^(Why we differ|Why we differ from the price|Why it is in the book|Why)$/;
  function swapWhy(root){root.querySelectorAll('table').forEach(function(tb){var hs=[].slice.call(tb.querySelectorAll('tr:first-child th, thead th'));var ci=-1;hs.forEach(function(h,i){if(WHYH.test((h.textContent||'').trim())&&!/^Why$/.test((h.textContent||'').trim()))ci=i;});if(ci<0)return;
      tb.querySelectorAll('tr').forEach(function(tr){var c=tr.children[ci];if(!c||c.tagName!=='TD'||c.__gs)return;var tk=tr.querySelector('.tk[data-tk]');tk=tk&&tk.getAttribute('data-tk');if(!tk||!OL[tk])return;
        var keep=[].slice.call(c.querySelectorAll('span,em,small')).filter(function(x){return (x.textContent||'').trim().length<14&&!x.querySelector('span');});
        var old=document.createElement('span');old.className='v3-int';while(c.firstChild)old.appendChild(c.firstChild);var pub=document.createElement('span');pub.className='v3-pub';pub.textContent=OL[tk]+' ';
        c.appendChild(pub);keep.forEach(function(k){pub.appendChild(k.cloneNode(true));});c.appendChild(old);c.__gs=1;});});
    root.querySelectorAll('li').forEach(function(li){if(li.__gs)return;var tk=li.querySelector('.tk[data-tk]');if(!tk)return;var k=tk.getAttribute('data-tk');if(!OL[k])return;
      var x=li.querySelector('.v3-ol-x');var sp=null;if(x){var kids=x.querySelectorAll('span[title]');sp=kids.length?kids[kids.length-1]:null;if(!sp){var tn=[].slice.call(x.childNodes).filter(function(n){return n.nodeType===3&&n.nodeValue.replace(/[\s·]/g,'').length>0;});sp=document.createElement('span');if(tn.length){var last=tn[tn.length-1];x.replaceChild(sp,last);sp.__go=last.nodeValue;}else x.appendChild(sp);}[].slice.call(x.childNodes).forEach(function(n){if(n.nodeType===3&&/^[\s·]*$/.test(n.nodeValue)&&n.nodeValue.indexOf('·')>=0)n.nodeValue=' ';});}
      else{var mm=li.textContent.match(/^\s*([A-Z]{2,5})(\s+(?:short\s+)?[\d.]+%:)/);var hb=li.firstElementChild;if(mm&&hb&&(hb.textContent||'').trim()===mm[1]){var keepOld=document.createElement('span');keepOld.className='v3-int';while(hb.nextSibling)keepOld.appendChild(hb.nextSibling);li.appendChild(document.createTextNode(mm[2]+' '));sp=document.createElement('span');li.appendChild(sp);li.appendChild(keepOld);}}
      if(sp){if(sp.__go==null)sp.__go=sp.textContent;sp.textContent=(x?' ':'')+OL[k];sp.removeAttribute('title');li.__gs=1;}});}
  // ---- tiny samples, empty states, empty boxes ----
  function hideRow(tr){tr.classList.add('v3-int');}
  function smallSamples(root){
    root.querySelectorAll('table').forEach(function(tb){var hs=[].slice.call(tb.querySelectorAll('tr:first-child th'));var H=hs.map(function(h){return (h.textContent||'').trim();});
      var iR=H.indexOf('Right');if(iR>=0)tb.querySelectorAll('tr').forEach(function(tr){var c=tr.children[iR];var m=c&&(c.textContent||'').match(/(\d+)\s*\/\s*(\d+)/);if(m&&+m[2]<8)hideRow(tr);});
      var iL=H.indexOf('Longs'),iS=H.indexOf('Shorts');if(H.indexOf('Spread')>=0&&iL>=0&&iS>=0)tb.querySelectorAll('tr').forEach(function(tr){var a=+((tr.children[iL]||{}).textContent||'x'),b=+((tr.children[iS]||{}).textContent||'x');if(isFinite(a)&&isFinite(b)&&(a<5||b<5))hideRow(tr);});
      var iP=H.indexOf('Positions');if(iP>=0&&H.indexOf('Fund')>=0){var k=0;tb.querySelectorAll('tr').forEach(function(tr){var c=tr.children[iP];if(!c||c.tagName!=='TD')return;var v=+(c.textContent||'').trim();if(isFinite(v)&&v<8){hideRow(tr);var nx=tr.nextElementSibling;if(nx&&nx.children.length===1)hideRow(nx);}else{k++;var f=tr.children[0];if(f&&/^\d+$/.test((f.textContent||'').trim())){if(f.__gk==null)f.__gk=f.textContent;f.textContent=k;}}});}
      var iN=H.indexOf('Names');if(iN>=0&&H[0]==='Area')tb.querySelectorAll('tr').forEach(function(tr){var c=tr.children[iN];var v=c&&+(c.textContent||'').trim();if(c&&c.tagName==='TD'&&isFinite(v)&&v<3)hideRow(tr);});});
    // group-flow rows such as "Platforms (2)"
    root.querySelectorAll('tr,div').forEach(function(e){if(e.children.length>6||e.__gm)return;var f=e.firstElementChild;if(!f)return;var m=(f.textContent||'').trim().match(/^[A-Z][\w &,\/'’-]+ \((\d+)\)$/);if(m&&+m[1]<5&&e.querySelector('[class*=bar],svg,.v3-pos,.v3-neg,.brf-pos,.brf-neg')){e.classList.add('v3-int');e.__gm=1;}});
    root.querySelectorAll('tr').forEach(function(tr){var t=(tr.textContent||'').replace(/\s+/g,' ');if(/\b1 areas? · [12] names?\b/.test(t))tr.classList.add('v3-int');});
    root.querySelectorAll('svg text').forEach(function(t){var m=(t.textContent||'').trim().match(/^(Other|Platforms) [+−-]\d+%$/);if(!m)return;t.classList.add('v3-int');var c=t.getAttribute('fill')||getComputedStyle(t).fill;t.ownerSVGElement.querySelectorAll('path,polyline').forEach(function(pth){var st=pth.getAttribute('stroke')||'';if(st&&st===c)pth.classList.add('v3-int');});});
    root.querySelectorAll('div,h3,h4').forEach(function(h){if(h.__gz||h.children.length>3)return;if(/^[A-Z][a-z]{2} \d{4}\s*0 catalysts$/.test((h.textContent||'').trim())){h.classList.add('v3-int');var nx=h.nextElementSibling;if(nx)nx.classList.add('v3-int');h.__gz=1;}});
    // tiles that show no value yet, and empty cards
    root.querySelectorAll('.v3-tile').forEach(function(t){var v=t.querySelector('.v');var vt=v&&(v.textContent||'').trim();if(v&&(/^(—|0)$/.test(vt)||/^0 of \d+$/.test(vt))&&/Return vs XBI|With the beta hedge|Weeks of history|Catalysts scored|Our odds vs the market/.test(t.textContent))t.classList.add('v3-int');if(/^Names frozen each week/.test((t.textContent||'').trim()))t.classList.add('v3-int');});
    root.querySelectorAll('div').forEach(function(d){if(d.__ge)return;var t=(d.textContent||'').trim();if(/^0\s+events where we differed by 10\+ points/.test(t)&&t.length<200){d.classList.add('v3-int');var pv=d.previousElementSibling;if(pv&&/^Our record:/.test((pv.textContent||'').trim()))pv.classList.add('v3-int');d.__ge=1;}});
    root.querySelectorAll('.v3-card').forEach(function(c){if(!(c.innerText||'').trim()&&!c.classList.contains('v3-int')&&c.offsetParent){var vis=[].some.call(c.querySelectorAll('svg,canvas,img'),function(v){return v.getBoundingClientRect().height>0;});if(!vis){c.classList.add('v3-int');var pp=c.parentElement;if(pp&&/v3-g2/.test(pp.className))pp.classList.add('v3-g1');}}});
    root.querySelectorAll('.v3-card').forEach(function(c){if(!(c.textContent||'').trim()&&!c.querySelector('canvas,img')&&![].some.call(c.querySelectorAll('svg'),function(v){return v.querySelectorAll('*').length>3;}))c.classList.add('v3-int');});
    // Has it worked, section 1: before any catalyst is scored, show one line instead of an empty scoreboard
    root.querySelectorAll('div').forEach(function(d){if(d.__gt||d.children.length>12)return;var t=(d.textContent||'').trim();if(/first frozen forecast/.test(t)&&/usable read/.test(t)&&t.length<220&&!d.parentElement.closest('[data-gtl]')){var kids=[].slice.call(d.querySelectorAll('div'));if(kids.some(function(k){var x=(k.textContent||'').trim();return /first frozen forecast/.test(x)&&/usable read/.test(x)&&x.length<t.length;}))return;d.classList.add('v3-int');d.setAttribute('data-gtl','1');d.__gt=1;var m=t.match(/([A-Z][a-z]{2} \d{1,2})\s*first read/);var ln=document.createElement('div');ln.className='v3-pub v3-gline';ln.textContent='First scored read on forward calls: '+(m?m[1]:'four weeks after the first forecast')+'. Upcoming catalysts that will be scored are listed below.';d.parentNode.insertBefore(ln,d);}});
    root.querySelectorAll('div').forEach(function(d){if(d.__gr)return;if(/^Our record: past events where we differed/.test((d.textContent||'').trim())&&(d.textContent||'').trim().length<120){var nx=d.nextElementSibling;if(nx&&(nx.classList.contains('v3-int')||!(nx.innerText||'').trim())){d.classList.add('v3-int');nx.classList.add('v3-int');d.__gr=1;}}});
    // a leading separator left by a missing field ("· Lung cancer")
    var tw=document.createTreeWalker(root,4),tn;while(tn=tw.nextNode()){if(/^\s*·\s/.test(tn.nodeValue)){var ps=tn.previousSibling||(tn.parentElement&&tn.parentElement.childNodes.length===1?tn.parentElement.previousSibling:null);if(!ps&&tn.parentElement&&tn.parentElement.childNodes.length===1)ps=null;if(tn.parentElement&&tn.parentElement.childNodes.length===1&&tn.parentElement.previousSibling&&(tn.parentElement.previousSibling.textContent||'').trim())continue;if(!ps||(ps.nodeType===1&&!(ps.textContent||'').trim())||(ps.nodeType===3&&!ps.nodeValue.trim())){if(tn.__g==null)tn.__g=tn.nodeValue;tn.nodeValue=tn.nodeValue.replace(/^\s*·\s+/,'');}}}
    // the Today news labels repeat their badge ("Data Data")
    root.querySelectorAll('.v3-lab > .v3-kind').forEach(function(b){b.classList.add('v3-int');});
    // drawer: legacy thesis paragraph and file-name sources
    root.querySelectorAll('p,div').forEach(function(e){if(e.__gl||e.children.length>8)return;var t=(e.textContent||'').trim();if(/^(LONG|SHORT|WATCH|AVOID|HOLD|STRONG BUY|STRONG SHORT) — /.test(t)&&t.length>200&&!e.querySelector('table')){var dr=e.closest('.drawer,#drawer,.drw,[class*=drawer]');if(!dr)return;e.classList.add('v3-int');var tk=(dr.querySelector('.tk[data-tk]')||{}).getAttribute;var T=null;var h=dr.textContent.match(/\b([A-Z]{2,5})\b/);T=h&&h[1];if(T&&OL[T]){var p=document.createElement('p');p.className='v3-pub';p.textContent=OL[T];e.parentNode.insertBefore(p,e);}e.__gl=1;}});
    root.querySelectorAll('table').forEach(function(tb){var hs=[].slice.call(tb.querySelectorAll('tr:first-child th'));var i=-1;hs.forEach(function(h,j){if(/^SOURCE$/i.test((h.textContent||'').trim()))i=j;});if(i<0)return;tb.querySelectorAll('tr').forEach(function(tr){var c=tr.children[i];if(c)c.classList.add('v3-int');});});
  }
  // ---- chart labels: hide overlapping text in dense scatters; spread stacked end labels ----
  function declutter(root){root.querySelectorAll('svg').forEach(function(svg){if(svg.__gd)return;var T=[].slice.call(svg.querySelectorAll('text'));if(T.length<12)return;svg.__gd=1;
      var byX={};T.forEach(function(t){var x=Math.round(+t.getAttribute('x')||0);(byX[x]=byX[x]||[]).push(t);});
      Object.keys(byX).forEach(function(x){var L=byX[x];if(L.length<4||L.length>20)return;L.sort(function(a,b){return (+a.getAttribute('y'))-(+b.getAttribute('y'));});var last=-1e9;L.forEach(function(t){var y=+t.getAttribute('y');var fs=parseFloat(t.getAttribute('font-size')||getComputedStyle(t).fontSize)||11;if(y<last+fs*1.05){if(t.__gy==null)t.__gy=y;y=last+fs*1.05;t.setAttribute('y',y);}last=y;});});
      if(T.length<60)return;svg.classList.add('v3-halo');var placed=[];var pr=T.map(function(t){var fw=getComputedStyle(t).fontWeight;return {t:t,b:t.getBBox(),p:(+fw>=600?2:0)+((t.textContent||'').length<=5?1:0)};});
      pr.sort(function(a,b){return b.p-a.p;});pr.forEach(function(o){var b=o.b;if(!b.width)return;var hit=placed.some(function(q){return !(b.x+b.width<q.x||q.x+q.width<b.x||b.y+b.height<q.y||q.y+q.height<b.y);});if(hit&&/^[A-Z0-9]{2,6}$/.test((o.t.textContent||'').trim())){o.t.classList.add('v3-int');}else placed.push(b);});});}
  // ---- one-line source attribution at the foot of each page ----
  function source(root){var b=document.getElementById('brf');if(!b||b.querySelector('.v3-srcline'))return;var d=document.createElement('div');d.className='v3-srcline';d.textContent=SRC;b.appendChild(d);}
  function walk(root){var w=document.createTreeWalker(root,4);var n;while(n=w.nextNode()){var p=n.parentElement;if(p&&/^(SCRIPT|STYLE|TEXTAREA)$/.test(p.tagName))continue;rewriteText(n);}}
  var busy=false;
  function run(){if(!G()||busy)return;busy=true;try{document.querySelectorAll(ROOTS).forEach(function(r){walk(r);markNotes(r);swapWhy(r);smallSamples(r);declutter(r);});source();
      // nav: the walkthrough, the internal guide and the archive menu are notes
      document.querySelectorAll('#nav5 button').forEach(function(b){var t=(b.textContent||'').trim();if(t==='?'||/^Walkthrough and questions/.test(t)||(b.classList.contains('n5-lens')&&t==='Walkthrough'))b.classList.add('v3-int');});
      document.querySelectorAll('.gbtn').forEach(function(b){if(/Refresh|Prices/.test(b.textContent))b.classList.add('v3-int');});
      btn(99);
    }catch(e){if(window.console)console.warn('guest layer',e);}busy=false;}
  var tm=null;new MutationObserver(function(){if(busy)return;if(!G()){btn(99);return;}clearTimeout(tm);tm=setTimeout(run,120);}).observe(document.body,{childList:true,subtree:true});
  window.V3_GUEST=run;
  // ---- the Notes toggle (off by default) ----
  function btn(k){var n=document.getElementById('nav5');if(!n){if(k<40)setTimeout(function(){btn(k+1);},250);return;}
    if(!n.querySelector('.v3-notesbtn')){var b=document.createElement('button');b.className='n5-about v3-notesbtn';b.type='button';var lab=function(){b.textContent=G()?'Notes':'Notes on';b.setAttribute('aria-pressed',G()?'false':'true');};lab();
      b.onclick=function(){var on=document.body.classList.toggle('v3-clean');try{localStorage.setItem('v3-notes',on?'0':'1');}catch(_){}lab();var a=document.querySelector('#nav5 .n5-lens.on');if(a)a.click();else location.reload();};
      var ref=n.querySelector('.v3-asof');if(ref)n.insertBefore(b,ref);else n.appendChild(b);}
    if(k<40)setTimeout(function(){btn(k+1);},500);}
  btn(0);setTimeout(run,300);
})();
