# Escapadas por el Maresme: genera /escapadas/ y una página por ruta, con contenido amplio
# (lugares, fotos de Commons con crédito, consejos prácticos) a partir de escapadas/rutas.json
# y de los datos de cada municipio (_gen/towns/*.json). También actualiza las tarjetas de la portada.
import os, json, glob, html, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dirpages import tr
import blog
E = html.escape
GEN = blog.GEN; ROOT = blog.ROOT
R = json.load(open(f'{GEN}/escapadas/rutas.json', encoding='utf-8'))
T = blog.TOWNS
IMG = {s: json.load(open(f'{GEN}/towns/{s}.img.json')) for s in T if os.path.exists(f'{GEN}/towns/{s}.img.json')}
L3 = ('es', 'ca', 'en')
def t3(d): return tr(d['es'], d['ca'], d['en'])
def lg(fn):  # bloque por idioma
    return ''.join(f'<div class="lg" data-l="{i}"{" hidden" if i else ""}>{fn(L)}</div>' for i, L in enumerate(L3))
ECSS = ('.esc img.phero{display:block;width:100%;max-height:520px;object-fit:cover;border-radius:16px;margin:14px 0}.esc{max-width:1000px}.esc p{line-height:1.65}.esc .stop{margin:34px 0}.esc .stop h2{display:flex;align-items:center;gap:12px}.esc .num{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:50%;color:#fff;font:700 18px system-ui}'
        '.sgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin:14px 0}.sg{background:#fff;border:1px solid #eadfcd;border-radius:14px;overflow:hidden}.sg img{width:100%;aspect-ratio:3/2;object-fit:cover;display:block}'
        '.sg div{padding:12px 14px}.sg h3{margin:0 0 4px;font-size:19px}.sg p{margin:0;font-size:15px;line-height:1.5;color:#3d4d56}.sg small{display:block;margin-top:6px;font-size:11px;color:#888}.sg small a{color:#888}'
        '.tips{background:#fff;border:1px solid #eadfcd;border-radius:16px;padding:18px 22px;margin:30px 0}.tips li{margin:6px 0;line-height:1.5}.esc .links a{margin-right:8px}'
        '.ecards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:18px 0}.ecard{display:block;background:#fff;border:1px solid #eadfcd;border-top:5px solid;border-radius:16px;overflow:hidden}'
        '.ecard img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.ecard div{padding:14px 16px}.ecard h3{margin:0 0 6px;font-size:22px}.ecard p{margin:0;color:#4a5a63;font-size:15px}.ecard b{display:block;margin-top:10px;color:#136563}'
        '@media(max-width:900px){.ecards{grid-template-columns:1fr 1fr}}@media(max-width:600px){.ecards,.sgrid{grid-template-columns:1fr}}')

def sight(town, k):
    s = next(x for x in T[town]['sights'] if x['key'] == k)
    m = IMG.get(town, {}).get(k, {})
    cr = f'<small><a href="{E(m["page"])}" rel="noopener">{E(m.get("artist",""))} · {E(m.get("lic",""))}</a></small>' if m.get('page') else ''
    return (f'<div class="sg"><img src="/img/{town}/{k}.jpg" alt="{E(s["name"]["es"])}" loading="lazy"><div>'
            f'<h3 data-t="{t3(s["name"])}"></h3><p data-t="{t3(s["d"])}"></p>{cr}</div></div>')

def cover(r):
    t, ks = r['stops'][0]; return f'img/{t}/{ks[0]}.jpg'

def card(r):
    stops = ' → '.join(T[t]['name'] for t, _ in r['stops'])
    return (f'<a class="ecard" style="border-top-color:{r["color"]}" href="/escapadas/{r["slug"]}/"><img src="/{cover(r)}" alt="" loading="lazy"><div>'
            f'<h3 data-t="{t3(r["title"])}"></h3><p>{E(stops)}</p><b data-t="Leer la escapada →|Llegir l’escapada →|Read the itinerary →"></b></div></a>')

def page(r):
    stops = []
    for n, (t, ks) in enumerate(r['stops'], 1):
        name = T[t]['name']
        hist = T[t].get('hist') or {}
        dirl = f'<a class="pill" href="/{t}/directorio/" data-t="{tr("Dónde comer y dormir en "+name,"On menjar i dormir a "+name,"Where to eat and stay in "+name)}"></a>' if os.path.exists(f'{GEN}/dir/{t}.txt') else ''
        stops.append(f'''<section class="stop"><h2><span class="num" style="background:{r["color"]}">{n}</span>{E(name)}</h2>
<p class="lead" data-t="{t3(r["notes"][t])}"></p>
{lg(lambda L: f"<p>{E(hist.get(L,''))}</p>") if hist else ''}
<div class="sgrid">{''.join(sight(t, k) for k in ks)}</div>
<p class="links"><a class="pill" href="/{t}/" data-t="{tr("Guía completa de "+name+" →","Guia completa de "+name+" →","Full guide to "+name+" →")}"></a>{dirl}</p></section>''')
    others = ''.join(card(o) for o in R if o is not r)[:]
    body = f'''<article class="wrap fic esc"><nav class="crumbs"><a href="/">Maresme</a> / <a href="/escapadas/" data-t="Escapadas|Escapades|Day trips"></a> / <span data-t="{t3(r["title"])}"></span></nav>
<div class="tag" data-t="Ideas para un día|Idees per a un dia|One-day itineraries"></div>
<h1 data-t="{t3(r["title"])}"></h1>
<p class="lead" data-t="{t3(r["sub"])}"></p>
<img class="phero" src="/{cover(r)}" alt="{E(r["title"]["es"])}">
{lg(lambda L: "".join(f"<p>{E(p)}</p>" for p in r["intro"][L]))}
{"".join(stops)}
<div class="tips"><h2 data-t="Consejos prácticos|Consells pràctics|Practical tips"></h2>{lg(lambda L: "<ul>"+"".join(f"<li>{E(x)}</li>" for x in r["tips"][L])+"</ul>")}</div>
</article>
<section class="wrap"><h2 data-t="Más escapadas|Més escapades|More day trips"></h2><div class="ecards">{others}</div></section>
<script>self.onlang=()=>document.querySelectorAll('.lg').forEach(d=>d.hidden=+d.dataset.l!==l)</script>'''
    ld = {'@context': 'https://schema.org', '@type': 'TouristTrip', 'name': r['title']['es'], 'description': r['sub']['es'],
          'image': 'https://maresme.si/' + cover(r), 'url': f'https://maresme.si/escapadas/{r["slug"]}/',
          'itinerary': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n, 'item': {'@type': 'TouristDestination', 'name': T[t]['name'], 'url': f'https://maresme.si/{t}/'}} for n, (t, ks) in enumerate(r['stops'], 1)]}}
    body += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    return blog.shell(f'{r["title"]["es"]}: escapada por el Maresme · Maresme Sí', r['sub']['es'], f'/escapadas/{r["slug"]}/', body, cover(r)).replace('</style>', ECSS + '</style>', 1)

def build():
    for r in R:
        os.makedirs(f'{ROOT}/escapadas/{r["slug"]}', exist_ok=True)
        open(f'{ROOT}/escapadas/{r["slug"]}/index.html', 'w').write(page(r))
    body = f'''<section class="wrap"><nav class="crumbs"><a href="/">Maresme</a> / <span data-t="Escapadas|Escapades|Day trips"></span></nav><div class="tag" data-t="Ideas para un día|Idees per a un dia|One-day itineraries"></div>
<h1 data-t="Escapadas por el Maresme|Escapades pel Maresme|Maresme day trips"></h1>
<p class="lead" data-t="{tr('Siete rutas de un día por la costa y el interior del Maresme, con qué ver en cada parada y consejos para organizarte.','Set rutes d’un dia per la costa i l’interior del Maresme, amb què veure a cada parada i consells per organitzar-te.','Seven one-day routes along the Maresme coast and inland, with what to see at each stop and tips to plan your day.')}"></p>
<div class="ecards">{"".join(card(r) for r in R)}</div></section>'''
    open(f'{ROOT}/escapadas/index.html', 'w').write(blog.shell('Escapadas por el Maresme · Maresme Sí', 'Siete rutas de un día por el Maresme.', '/escapadas/', body).replace('</style>', ECSS + '</style>', 1))
    # portada: tarjetas estáticas en lugar de las rutas de Google Maps
    idx = f'{ROOT}/index.html'; s = open(idx).read()
    blk = f'<div id="routes" class="ecards"><!--ESC-->{"".join(card(r) for r in R)}<!--/ESC--></div>'
    s = re.sub(r'<div id="routes" class="[^"]*">.*?</div>(?=</div></section>)', lambda m: blk, s, count=1, flags=re.S) if '<!--ESC-->' in s else s.replace('<div id="routes" class="grid"></div>', blk, 1)
    s = re.sub(r"\$\('#routes'\)\.innerHTML=.*?\.join\(''\)\n", '', s, count=1, flags=re.S)
    if '.ecard{' not in s: s = s.replace('</style>', ECSS + '</style>', 1)
    s = s.replace('<a href="#plans" data-t="Escapadas|Escapades|Day trips"></a>', '<a href="/escapadas/" data-t="Escapadas|Escapades|Day trips"></a>', 1)
    open(idx, 'w').write(s)
    print('escapadas', len(R))
if __name__ == '__main__': build()
