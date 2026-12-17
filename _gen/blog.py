# Blog de maresme.si: genera /blog/ (archivo completo, siempre visible), una página por post
# y el bloque «Blog» de la portada con los últimos posts.
# Posts: _gen/blog/posts/AAAA-MM-DD-<municipio>.json  (ver README del blog en _gen/blog/README.md)
import os, json, glob, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dirpages import SCRIPT, tr
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from footer import FO, FC
E = html.escape
GEN = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(GEN)
CSS = open(f'{GEN}/town.css').read() + open(f'{GEN}/dir.css').read()
TOWNS = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f'{GEN}/towns/*.json') if not f.endswith('.img.json')}
MES = ('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split(),
       'gener febrer març abril maig juny juliol agost setembre octubre novembre desembre'.split(),
       'January February March April May June July August September October November December'.split())
G = '<a class="gai" href="https://guias.ai/?origen=maresme.si" data-t="Guias.ai · Para empresas|Guias.ai · Per a empreses|Guias.ai · For businesses"></a>'
BCSS = ('.bgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:18px 0}.bcard{display:block;background:#fff;border:1px solid #eadfcd;border-radius:16px;overflow:hidden}'
        '.bcard img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}.bcard div{padding:14px 16px}.bcard small{color:#136563;font-weight:700;letter-spacing:1px;text-transform:uppercase;font-size:11px}'
        '.bcard h3{margin:6px 0;font-size:20px;line-height:1.2}.bcard p{margin:0;color:#4a5a63;font-size:15px}.post{max-width:760px}.post img.phero{width:100%;border-radius:16px;margin:14px 0}'
        '.post h1{font-size:clamp(34px,5vw,56px);line-height:1.05}.post h2{margin:28px 0 8px}.post p{font-size:17px;line-height:1.65}.post .cr{font-size:12px;color:#777}.arch h2{margin:30px 0 4px}'
        '@media(max-width:900px){.bgrid{grid-template-columns:1fr 1fr}}@media(max-width:600px){.bgrid{grid-template-columns:1fr}}')

def dates(d):
    y, m, dd = map(int, d.split('-'))
    return tr(f'{dd} de {MES[0][m-1]} de {y}', f'{dd} de {MES[1][m-1]} de {y}', f'{MES[2][m-1]} {dd}, {y}')
def month(d):
    y, m, _ = map(int, d.split('-'))
    return tr(f'{MES[0][m-1].capitalize()} de {y}', f'{MES[1][m-1].capitalize()} de {y}', f'{MES[2][m-1]} {y}')

def load():
    P = []
    for f in sorted(glob.glob(f'{GEN}/blog/posts/*.json'), reverse=True):
        p = json.load(open(f, encoding='utf-8'))
        p['url'] = f'/blog/{p["slug"]}/'
        P.append(p)
    return P

def card(p):
    t = TOWNS[p['town']]['name']
    return (f'<a class="bcard" href="{p["url"]}"><img src="/{p["img"]}" alt="{E(p["alt"]["es"])}" loading="lazy">'
            f'<div><small>{E(t)} · <span data-t="{dates(p["date"])}"></span></small>'
            f'<h3 data-t="{tr(p["title"]["es"], p["title"]["ca"], p["title"]["en"])}"></h3>'
            f'<p data-t="{tr(p["lead"]["es"], p["lead"]["ca"], p["lead"]["en"])}"></p></div></a>')

def shell(title, desc, canon, body, img=''):
    og = f'<meta property="og:image" content="https://maresme.si/{img}">' if img else ''
    return f'''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="https://maresme.si{canon}">{og}
<style>{CSS}{BCSS}</style>
<header class="wrap"><a class="brand" href="/">Maresme <b>Sí</b></a><nav><a href="/#towns" data-t="Municipios|Municipis|Towns"></a><a href="/escapadas/" data-t="Escapadas|Escapades|Day trips"></a><a href="/agenda/" data-t="Agenda|Agenda|What’s on"></a><a href="/blog/" data-t="Blog|Blog|Blog"></a>{G}</nav><select id="lang" aria-label="Idioma"><option>ES</option><option>CA</option><option>EN</option></select></header>
<main>{body}</main>
{FO}<small data-t="{tr('Fotos de Wikimedia Commons con su licencia indicada en cada post.','Fotos de Wikimedia Commons amb la llicència indicada a cada post.','Photos from Wikimedia Commons, licence shown in each post.')}"></small>{FC}
{SCRIPT}<script src="/lang.js"></script></html>'''

def para(s):
    return s  # texto plano, ya escapado más abajo

def post_page(p, others):
    t = TOWNS[p['town']]['name']
    body = []
    for L, lang in enumerate(('es', 'ca', 'en')):
        parts = []
        for x in p['body'][lang]:
            parts.append(f'<h2>{E(x[3:])}</h2>' if x.startswith('## ') else f'<p>{E(x)}</p>')
        body.append(f'<div class="lg" data-l="{L}"{" hidden" if L else ""}>{"".join(parts)}</div>')
    more = ''.join(card(o) for o in others[:3])
    html_ = f'''<article class="wrap fic post"><nav class="crumbs"><a href="/">Maresme</a> / <a href="/blog/">Blog</a> / <a href="/{p["town"]}/">{E(t)}</a></nav>
<div class="tag">{E(t)} · <span data-t="{dates(p["date"])}"></span></div>
<h1 data-t="{tr(p["title"]["es"], p["title"]["ca"], p["title"]["en"])}"></h1>
<p class="lead" data-t="{tr(p["lead"]["es"], p["lead"]["ca"], p["lead"]["en"])}"></p>
<img class="phero" src="/{p["img"]}" alt="{E(p["alt"]["es"])}">
<p class="cr">{E(p.get("credit",""))}</p>
{"".join(body)}
<p><a class="pill" href="/{p["town"]}/" data-t="{tr("Ver la guía de "+t+" →","Veure la guia de "+t+" →","Open the "+t+" guide →")}"></a></p>
</article>
<section class="wrap"><h2 data-t="Más del blog|Més del blog|More from the blog"></h2><div class="bgrid">{more}</div><p><a href="/blog/" data-t="Ver todos los posts →|Veure tots els posts →|See all posts →"></a></p></section>
<script>self.onlang=()=>document.querySelectorAll('.lg').forEach(d=>d.hidden=+d.dataset.l!==l)</script>'''
    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title']['es'], 'description': p['lead']['es'],
          'datePublished': p['date'], 'image': 'https://maresme.si/' + p['img'], 'inLanguage': ['es', 'ca', 'en'],
          'mainEntityOfPage': 'https://maresme.si' + p['url'], 'author': {'@type': 'Organization', 'name': 'Maresme Sí', 'url': 'https://maresme.si/'},
          'publisher': {'@type': 'Organization', 'name': 'Maresme Sí', 'url': 'https://maresme.si/'}, 'about': {'@type': 'Place', 'name': t}}
    html_ += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>'
    return shell(f'{p["title"]["es"]} · Maresme Sí', p['lead']['es'], p['url'], html_, p['img'])

def build():
    P = load()
    for i, p in enumerate(P):
        os.makedirs(f'{ROOT}/blog/{p["slug"]}', exist_ok=True)
        others = [o for o in P if o is not p]
        open(f'{ROOT}/blog/{p["slug"]}/index.html', 'w').write(post_page(p, others))
    # archivo: todos los posts, por meses
    arch, cur = [], None
    for p in P:
        m = p['date'][:7]
        if m != cur:
            if cur: arch.append('</div>')
            arch.append(f'<h2 data-t="{month(p["date"])}"></h2><div class="bgrid">'); cur = m
        arch.append(card(p))
    if cur: arch.append('</div>')
    body = f'''<section class="wrap arch"><nav class="crumbs"><a href="/">Maresme</a> / Blog</nav><div class="tag">Maresme Sí</div>
<h1 data-t="Blog del Maresme|Blog del Maresme|Maresme blog"></h1>
<p class="lead" data-t="{tr('Cada día, dos municipios distintos del Maresme: historia, qué ver, dónde comer y planes. Todos los posts quedan aquí archivados.','Cada dia, dos municipis diferents del Maresme: història, què veure, on menjar i plans. Tots els posts queden arxivats aquí.','Every day, two different Maresme towns: history, sights, food and things to do. Every post stays archived here.')}"></p>
{"".join(arch)}</section>'''
    os.makedirs(f'{ROOT}/blog', exist_ok=True)
    open(f'{ROOT}/blog/index.html', 'w').write(shell('Blog del Maresme · Maresme Sí', 'Dos posts al día sobre los municipios del Maresme.', '/blog/', body))
    # portada: bloque con los 6 últimos
    idx = f'{ROOT}/index.html'; s = open(idx).read()
    blk = (f'<!--BLOG--><section class="wrap" id="blog"><div class="tag" data-t="Blog|Blog|Blog"></div><div class="row"><h2 data-t="{tr("Lo último del Maresme","El més nou del Maresme","Latest from the Maresme")}"></h2>'
           f'<a class="pill" href="/blog/" data-t="Ver todo el blog →|Veure tot el blog →|See the whole blog →"></a></div><div class="bgrid">{"".join(card(p) for p in P[:6])}</div></section><!--/BLOG-->')
    if '<!--BLOG-->' in s:
        a = s.index('<!--BLOG-->'); b = s.index('<!--/BLOG-->') + len('<!--/BLOG-->'); s = s[:a] + blk + s[b:]
    else:
        s = s.replace('<section class="plans" id="plans">', blk + '\n<section class="plans" id="plans">', 1)
    if '.bcard{' not in s: s = s.replace('</style>', BCSS + '</style>', 1)
    if 'href="#blog"' not in s:
        s = s.replace('<a href="#plans" data-t="Escapadas|Escapades|Day trips"></a>', '<a href="#plans" data-t="Escapadas|Escapades|Day trips"></a><a href="#blog" data-t="Blog|Blog|Blog"></a>', 1)
    open(idx, 'w').write(s)
    print('blog', len(P), 'posts')

if __name__ == '__main__':
    build()
    import buscar, i18n, runpy
    buscar.build(); i18n.build()
    runpy.run_path(os.path.join(GEN, 'sitemap.py'))
