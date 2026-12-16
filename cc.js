/* Aviso de cookies y Google Analytics 4 con consentimiento previo (mismo modelo que las otras guías).
   Analytics solo se carga si el visitante pulsa «Aceptar». La elección se guarda en localStorage y en la cookie técnica ssi_consent (180 días). */
(function(){
var G=''; // Pendiente: ID de Google Analytics de penedes.si. Sin ID no se carga nada ni sale el aviso.
if(!G)return;
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}window.gtag=gtag;
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'});
window.ssiGA=function(){if(window.ssiGAon)return;window.ssiGAon=1;gtag('consent','update',{analytics_storage:'granted'});
var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+G;document.head.appendChild(s);gtag('js',new Date());gtag('config',G)};
function get(){var c=null;try{c=localStorage.getItem('ssi_consent')}catch(e){}if(!c){var m=document.cookie.match(/(?:^|; )ssi_consent=([^;]+)/);c=m?m[1]:null}return c}
if(get()==='granted')window.ssiGA();
var T={es:['Usamos cookies de Google Analytics para saber cuántas personas visitan la guía y qué páginas leen. Solo se activan si las aceptas.','Aceptar','Rechazar','Más información','Aviso de cookies'],
ca:['Fem servir galetes de Google Analytics per saber quantes persones visiten la guia i quines pàgines llegeixen. Només s’activen si les acceptes.','Acceptar','Rebutjar','Més informació','Avís de galetes'],
en:['We use Google Analytics cookies to see how many people visit the guide and which pages they read. They are only switched on if you accept them.','Accept','Reject','More information','Cookie notice']};
function save(v){try{localStorage.setItem('ssi_consent',v)}catch(e){}document.cookie='ssi_consent='+v+'; Max-Age=15552000; Path=/; SameSite=Lax; Secure'}
function clearGA(){document.cookie.split('; ').forEach(function(c){var n=c.split('=')[0];if(/^_ga/.test(n)){var h=location.hostname.replace(/^www\./,'');['',';domain=.'+h,';domain='+h].forEach(function(d){document.cookie=n+'=; Max-Age=0; Path=/'+d})}})}
function init(){
var st=document.createElement('style');st.textContent='#ssi-cc{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:720px;margin:0 auto;background:#fff;color:#1d2a33;border:1px solid #d9e1e7;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.18);padding:16px 18px;font-size:15px;line-height:1.45;display:none}#ssi-cc p{margin:0 0 12px}#ssi-cc a{color:inherit;text-decoration:underline}#ssi-cc .b{display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end}#ssi-cc button{font:inherit;font-weight:600;border-radius:999px;padding:.55em 1.3em;cursor:pointer;border:1px solid #173a4a}#ssi-cc .ok{background:#173a4a;color:#fff}#ssi-cc .no{background:#fff;color:#173a4a}';
document.head.appendChild(st);
var b=document.createElement('div');b.id='ssi-cc';b.setAttribute('role','dialog');b.setAttribute('aria-live','polite');
b.innerHTML='<p><span></span> <a href="/cookies/"></a></p><div class="b"><button type="button" class="no"></button><button type="button" class="ok"></button></div>';
document.body.appendChild(b);
function txt(){var t=T[document.documentElement.lang]||T.es;b.querySelector('span').textContent=t[0];b.querySelector('.ok').textContent=t[1];b.querySelector('.no').textContent=t[2];b.querySelector('a').textContent=t[3];b.setAttribute('aria-label',t[4])}
txt();new MutationObserver(txt).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
b.querySelector('.ok').onclick=function(){save('granted');b.style.display='none';window.ssiGA()};
b.querySelector('.no').onclick=function(){var was=window.ssiGAon;save('denied');clearGA();b.style.display='none';if(was)location.reload()};
window.ssiConsentOpen=function(){b.style.display='block'};
var c=get();if(c!=='granted'&&c!=='denied')b.style.display='block';
document.querySelectorAll('[data-cc-open]').forEach(function(x){x.onclick=function(e){e.preventDefault();window.ssiConsentOpen()}});
}
if(document.body)init();else document.addEventListener('DOMContentLoaded',init);
})();
