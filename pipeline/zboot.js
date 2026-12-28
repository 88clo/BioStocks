/* Dec 28 2026: data blocks ship compressed. Each large <script type="application/json" data-z> holds base64 raw-deflate JSON;
   the first time code asks for it (document.getElementById), it is inflated in place, so every reader stays unchanged and a
   block no view opens is never decoded. fflate 0.8.2 (MIT, pipeline/vendor) does the inflating. */
(function(){var F=window.fflate,g=Document.prototype.getElementById,td=new TextDecoder();
  function unz(e){try{var b=atob(e.textContent.trim()),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
      e.textContent=td.decode(F.inflateSync(u));}catch(x){console.error('zboot: could not inflate #'+e.id,x);}e.removeAttribute('data-z');}
  Document.prototype.getElementById=function(id){var e=g.call(this,id);if(e&&e.hasAttribute('data-z'))unz(e);return e;};
  window.ZBOOT_ALL=function(){document.querySelectorAll('script[data-z]').forEach(unz);};})();
/* Large inline scripts ship the same way: <script type="text/x-zjs" id="zjs-N"> holds the code, and the small script after it
   writes it back as an ordinary inline script while the page is still loading, so it runs at the same point and in the
   same global scope as before. */
window.ZRUN=function(id){var e=Document.prototype.getElementById.call(document,id);if(!e)return;var b=atob(e.textContent.trim()),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
  document.write('<script>'+new TextDecoder().decode(fflate.inflateSync(u))+'<\/script>');e.parentNode.removeChild(e);};
