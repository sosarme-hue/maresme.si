# Agenda semanal: actos de los próximos 60 días en la comarca del Maresme, desde la
# Agenda cultural de Catalunya (datos abiertos de la Generalitat, analisi.transparenciacatalunya.cat).
# Guarda data/agenda.json (próximos actos) y acumula data/agenda_archivo.json (todos los vistos,
# para que la ficha de un acto ya celebrado siga existiendo).
# Uso semanal: python3 _gen/fetch_agenda.py && python3 _gen/build.py && python3 _gen/agenda.py && python3 _gen/sitemap.py
import json, os, datetime, urllib.request, urllib.parse, re, html, unicodedata
GEN = os.path.dirname(os.path.abspath(__file__))
IMGBASE = 'https://agenda.cultura.gencat.cat'
today = datetime.date.today(); lim = today + datetime.timedelta(days=60)
w = f"comarca_i_municipi like '%/maresme/%' AND data_fi>='{today}' AND data_inici<='{lim}'"
u = 'https://analisi.transparenciacatalunya.cat/resource/rhpv-yr4f.json?$limit=2000&$where=' + urllib.parse.quote(w)
d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'MaresmeSi agenda (+https://maresme.si)'}), timeout=90))
if not d: raise SystemExit('sin datos: no toco agenda.json')

def slugify(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:60]
def clean(s): return re.sub(r'\s+', ' ', html.unescape(s or '')).strip()

ev = {}
for x in d:
    if x.get('permanent') == 'Sí': continue
    town = x.get('comarca_i_municipi', '').rsplit('/', 1)[-1]
    title = clean(x.get('denominaci'))
    desc = re.sub(r'\s*Darrera actualització:.*$', '', clean(x.get('descripcio')))
    links = []
    for href in re.findall(r'href="(https?://[^"]+)"', x.get('descripcio_html') or ''):
        href = html.unescape(href).split('#')[0]
        if href not in links: links.append(href)
    for k in ('url', 'linkbotoentrades'):
        v = (x.get(k) or '').strip()
        if v.startswith('http') and v not in links: links.append(v)
    imgs = [IMGBASE + p for p in (x.get('imatges') or '').split(',') if p.strip().startswith('/')]
    cats = [t.split('/')[-1] for k in ('tags_mbits', 'tags_categor_es') for t in (x.get(k) or '').split(',') if t]
    e = dict(id=x['codi'], slug=f"{slugify(title)}-{x['codi'][-5:]}", town=town, title=title, sub=clean(x.get('subt_tol')),
             start=x['data_inici'][:10], end=(x.get('data_fi') or x['data_inici'])[:10], desc=desc,
             horari=clean(x.get('horari')), entrades=clean(x.get('entrades')), free=x.get('gratuita') == 'Sí',
             tickets=(x.get('linkbotoentrades') or '').strip(), web=(x.get('url') or '').strip(), links=links,
             place=clean(x.get('espai')), addr=clean(x.get('adre_a')), cp=clean(x.get('codi_postal')),
             lat=x.get('latitud'), lon=x.get('longitud'), tel=clean(x.get('tel_fon')), email=clean(x.get('email')),
             img=imgs[0] if imgs else '', cats=list(dict.fromkeys(c for c in cats if c)))
    ev.setdefault(town, []).append(e)
for k in ev: ev[k].sort(key=lambda e: (e['start'], e['title']))
json.dump(dict(updated=today.isoformat(), events=ev), open(f'{GEN}/data/agenda.json', 'w'), ensure_ascii=False, indent=0)
arch_f = f'{GEN}/data/agenda_archivo.json'
arch = json.load(open(arch_f)) if os.path.exists(arch_f) else {}
for k, v in ev.items():
    for e in v: arch[e['id']] = e
json.dump(arch, open(arch_f, 'w'), ensure_ascii=False, indent=0)
print(len(d), 'actos;', {k: len(v) for k, v in ev.items()}, '· archivo:', len(arch))
