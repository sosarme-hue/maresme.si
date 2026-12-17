# Buscador universal de maresme.si: /buscar/ + /buscar/indice.json
# Busca a la vez en municipios, fichas del directorio, lugares (qué ver), escapadas, blog, eventos y páginas por interés.
import json, os, sys, glob, html
GEN = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(GEN)
sys.path.insert(0, GEN)
import dirdata, blog
E = html.escape
T = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in glob.glob(f'{GEN}/towns/*.json') if not f.endswith('.img.json')}
NAME = {s: t['name'] for s, t in T.items()}

def tx(v):  # (es, ca, en) a partir de dict o tupla
    if isinstance(v, dict): return [v.get('es', ''), v.get('ca', ''), v.get('en', '')]
    if isinstance(v, (list, tuple)): return list(v) + [''] * (3 - len(v))
    return [v, v, v]

KW = {'comer': 'restaurantes restaurants bares cafeterias comida', 'dormir': 'hoteles hotels alojamiento allotjament apartamentos campings casas rurales',
      'playas': 'platges beaches calas', 'naturaleza': 'senderismo excursiones montaña rutas hiking natura', 'patrimonio': 'monumentos iglesias castillos museos historia',
      'comercios': 'tiendas botigues shops servicios serveis', 'inmobiliarias': 'pisos casas alquiler venta immobiliaries', 'agenda': 'eventos actes conciertos fiestas events'}
def index():
    I = []  # [tipo, [títulos es/ca/en], municipio, url, palabras extra]
    for s, t in sorted(T.items()):
        I.append(['m', [t['name']] * 3, '', f'/{s}/', 'municipio municipi town poble pueblo'])
        for x in t.get('sights', []):
            I.append(['l', tx(x['name']), t['name'], f'/{s}/#ver', ''])
        if os.path.exists(f'{GEN}/dir/{s}.txt'):
            for x in dirdata.load(s):
                I.append(['n', [x['name']] * 3, t['name'], f'/{s}/directorio/{x["slug"]}/', ' '.join(x['lab']) + ' ' + x['addr'] + ' ' + x['type']])
    R = json.load(open(f'{GEN}/escapadas/rutas.json', encoding='utf-8'))
    for r in R:
        I.append(['e', tx(r['title']), '', f'/escapadas/{r["slug"]}/', ' '.join(NAME.get(st[0], '') for st in r['stops']) + ' ' + ' '.join(tx(r['sub']))])
    for p in blog.load():
        I.append(['b', tx(p['title']), NAME.get(p['town'], ''), p['url'], ' '.join(tx(p['lead']))])
    try:
        A = json.load(open(f'{GEN}/data/agenda.json', encoding='utf-8'))
        for town, evs in A['events'].items():
            for e in evs:
                I.append(['a', [e['title']] * 3, NAME.get(e['town'], e['town']), f'/{e["town"]}/agenda/{e["slug"]}/', (e.get('start') or '')[:10] + ' ' + (e.get('place') or '') + ' ' + ' '.join(e.get('cats') or [])])
    except FileNotFoundError:
        pass
    for k, es, ca, en in [('comer', 'Dónde comer en el Maresme', 'On menjar al Maresme', 'Where to eat'), ('dormir', 'Dónde dormir en el Maresme', 'On dormir al Maresme', 'Where to stay'),
                          ('playas', 'Playas del Maresme', 'Platges del Maresme', 'Beaches'), ('naturaleza', 'Naturaleza y senderismo', 'Natura i senderisme', 'Nature and hiking'),
                          ('patrimonio', 'Patrimonio histórico', 'Patrimoni històric', 'Heritage'), ('comercios', 'Comercios y servicios', 'Comerços i serveis', 'Shops and services'),
                          ('inmobiliarias', 'Inmobiliarias', 'Immobiliàries', 'Estate agents'), ('agenda', 'Agenda cultural', 'Agenda cultural', 'What’s on')]:
        I.append(['i', [es, ca, en], '', f'/{k}/', KW.get(k, '')])
    return I

JS = r"""<script>
(function(){
var TY={m:'Municipios|Municipis|Towns',i:'Por intereses|Per interessos|By interest',n:'Negocios|Negocis|Businesses',l:'Qué ver|Què veure|Sights',e:'Escapadas|Escapades|Day trips',b:'Blog|Blog|Blog',a:'Agenda|Agenda|What’s on'};
var ORD='miaelbn',q=document.getElementById('sq'),out=document.getElementById('sr'),cnt=document.getElementById('sc'),D=[],T='';var m0=location.search.match(/[?&]q=([^&]*)/);if(m0)q.value=decodeURIComponent(m0[1].replace(/\+/g,' '));
function L(){return typeof l==='number'?l:0}function tt(s){return s.split('|')[L()]||s.split('|')[0]}
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[·'’]/g,' ')}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function run(){if(!D.length)return;var v=norm(q.value).trim(),w=v.split(/\s+/).filter(Boolean);history.replaceState(0,'',v?'?q='+encodeURIComponent(q.value):location.pathname);
 if(!w.length){out.innerHTML='';cnt.textContent='';return}
 var R={};D.forEach(function(x,i){var hay=T[i],ok=w.every(function(k){return hay.indexOf(k)>=0});if(!ok)return;var tit=norm(x[1].join(' ')),s=0;w.forEach(function(k){if(tit.indexOf(k)>=0)s+=2;if(tit.indexOf(k)===0)s+=1});(R[x[0]]=R[x[0]]||[]).push([s,x])});
 var h='',n=0;ORD.split('').forEach(function(k){var a=R[k];if(!a)return;a.sort(function(p,q){return q[0]-p[0]});n+=a.length;
  h+='<h2>'+tt(TY[k])+' <small>'+a.length+'</small></h2><div class="sgr">'+a.slice(0,k==='n'?60:24).map(function(p){var x=p[1];return '<a class="sres" href="'+['','/ca','/en'][L()]+x[3]+'"><b>'+esc(x[1][L()]||x[1][0])+'</b>'+(x[2]?'<small>'+esc(x[2])+'</small>':'')+'</a>'}).join('')+'</div>'+(a.length>(k==='n'?60:24)?'<p class="muted">'+tt('Afina la búsqueda para ver más.|Afina la cerca per veure\'n més.|Refine your search to see more.')+'</p>':'')});
 out.innerHTML=h||'<p>'+tt('Sin resultados. Prueba con otra palabra.|Cap resultat. Prova amb una altra paraula.|No results. Try another word.')+'</p>';cnt.textContent=n?n+' '+tt('resultados|resultats|results'):''}
fetch('/buscar/indice.json').then(function(r){return r.json()}).then(function(d){D=d;T=d.map(function(x){return norm(x[1].join(' ')+' '+x[2]+' '+x[4])});run()});
q.oninput=run;var o=self.onlang;self.onlang=function(){if(o)o();q.placeholder=tt('Restaurantes, hoteles, playas, eventos, municipios…|Restaurants, hotels, platges, actes, municipis…|Restaurants, hotels, beaches, events, towns…');run()};
})()</script>"""
CSS = ('.sbox{display:flex;gap:10px;margin:18px 0 6px}.sbox input{flex:1;font:inherit;font-size:19px;border:2px solid #136563;border-radius:999px;padding:13px 20px}'
       '#sr h2{margin:28px 0 10px;font-size:22px}#sr h2 small{color:#4a5a63;font-size:15px;font-weight:400}.sgr{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}'
       '.sres{display:block;background:#fff;border:1px solid #eadfcd;border-radius:12px;padding:11px 14px}.sres:hover{border-color:#d95121}.sres b{display:block}.sres small{color:#136563;font-size:13px}'
       '#sc{color:#4a5a63}@media(max-width:800px){.sgr{grid-template-columns:1fr 1fr}}@media(max-width:520px){.sgr{grid-template-columns:1fr}}')

def build():
    I = index()
    os.makedirs(f'{ROOT}/buscar', exist_ok=True)
    json.dump(I, open(f'{ROOT}/buscar/indice.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    body = f'''<section class="wrap"><nav class="crumbs"><a href="/">Maresme</a></nav>
<h1 class="fh" data-t="Buscar en el Maresme|Cercar al Maresme|Search the Maresme"></h1>
<p class="lead" data-t="Un solo buscador para los 30 municipios, {sum(1 for x in I if x[0]=='n')} negocios, lugares, escapadas, blog y agenda.|Un sol cercador per als 30 municipis, {sum(1 for x in I if x[0]=='n')} negocis, llocs, escapades, blog i agenda.|One search for the 30 towns, {sum(1 for x in I if x[0]=='n')} businesses, sights, day trips, blog and events."></p>
<form class="sbox" onsubmit="return false"><input id="sq" type="search" autofocus aria-label="Buscar" placeholder="Restaurantes, hoteles, playas, eventos, municipios…"></form><p id="sc"></p>
<div id="sr"></div></section>{JS}'''
    page = blog.shell('Buscar en el Maresme · Maresme Sí', 'Busca restaurantes, hoteles, playas, lugares, escapadas, eventos y artículos de los 30 municipios del Maresme.', '/buscar/', body)
    open(f'{ROOT}/buscar/index.html', 'w', encoding='utf-8').write(page.replace('</style>', CSS + '</style>', 1))
    print('buscar:', len(I), 'entradas', {k: sum(1 for x in I if x[0] == k) for k in 'minleba'})
if __name__ == '__main__': build()
