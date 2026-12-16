# Agenda del Maresme: genera /agenda/ (toda la comarca, orden cronológico), /<municipio>/agenda/
# y una ficha por acto en /<municipio>/agenda/<acto>/, con explicación, horario, precio, lugar y
# enlaces a las webs que hablan del acto. Datos: data/agenda.json y data/agenda_archivo.json (fetch_agenda.py).
import os, sys, json, html, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blog
from dirpages import tr
E = html.escape
GEN = blog.GEN; ROOT = blog.ROOT; T = blog.TOWNS
AG = json.load(open(f'{GEN}/data/agenda.json'))
ARCH = json.load(open(f'{GEN}/data/agenda_archivo.json')) if os.path.exists(f'{GEN}/data/agenda_archivo.json') else {}
TODAY = datetime.date.today().isoformat()
CAT = {'espectacles': ('Espectáculos', 'Espectacles', 'Shows'), 'infantil': ('Infantil y familiar', 'Infantil i familiar', 'Kids and family'),
       'teatre': ('Teatro', 'Teatre', 'Theatre'), 'nadal': ('Navidad', 'Nadal', 'Christmas'), 'musica': ('Música', 'Música', 'Music'),
       'tradicional-i-popular': ('Cultura popular', 'Cultura popular', 'Folk traditions'), 'concerts': ('Conciertos', 'Concerts', 'Concerts'),
       'exposicions': ('Exposiciones', 'Exposicions', 'Exhibitions'), 'arts-visuals': ('Artes visuales', 'Arts visuals', 'Visual arts'),
       'dansa': ('Danza', 'Dansa', 'Dance'), 'divulgacio': ('Divulgación', 'Divulgació', 'Talks and outreach'), 'any-gaudi': ('Año Gaudí', 'Any Gaudí', 'Gaudí Year'),
       'circ': ('Circo', 'Circ', 'Circus'), 'rutes-i-visites': ('Rutas y visitas', 'Rutes i visites', 'Tours and visits'),
       'commemoracions': ('Conmemoraciones', 'Commemoracions', 'Commemorations'), 'fires-i-mercats': ('Ferias y mercados', 'Fires i mercats', 'Fairs and markets'),
       'cicles': ('Ciclos', 'Cicles', 'Series'), 'cinema': ('Cine', 'Cinema', 'Cinema'), 'festes': ('Fiestas', 'Festes', 'Festivals'),
       'llibres-i-lletres': ('Libros y letras', 'Llibres i lletres', 'Books'), 'conferencies': ('Conferencias', 'Conferències', 'Talks'),
       'festivals-i-mostres': ('Festivales', 'Festivals i mostres', 'Festivals'), 'gastronomia': ('Gastronomía', 'Gastronomia', 'Food and drink'),
       'cursos': ('Cursos', 'Cursos', 'Courses'), 'sardanes': ('Sardanas', 'Sardanes', 'Sardana dancing'), 'carnavals': ('Carnaval', 'Carnaval', 'Carnival')}
MES = blog.MES
DIA = ('lunes martes miércoles jueves viernes sábado domingo'.split(), 'dilluns dimarts dimecres dijous divendres dissabte diumenge'.split(),
       'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split())
ACSS = ('.agl{list-style:none;padding:0;margin:10px 0}.agl li{margin:0}.agi{display:grid;grid-template-columns:110px 1fr;gap:16px;align-items:center;background:#fff;border:1px solid #eadfcd;border-radius:14px;padding:12px;margin:10px 0}'
        '.agi img{width:110px;height:80px;object-fit:cover;border-radius:10px;background:#eef3ef}.agi b{display:block;font-size:18px}.agi small{color:#4a5a63}.agi .w{color:#136563;font-weight:700;font-size:13px;letter-spacing:.5px;text-transform:uppercase}'
        '.agm{margin:28px 0 4px}.chips span{display:inline-block;background:#e8f2ef;color:#136563;border-radius:999px;padding:3px 10px;font-size:13px;font-weight:700;margin:0 6px 6px 0}'
        '.evf .box{background:#fff;border:1px solid #eadfcd;border-radius:16px;padding:16px 20px;margin:18px 0}.evf .box p{margin:6px 0}.evf img.phero{display:block;width:100%;max-height:460px;object-fit:cover;border-radius:16px;margin:14px 0}'
        '.evf .past{background:#fbe9e2;color:#a43f1a;border-radius:10px;padding:8px 12px;font-weight:700}.evf .src a{display:block;word-break:break-all;margin:4px 0}.orig{font-size:13px;color:#6a7a83}'
        '@media(max-width:560px){.agi{grid-template-columns:80px 1fr}.agi img{width:80px;height:64px}}')
def d3(iso):
    d = datetime.date.fromisoformat(iso)
    return tr(f'{DIA[0][d.weekday()]} {d.day} de {MES[0][d.month-1]}', f'{DIA[1][d.weekday()]} {d.day} de {MES[1][d.month-1]}', f'{DIA[2][d.weekday()]} {d.day} {MES[2][d.month-1]}')
def when(e):
    if e['start'] == e['end']: return d3(e['start'])
    a = d3(e['start']).split('|'); b = d3(e['end']).split('|')
    return tr(f'Del {a[0]} al {b[0]}', f'Del {a[1]} al {b[1]}', f'{a[2]} to {b[2]}')
def cats(e):
    return ''.join(f'<span data-t="{tr(*CAT[c])}"></span>' if c in CAT else f'<span>{E(c.replace("-", " ").capitalize())}</span>' for c in e['cats'])
def url(e): return f'/{e["town"]}/agenda/{e["slug"]}/'
def item(e, show_town=False):
    tn = T.get(e['town'], {}).get('name', e['town'])
    img = f'<img src="{E(e["img"])}" alt="" loading="lazy" onerror="this.style.visibility=\'hidden\'">' if e['img'] else '<img alt="">'
    return (f'<li><a class="agi" href="{url(e)}">{img}<span><span class="w" data-t="{when(e)}"></span><b>{E(e["title"])}</b>'
            f'<small>{E(e["sub"]) + " · " if e["sub"] else ""}{E(e["place"])}{" · " + E(tn) if show_town else ""}</small></span></a></li>')
def listing(evs, show_town=False):
    out, cur = [], None
    for e in evs:
        m = e['start'][:7] if e['start'] >= TODAY else TODAY[:7]
        if m != cur:
            if cur: out.append('</ul>')
            out.append(f'<h2 class="agm" data-t="{blog.month(m + "-01")}"></h2><ul class="agl">'); cur = m
        out.append(item(e, show_town))
    if cur: out.append('</ul>')
    return ''.join(out)
SW = "<script>self.onlang=()=>document.querySelectorAll('.lg').forEach(d=>d.hidden=+d.dataset.l!==l)</script>"
def page(title, desc, canon, body, img=''):
    return blog.shell(title, desc, canon, body, img).replace('</style>', ACSS + '</style>', 1)

def ficha(e):
    tn = T.get(e['town'], {}).get('name', e['town'])
    past = e['end'] < TODAY
    src = ''.join(f'<a href="{E(l)}" rel="noopener" target="_blank">{E(l)}</a>' for l in e['links'])
    tickets = f'<p><a class="pill" href="{E(e["tickets"])}" rel="noopener" target="_blank" data-t="Entradas →|Entrades →|Tickets →"></a></p>' if e['tickets'] and not past else ''
    maps = f'https://www.google.com/maps/search/?api=1&query={e["lat"]},{e["lon"]}' if e.get('lat') and e.get('lon') else ''
    ld = {'@context': 'https://schema.org', '@type': 'Event', 'name': e['title'], 'startDate': e['start'], 'endDate': e['end'],
          'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'eventStatus': 'https://schema.org/EventScheduled',
          'location': {'@type': 'Place', 'name': e['place'] or tn, 'address': {'@type': 'PostalAddress', 'streetAddress': e['addr'], 'postalCode': e['cp'], 'addressLocality': tn, 'addressRegion': 'Barcelona', 'addressCountry': 'ES'}},
          'description': e['desc'][:500], 'url': 'https://maresme.si' + url(e)}
    if e['img']: ld['image'] = [e['img']]
    if e['free']: ld['isAccessibleForFree'] = True
    body = f'''<article class="wrap fic post evf"><nav class="crumbs"><a href="/">Maresme</a> / <a href="/agenda/">Agenda</a> / <a href="/{e["town"]}/agenda/">{E(tn)}</a></nav>
<div class="tag" data-t="{when(e)}"></div><h1>{E(e["title"])}</h1>{f'<p class="lead">{E(e["sub"])}</p>' if e["sub"] else ''}
{f'<p class="past" data-t="Este acto ya se ha celebrado.|Aquest acte ja s’ha celebrat.|This event has already taken place."></p>' if past else ''}
<div class="chips">{cats(e)}</div>
{f'<img class="phero" src="{E(e["img"])}" alt="{E(e["title"])}" onerror="this.remove()">' if e["img"] else ''}
<div class="box"><p><b data-t="Cuándo|Quan|When"></b>: <span data-t="{when(e)}"></span>{" · " + E(e["horari"]) if e["horari"] else ""}</p>
<p><b data-t="Dónde|On|Where"></b>: {E(e["place"])}{", " + E(e["addr"]) if e["addr"] else ""}{", " + E(tn)}{f' · <a href="{maps}" rel="noopener" target="_blank" data-t="Ver en el mapa|Veure al mapa|View map"></a>' if maps else ''}</p>
<p><b data-t="Precio|Preu|Price"></b>: {f'<span data-t="Gratuito|Gratuït|Free"></span>' if e["free"] else ''}{(" · " if e["free"] and e["entrades"] else "") + E(e["entrades"]) if e["entrades"] else ("" if e["free"] else "—")}</p>
{f'<p><b data-t="Contacto|Contacte|Contact"></b>: {E(e["tel"])}{" · " if e["tel"] and e["email"] else ""}{E(e["email"])}</p>' if e["tel"] or e["email"] else ''}</div>
{tickets}
<h2 data-t="De qué trata|De què va|What it is about"></h2>
<p>{E(e["desc"])}</p><p class="orig" data-t="{tr("Texto original en catalán de la Agenda cultural de Catalunya.","Text original de l’Agenda cultural de Catalunya.","Original text in Catalan from the Catalonia cultural agenda.")}"></p>
{f'<h2 data-t="Más información en otras webs|Més informació en altres webs|More information elsewhere"></h2><div class="src">{src}</div>' if src else ''}
<p class="orig"><span data-t="Fuente|Font|Source"></span>: <a href="https://agenda.cultura.gencat.cat/" rel="noopener" target="_blank">Agenda cultural de Catalunya</a> · <span data-t="Datos abiertos de la Generalitat de Catalunya|Dades obertes de la Generalitat de Catalunya|Open data from the Government of Catalonia"></span></p>
<p><a class="pill" href="/{e["town"]}/agenda/" data-t="{tr("Toda la agenda de "+tn+" →","Tota l’agenda de "+tn+" →","Everything on in "+tn+" →")}"></a> <a class="pill" href="/{e["town"]}/" data-t="{tr("Guía de "+tn,"Guia de "+tn,"Guide to "+tn)}"></a></p>
</article><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>'''
    return page(f'{e["title"]} · {tn} · Agenda del Maresme', (e['desc'] or e['title'])[:155], url(e), body)

def build():
    up = {k: [e for e in v if e['end'] >= TODAY] for k, v in AG['events'].items()}
    allup = sorted((e for v in up.values() for e in v), key=lambda e: (max(e['start'], TODAY), e['start'], e['title']))
    for e in list(ARCH.values()):
        if e['town'] not in T: continue
        os.makedirs(f'{ROOT}{url(e)}', exist_ok=True)
        open(f'{ROOT}{url(e)}index.html', 'w').write(ficha(e))
    upd = AG.get('updated', TODAY)
    note = f'<p class="orig"><span data-t="Actualizada el|Actualitzada el|Updated on"></span> <span data-t="{d3(upd)}"></span> · <span data-t="Se actualiza cada semana|S’actualitza cada setmana|Updated weekly"></span> · <span data-t="Fuente|Font|Source"></span>: <a href="https://agenda.cultura.gencat.cat/" rel="noopener" target="_blank">Agenda cultural de Catalunya</a></p>'
    for s, t in T.items():
        evs = sorted(up.get(s, []), key=lambda e: (max(e['start'], TODAY), e['title']))
        lst = listing(evs) if evs else f'<p data-t="{tr("No hay actos publicados en la Agenda cultural de Catalunya para las próximas semanas. Consulta también la web del ayuntamiento.","No hi ha actes publicats a l’Agenda cultural de Catalunya per a les properes setmanes. Consulta també el web de l’ajuntament.","No events listed in the Catalonia cultural agenda for the coming weeks. Check the town council website too.")}"></p>'
        body = f'''<section class="wrap fic"><nav class="crumbs"><a href="/">Maresme</a> / <a href="/agenda/">Agenda</a> / {E(t["name"])}</nav><div class="tag" data-t="Agenda|Agenda|What’s on"></div>
<h1 data-t="{tr("Agenda de "+t["name"],"Agenda de "+t["name"],"What’s on in "+t["name"])}"></h1>
<p class="lead" data-t="{tr(f"Actos, conciertos, teatro y fiestas en {t['name']} en las próximas semanas, por orden de fecha.",f"Actes, concerts, teatre i festes a {t['name']} les properes setmanes, per ordre de data.",f"Events, concerts, theatre and festivals in {t['name']} over the coming weeks, by date.")}"></p>{note}
{lst}<p><a class="pill" href="/{s}/" data-t="{tr("Guía de "+t["name"]+" →","Guia de "+t["name"]+" →","Guide to "+t["name"]+" →")}"></a> <a class="pill" href="/agenda/" data-t="Agenda de todo el Maresme|Agenda de tot el Maresme|All Maresme events"></a></p></section>'''
        os.makedirs(f'{ROOT}/{s}/agenda', exist_ok=True)
        open(f'{ROOT}/{s}/agenda/index.html', 'w').write(page(f'Agenda de {t["name"]}: actos y eventos · Maresme Sí', f'Qué hacer en {t["name"]} (Maresme): actos, conciertos, teatro y fiestas de las próximas semanas.', f'/{s}/agenda/', body))
    body = f'''<section class="wrap fic"><nav class="crumbs"><a href="/">Maresme</a> / Agenda</nav><div class="tag" data-t="Agenda|Agenda|What’s on"></div>
<h1 data-t="Agenda del Maresme|Agenda del Maresme|What’s on in the Maresme"></h1>
<p class="lead" data-t="{tr("Todos los actos de los 30 municipios del Maresme en las próximas semanas, por orden de fecha. Cada acto tiene su ficha con horario, precio, lugar y enlaces.","Tots els actes dels 30 municipis del Maresme les properes setmanes, per ordre de data. Cada acte té la seva fitxa amb horari, preu, lloc i enllaços.","Every event in the 30 Maresme towns over the coming weeks, by date. Each one has its own page with times, price, venue and links.")}"></p>{note}
{listing(allup, True)}
<h2 data-t="Agenda por municipio|Agenda per municipi|Events by town"></h2><p>{" · ".join(f'<a href="/{s}/agenda/">{E(t["name"])}</a>' for s, t in sorted(T.items(), key=lambda x: x[0]))}</p></section>'''
    os.makedirs(f'{ROOT}/agenda', exist_ok=True)
    open(f'{ROOT}/agenda/index.html', 'w').write(page('Agenda del Maresme: actos y eventos de los 30 municipios · Maresme Sí', 'Qué hacer en el Maresme: actos, conciertos, teatro, exposiciones y fiestas de los 30 municipios, por orden de fecha.', '/agenda/', body))
    print('agenda', len(allup), 'próximos ·', len(ARCH), 'fichas')
if __name__ == '__main__': build()
