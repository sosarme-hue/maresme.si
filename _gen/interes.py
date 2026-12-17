# Acceso por intereses, sin tener que saber el municipio: /comer/, /dormir/, /playas/, /naturaleza/,
# /patrimonio/, /comercios/, /inmobiliarias/ (más /agenda/, que genera agenda.py) y el bloque de la portada.
import os, sys, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blog, dirdata
from dirpages import tr
E = html.escape
GEN = blog.GEN; ROOT = blog.ROOT; T = blog.TOWNS
def T3(t): return tr(*t)
NAT = re.compile(r'Turó|Montcabrer|Montnegre|Montalt|Sendero|Parque|Parc|Sierra|Serra|Puig|Cueva|Cova|Roca|Mirador|Vistas|Fuentes|Font |Viñedos|riera|Jardines|Pedracastell|Corredor|GR-|Dona Morta|Montbarbat', re.I)
def kind(s):
    n = s['name']['es']
    if n.startswith(('Playa', 'Cala')) or 'platja' in s['key']: return 'playas'
    if NAT.search(n) and not re.search(r'Iglesia|Castillo|Museo|Ermita|Capilla|Torre|Poblado|Yacimiento|Dolmen|Menhir', n): return 'naturaleza'
    return 'patrimonio'
SIGHTS = {'playas': [], 'naturaleza': [], 'patrimonio': []}
for s, t in sorted(T.items()):
    for x in t['sights']:
        SIGHTS[kind(x)].append((s, x))
DIR = {s: dirdata.load(s) for s in T if os.path.exists(f'{GEN}/dir/{s}.txt')}
PAGES = [  # slug, (es,ca,en) título, (es,ca,en) entradilla, fuente
 ('comer', ('Dónde comer en el Maresme', 'On menjar al Maresme', 'Where to eat in the Maresme'), ('Restaurantes, bares, cafeterías y pastelerías mejor valorados de los 30 municipios. Filtra por municipio o busca por nombre o tipo de cocina.', 'Restaurants, bars, cafeteries i pastisseries més ben valorats dels 30 municipis. Filtra per municipi o cerca per nom o tipus de cuina.', 'The best-rated restaurants, bars, cafés and bakeries in the 30 towns. Filter by town or search by name or cuisine.'), ('dir', ['comer'])),
 ('dormir', ('Dónde dormir en el Maresme', 'On dormir al Maresme', 'Where to stay in the Maresme'), ('Hoteles, apartamentos, campings y casas rurales con buena valoración en toda la comarca.', 'Hotels, apartaments, càmpings i cases rurals ben valorats a tota la comarca.', 'Well-rated hotels, apartments, campsites and rural stays across the county.'), ('dir', ['dormir'])),
 ('playas', ('Playas del Maresme', 'Platges del Maresme', 'Maresme beaches'), ('Las playas y calas de la costa del Maresme, de Montgat a Malgrat de Mar, con foto y municipio.', 'Les platges i cales de la costa del Maresme, de Montgat a Malgrat de Mar, amb foto i municipi.', 'Beaches and coves along the Maresme coast, from Montgat to Malgrat de Mar.'), ('sights', 'playas')),
 ('naturaleza', ('Naturaleza y senderismo en el Maresme', 'Natura i senderisme al Maresme', 'Nature and hiking in the Maresme'), ('Montañas, miradores, fuentes, parques y senderos del Montnegre, el Corredor y la Serralada de Marina.', 'Muntanyes, miradors, fonts, parcs i senders del Montnegre, el Corredor i la Serralada de Marina.', 'Hills, viewpoints, springs, parks and trails in the Montnegre, the Corredor and the Serralada de Marina.'), ('sights', 'naturaleza')),
 ('patrimonio', ('Patrimonio histórico del Maresme', 'Patrimoni històric del Maresme', 'Heritage of the Maresme'), ('Iglesias, castillos, torres de defensa, yacimientos íberos y romanos, museos y modernismo de los 30 municipios.', 'Esglésies, castells, torres de defensa, jaciments ibers i romans, museus i modernisme dels 30 municipis.', 'Churches, castles, watchtowers, Iberian and Roman sites, museums and modernisme in the 30 towns.'), ('sights', 'patrimonio')),
 ('comercios', ('Comercios y servicios del Maresme', 'Comerços i serveis del Maresme', 'Shops and services in the Maresme'), ('Tiendas, ocio y servicios mejor valorados de la comarca: de la panadería al taller, del museo a la peluquería.', 'Botigues, lleure i serveis més ben valorats de la comarca.', 'The best-rated shops, leisure and services in the county.'), ('dir', ['compras', 'ocio', 'servicios'])),
 ('inmobiliarias', ('Inmobiliarias del Maresme', 'Immobiliàries del Maresme', 'Estate agents in the Maresme'), ('Agencias inmobiliarias con buena valoración en los municipios del Maresme.', 'Agències immobiliàries ben valorades als municipis del Maresme.', 'Well-rated estate agents in the Maresme towns.'), ('dir', ['inmo'])),
]
ICON = {'comer': '🍽', 'dormir': '🛏', 'playas': '🏖', 'naturaleza': '🌲', 'agenda': '🎭', 'patrimonio': '🏰', 'comercios': '🛍', 'inmobiliarias': '🏠'}
ICSS = ('.ifil{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}.ifil select,.ifil input{font:inherit;border:1px solid #ccd4cf;border-radius:999px;padding:9px 14px;background:#fff}.ifil input{flex:1;min-width:220px}'
        '.igrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.icard{display:block;background:#fff;border:1px solid #eadfcd;border-radius:14px;padding:14px 16px}.icard b{display:block;font-size:17px}.icard small{display:block;color:#4a5a63}'
        '.icard .r{float:right;color:#136563;font-weight:700}.icard .tw{color:#136563;font-weight:700;font-size:12px;letter-spacing:.5px;text-transform:uppercase}.sgi{padding:0;overflow:hidden}.sgi img{width:100%;aspect-ratio:3/2;object-fit:cover;display:block}.sgi div{padding:12px 14px}'
        '.icount{color:#4a5a63;font-size:14px}.ihub{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:18px 0}.ihub a{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid #eadfcd;border-radius:16px;padding:16px 18px;font-weight:700;font-size:17px}'
        '.ihub a span{font-size:28px}.ihub a:hover{border-color:#d95121}@media(max-width:900px){.igrid{grid-template-columns:1fr 1fr}.ihub{grid-template-columns:1fr 1fr}}@media(max-width:560px){.igrid{grid-template-columns:1fr}}')
FJS = ("<script>(function(){var s=document.getElementById('ft'),q=document.getElementById('fq'),c=document.getElementById('fc'),it=[].slice.call(document.querySelectorAll('.igrid>[data-t2]'));"
       "function f(){var v=s.value,w=(q.value||'').toLowerCase(),n=0;it.forEach(function(x){var ok=(!v||x.dataset.t2===v)&&(!w||x.dataset.n.indexOf(w)>=0);x.style.display=ok?'':'none';if(ok)n++});c.textContent=n}"
       "s.onchange=f;q.oninput=f;var m=location.hash.match(/m=([a-z-]+)/);if(m){s.value=m[1]}f()})()</script>")
def hub():
    items = [(p[0], p[1]) for p in PAGES]
    items.insert(4, ('agenda', ('Agenda cultural', 'Agenda cultural', 'What’s on')))
    short = {'comer': ('Dónde comer', 'On menjar', 'Eat'), 'dormir': ('Dónde dormir', 'On dormir', 'Stay'), 'playas': ('Playas', 'Platges', 'Beaches'), 'naturaleza': ('Naturaleza y senderismo', 'Natura i senderisme', 'Nature & hiking'),
             'agenda': ('Agenda cultural', 'Agenda cultural', 'What’s on'), 'patrimonio': ('Patrimonio histórico', 'Patrimoni històric', 'Heritage'), 'comercios': ('Comercios y servicios', 'Comerços i serveis', 'Shops & services'), 'inmobiliarias': ('Inmobiliarias', 'Immobiliàries', 'Real estate')}
    return '<div class="ihub">' + ''.join(f'<a href="/{k}/"><span aria-hidden="true">{ICON[k]}</span><em style="font-style:normal" data-t="{T3(short[k])}"></em></a>' for k, _ in items) + '</div>'
def build():
    for slug, title, lead, (src, what) in PAGES:
        cards = []
        if src == 'dir':
            xs = [(s, x) for s, L in DIR.items() for x in L if x['sec'] in what]
            xs.sort(key=lambda p: (-(p[1]['rating'] * min(p[1]['votes'], 2000) ** .25), p[1]['name']))
            for s, x in xs:
                cards.append(f'<a class="icard" data-t2="{s}" data-n="{E((x["name"]+" "+" ".join(x["lab"])+" "+T[s]["name"]).lower(), quote=True)}" href="/{s}/directorio/{x["slug"]}/">'
                             f'<span class="r">★ {x["rating"]:.1f}</span><span class="tw">{E(T[s]["name"])}</span><b>{E(x["name"])}</b><small data-t="{T3(x["lab"])}"></small><small>{E(x["addr"])}</small></a>')
        else:
            for s, x in SIGHTS[what]:
                cards.append(f'<a class="icard sgi" data-t2="{s}" data-n="{E((x["name"]["es"]+" "+x["name"]["ca"]+" "+T[s]["name"]).lower(), quote=True)}" href="/{s}/#ver"><img src="/img/{s}/{x["key"]}.jpg" alt="{E(x["name"]["es"])}" loading="lazy">'
                             f'<div><span class="tw">{E(T[s]["name"])}</span><b data-t="{tr(x["name"]["es"], x["name"]["ca"], x["name"]["en"])}"></b><small data-t="{tr(x["d"]["es"], x["d"]["ca"], x["d"]["en"])}"></small></div></a>')
        towns = sorted({c.split('data-t2="')[1].split('"')[0] for c in cards}, key=lambda s: T[s]['name'])
        opts = ''.join(f'<option value="{s}">{E(T[s]["name"])}</option>' for s in towns)
        body = f'''<section class="wrap fic"><nav class="crumbs"><a href="/">Maresme</a> / <span data-t="{T3(title)}"></span></nav><div class="tag" data-t="Explora por intereses|Explora per interessos|Explore by interest"></div>
<h1 data-t="{T3(title)}"></h1><p class="lead" data-t="{T3(lead)}"></p>
<div class="ifil"><select id="ft" aria-label="Municipio"><option value="" data-t="Todos los municipios|Tots els municipis|All towns"></option>{opts}</select><input id="fq" type="search" data-p="Buscar…|Cercar…|Search…" aria-label="Buscar"></div>
<p class="icount"><span id="fc">{len(cards)}</span> <span data-t="resultados|resultats|results"></span></p>
<div class="igrid">{"".join(cards)}</div>
<h2 data-t="Otros intereses|Altres interessos|Other interests"></h2>{hub()}</section>{FJS}'''
        os.makedirs(f'{ROOT}/{slug}', exist_ok=True)
        open(f'{ROOT}/{slug}/index.html', 'w').write(blog.shell(f'{title[0]} · Maresme Sí', lead[0][:155], f'/{slug}/', body).replace('</style>', ICSS + '</style>', 1))
        print(slug, len(cards))
    # portada: bloque «Explora por intereses»
    idx = f'{ROOT}/index.html'; s = open(idx).read()
    blk = (f'<!--INT--><section class="wrap" id="intereses"><div class="tag" data-t="Sin saber el municipio|Sense saber el municipi|No need to know the town"></div>'
           f'<h2 data-t="Explora por intereses|Explora per interessos|Explore by interest"></h2>{hub()}</section><!--/INT-->')
    if '<!--INT-->' in s:
        a = s.index('<!--INT-->'); b = s.index('<!--/INT-->') + len('<!--/INT-->'); s = s[:a] + blk + s[b:]
    else:
        s = s.replace('<section class="wrap" id="towns">', blk + '\n<section class="wrap" id="towns">', 1)
    if '.ihub{' not in s: s = s.replace('</style>', ICSS + '</style>', 1)
    open(idx, 'w').write(s)
if __name__ == '__main__': build()
