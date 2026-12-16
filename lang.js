/* Selector de idioma con tres botones visibles (ES · CA · EN). Usa el <select id="lang"> existente, que queda oculto. */
(function(){
var s=document.getElementById('lang');if(!s)return;
var st=document.createElement('style');
st.textContent='#lang{display:none!important}.lb{display:inline-flex;border:1px solid #ccd4cf;border-radius:999px;padding:3px;gap:2px;background:#fff;flex:none}.lb button{font:inherit;font-weight:700;font-size:13px;border:0;background:none;color:#173a4a;padding:6px 10px;border-radius:999px;cursor:pointer;line-height:1}.lb button[aria-pressed=true]{background:#173a4a;color:#fff}';
document.head.appendChild(st);
var w=document.createElement('div');w.className='lb';w.setAttribute('role','group');w.setAttribute('aria-label','Idioma');
['ES','CA','EN'].forEach(function(n,i){var b=document.createElement('button');b.type='button';b.textContent=n;b.lang=n.toLowerCase();
b.onclick=function(){s.selectedIndex=i;s.dispatchEvent(new Event('change'))};w.appendChild(b)});
s.parentNode.insertBefore(w,s);
function mark(){var i=['es','ca','en'].indexOf(document.documentElement.lang);if(i<0)i=s.selectedIndex;[].forEach.call(w.children,function(b,k){b.setAttribute('aria-pressed',k==i)})}
new MutationObserver(mark).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});mark();
})();

(function(){var s=document.createElement("script");s.src="/cc.js";document.head.appendChild(s)})();
