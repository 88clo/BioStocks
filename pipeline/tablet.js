/* Tablet and touch layer (Dec 4 2026): makes the dashboard work on an iPad as on a laptop.
   - Top bar wraps onto two rows when the screen is narrower than the bar, and the page offset follows its real height.
   - Two-column card grids collapse to one column when a column would be squeezed or overflow.
   - Tables wider than their box scroll sideways inside their own box (with a fade hint) instead of panning the whole page.
   - Touch: tapping a non-interactive element with a tooltip shows it; a long press shows the tooltip of a button or link
     without triggering it. Inputs use 16px text so Safari does not zoom on focus; tap targets are at least 36px.
   It changes no data, calculation or filter. */
(function(){
  var root=document.documentElement;
  var touch=('ontouchstart' in window)||navigator.maxTouchPoints>0;
  if(touch)root.classList.add('is-touch');
  // 1. top bar height drives the page offset
  function navH(){var n=document.getElementById('nav5');if(!n)return;var h=Math.ceil(n.getBoundingClientRect().height);if(h>20)root.style.setProperty('--nav5h',h+'px');}
  var navRO=null;function watchNav(k){var n=document.getElementById('nav5');if(!n){if(k<60)setTimeout(function(){watchNav(k+1);},200);return;}
    if(window.ResizeObserver){navRO=new ResizeObserver(navH);navRO.observe(n);}navH();}
  watchNav(0);window.addEventListener('resize',navH);window.addEventListener('orientationchange',function(){setTimeout(navH,300);});
  // 2 and 3. grids and wide tables, re-checked after every render
  var busy=false,tm=null;
  function fit(){if(busy)return;busy=true;try{
    var W=window.innerWidth;
    document.querySelectorAll('#brf *,.drawer *,#drawer *').forEach(function(e){
      if(e.__tg||e.children.length<2)return;var cs=getComputedStyle(e);if(cs.display!=='grid')return;
      var cols=cs.gridTemplateColumns.split(' ').filter(Boolean).length;if(cols<2||cols>4)return;
      var squeezed=e.scrollWidth>e.clientWidth+4||[].some.call(e.children,function(c){return c.scrollWidth>c.clientWidth+6||c.getBoundingClientRect().width<200;});
      if(W<1180&&squeezed){e.style.gridTemplateColumns='minmax(0,1fr)';e.__tg=1;}
    });
    document.querySelectorAll('#brf table,.drawer table,#drawer table,#n5ol table,#n5pitch table').forEach(function(t){
      if(t.__tw||t.closest('.tab-scroll'))return;var p=t.parentElement;if(!p)return;
      var B=document.getElementById('brf'),edge=B&&B.contains(t)?B.getBoundingClientRect().left+B.clientWidth:window.innerWidth;
      if(t.scrollWidth>p.clientWidth+4||t.getBoundingClientRect().right>edge+2){var w=document.createElement('div');w.className='tab-scroll';p.insertBefore(w,t);w.appendChild(t);t.__tw=1;for(var q=w.parentElement;q&&q!==B&&q!==document.body;q=q.parentElement){q.style.minWidth='0';if(q.getBoundingClientRect().right>edge+2)q.style.maxWidth='100%';}
        var hint=function(){w.classList.toggle('more-right',w.scrollLeft+w.clientWidth<w.scrollWidth-4);w.classList.toggle('more-left',w.scrollLeft>4);};
        w.addEventListener('scroll',hint,{passive:true});hint();}
    });
  }catch(err){window.__tabletErr=String(err&&err.stack||err);}busy=false;}
  window.__tabletFit=fit;
  function obs(){new MutationObserver(function(){if(busy||tm)return;tm=setTimeout(function(){tm=null;fit();},250);}).observe(document.body,{childList:true,subtree:true});setTimeout(fit,600);}
  if(document.body)obs();else document.addEventListener('DOMContentLoaded',obs);
  var rt=null;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){document.querySelectorAll('[style*="grid-template-columns"]').forEach(function(e){if(e.__tg){e.style.gridTemplateColumns='';e.__tg=0;}});fit();},250);});
  // 4. tooltips on touch
  if(!touch)return;
  var pop=document.createElement('div');pop.className='touch-tip';pop.setAttribute('role','tooltip');if(document.body)document.body.appendChild(pop);else document.addEventListener('DOMContentLoaded',function(){document.body.appendChild(pop);});
  function show(el,x,y){var t=el.getAttribute('title')||el.getAttribute('data-tip');if(!t)return false;pop.textContent=t;pop.style.display='block';
    var W=window.innerWidth,H=window.innerHeight,r=pop.getBoundingClientRect();var left=Math.min(Math.max(8,x-r.width/2),W-r.width-8),top=y-r.height-14;if(top<8)top=y+18;if(top+r.height>H-8)top=H-r.height-8;
    pop.style.left=left+'px';pop.style.top=top+'px';return true;}
  function hide(){pop.style.display='none';}
  var INTER='a,button,select,input,textarea,summary,label,[onclick],.tk,[role=button],.pa-row,.n5-lens,.n5-tab';
  var lp=null,lpFired=false,sx=0,sy=0;
  document.addEventListener('touchstart',function(e){var t=e.touches[0];sx=t.clientX;sy=t.clientY;lpFired=false;var el=e.target.closest('[title],[data-tip]');
    clearTimeout(lp);if(!el)return;lp=setTimeout(function(){if(show(el,sx,sy))lpFired=true;},480);},{passive:true});
  document.addEventListener('touchmove',function(e){var t=e.touches[0];if(Math.abs(t.clientX-sx)+Math.abs(t.clientY-sy)>10)clearTimeout(lp);},{passive:true});
  document.addEventListener('touchend',function(){clearTimeout(lp);},{passive:true});
  document.addEventListener('click',function(e){
    if(lpFired){e.preventDefault();e.stopPropagation();lpFired=false;return;}   // long press showed a tooltip: swallow the click
    if(e.target.closest('.touch-tip')){hide();return;}
    var el=e.target.closest('[title],[data-tip]');
    if(el&&!e.target.closest(INTER)&&!el.matches(INTER)){if(pop.style.display==='block'&&pop.textContent===(el.getAttribute('title')||el.getAttribute('data-tip')))hide();else show(el,e.clientX,e.clientY);return;}
    hide();},true);
  document.addEventListener('scroll',hide,true);
})();
