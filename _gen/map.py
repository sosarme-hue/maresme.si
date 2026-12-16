# Mapa ilustrado de la portada de penedes.si (mismo modelo que maresme.si): genera _gen/map.svg
# Uso: python3 _gen/map.py   (luego python3 _gen/portada.py lo inserta en index.html)
import json, math, unicodedata, re, os, random
GEN = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f'{GEN}/data/towns.json'))
def slug(n):
    s = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower().replace("'", '-')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
W, H = 1600, 900
K = 2350; C = math.cos(math.radians(41.33)); LON0 = 1.10; LAT0 = 41.505
def P(lon, lat): return ((lon - LON0) * C * K + 40, (LAT0 - lat) * K + 40)

coastpts = [(1.10, 41.105), (1.25, 41.115), (1.36, 41.138), (1.40, 41.145), (1.43, 41.153), (1.46, 41.163), (1.50, 41.172), (1.525, 41.175),
            (1.545, 41.178), (1.57, 41.184), (1.605, 41.188), (1.635, 41.192), (1.672, 41.198), (1.725, 41.207), (1.765, 41.220), (1.81, 41.231),
            (1.84, 41.236), (1.88, 41.243), (1.92, 41.255), (1.98, 41.265), (2.05, 41.28), (2.12, 41.31)]
cp = [P(*q) for q in coastpts]
def path(pts): return 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)
d = path(cp)
sea = d + f' L{W+60},{cp[-1][1]:.0f} L{W+60},{H+60} L{cp[0][0]-60:.0f},{H+60} Z'

# relieve: Garraf, Ordal, Montmell, Montserrat al fondo
random.seed(11)
def peak(x, y, sz, c1='#9cc58f', c2='#7aa96f'):
    return (f'<path d="M{x-sz:.0f},{y:.0f} L{x:.0f},{y-sz*1.05:.0f} L{x+sz:.0f},{y:.0f} Z" fill="{c1}"/>'
            f'<path d="M{x:.0f},{y-sz*1.05:.0f} L{x+sz:.0f},{y:.0f} L{x+sz*0.15:.0f},{y:.0f} Z" fill="{c2}"/>')
mts = []
def range_(lon0, lon1, lat0, lat1, n, sz, c1='#9cc58f', c2='#7aa96f'):
    for _ in range(n):
        x, y = P(random.uniform(lon0, lon1), random.uniform(lat0, lat1))
        mts.append((y, peak(x, y, random.uniform(*sz), c1, c2)))
range_(1.80, 1.98, 41.262, 41.330, 26, (22, 38), '#b9c79a', '#97a97a')   # Massís del Garraf
range_(1.86, 1.99, 41.385, 41.43, 12, (22, 34))                           # Serra d'Ordal
range_(1.46, 1.56, 41.31, 41.355, 10, (20, 30))                           # el Montmell
range_(1.10, 1.40, 41.36, 41.50, 22, (24, 40))                            # serres del Camp
mts.sort(); mountains = ''.join(m for _, m in mts)
mx, my = P(1.83, 41.512)
montserrat = (f'<g opacity=".8"><path d="M{mx-150:.0f},{my+30:.0f} Q{mx-140:.0f},{my-10:.0f} {mx-118:.0f},{my-14:.0f} Q{mx-110:.0f},{my-44:.0f} {mx-92:.0f},{my-40:.0f} '
              f'Q{mx-84:.0f},{my-70:.0f} {mx-66:.0f},{my-60:.0f} Q{mx-56:.0f},{my-92:.0f} {mx-38:.0f},{my-78:.0f} Q{mx-28:.0f},{my-104:.0f} {mx-10:.0f},{my-86:.0f} '
              f'Q{mx+4:.0f},{my-110:.0f} {mx+22:.0f},{my-84:.0f} Q{mx+36:.0f},{my-98:.0f} {mx+48:.0f},{my-70:.0f} Q{mx+64:.0f},{my-80:.0f} {mx+74:.0f},{my-50:.0f} '
              f'Q{mx+92:.0f},{my-54:.0f} {mx+100:.0f},{my-24:.0f} Q{mx+130:.0f},{my-20:.0f} {mx+150:.0f},{my+30:.0f} Z" fill="#c9a6a0"/>'
              f'<path d="M{mx-66:.0f},{my-60:.0f} v50 M{mx-38:.0f},{my-78:.0f} v60 M{mx-10:.0f},{my-86:.0f} v70 M{mx+22:.0f},{my-84:.0f} v66 M{mx+48:.0f},{my-70:.0f} v56" stroke="#b38a85" stroke-width="3"/></g>')

# viñedos: parcelas de hileras
vines = []
random.seed(3)
for _ in range(95):
    lon, lat = random.uniform(1.42, 1.88), random.uniform(41.24, 41.47)
    if 1.80 < lon and lat < 41.33: continue   # Garraf
    x, y = P(lon, lat)
    if x < 720 and y < 300: continue          # recuadro
    ang = random.choice((-18, -8, 8, 18)); w = random.uniform(40, 70); n = random.randint(4, 6)
    col = random.choice(('#7fae5f', '#8fbb67', '#6f9e55', '#a5b65e'))
    rows = ''.join(f'<path d="M0,{i*7} h{w:.0f}" stroke="{col}" stroke-width="3.2" stroke-linecap="round" stroke-dasharray="1 6"/>' for i in range(n))
    vines.append(f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang})" opacity=".85"><rect x="-6" y="-6" width="{w+12:.0f}" height="{n*7+5}" rx="6" fill="#e4dcae" opacity=".55"/>{rows}</g>')
vines = ''.join(vines)

# ríos
def river(pts): return f'<path d="{path([P(*q) for q in pts])}" stroke="#6cc0d4" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>'
rivers = river([(1.635, 41.43), (1.645, 41.39), (1.655, 41.35), (1.66, 41.30), (1.668, 41.25), (1.675, 41.20)]) + \
         river([(1.70, 41.48), (1.76, 41.45), (1.80, 41.43), (1.86, 41.44), (1.93, 41.47), (1.99, 41.48)])

# iconos de algunos municipios
ICON = {'Vilafranca del Penedès': 'casteller', "Sant Sadurní d'Anoia": 'cava', 'Subirats': 'castle', 'Olèrdola': 'castle', 'Sant Martí Sarroca': 'castle',
        'Calafell': 'castle', 'Cunit': 'umbrella', 'el Vendrell': 'cello', "l'Arboç": 'tower', 'Gelida': 'castle', 'Mediona': 'castle',
        'Torrelavit': 'vine', 'Font-rubí': 'vine', 'Santa Margarida i els Monjos': 'church', 'Castellet i la Gornal': 'castle',
        'Avinyonet del Penedès': 'vine', 'Banyeres del Penedès': 'tower', 'Santa Oliva': 'church', 'Pacs del Penedès': 'vine', 'el Montmell': 'tree'}
def icon(kind):
    if kind == 'church': return '<rect x="-7" y="-10" width="14" height="14" fill="#f3d7b4" stroke="#8a5a3c"/><rect x="-3" y="-24" width="6" height="14" fill="#f3d7b4" stroke="#8a5a3c"/><path d="M-4 -24 L0 -31 L4 -24Z" fill="#a33348"/>'
    if kind == 'tower': return '<path d="M-5 4 L-4 -22 L4 -22 L5 4Z" fill="#f3d7b4" stroke="#8a5a3c"/><path d="M-5 -22 L0 -30 L5 -22Z" fill="#a33348"/>'
    if kind == 'castle': return '<path d="M-10 4 V-12 h4 v4 h4 v-4 h4 v4 h4 v-4 h4 V4Z" fill="#e8d2ad" stroke="#8a5a3c"/>'
    if kind == 'vine': return '<circle cx="-3" cy="-6" r="4" fill="#7b3f73"/><circle cx="3" cy="-6" r="4" fill="#7b3f73"/><circle cx="0" cy="0" r="4" fill="#7b3f73"/><path d="M0 -10 q2 -6 7 -7" stroke="#4d8a3e" stroke-width="2" fill="none"/>'
    if kind == 'cava': return '<path d="M-3 -24 h6 v6 q5 3 5 10 v12 h-16 v-12 q0 -7 5 -10Z" fill="#2f5a3a"/><rect x="-3" y="-27" width="6" height="4" fill="#e3b340"/><rect x="-8" y="-6" width="16" height="6" fill="#f6ecd4"/>'
    if kind == 'casteller': return ''.join(f'<circle cx="{cx}" cy="{cy}" r="3.6" fill="#a33348"/>' for cx, cy in ((-8, 0), (0, 0), (8, 0), (-4, -8), (4, -8), (0, -16))) + '<circle cx="0" cy="-23" r="3" fill="#a33348"/>'
    if kind == 'cello': return '<path d="M0 -26 v28" stroke="#5a3a1c" stroke-width="2"/><path d="M0 -14 q-9 2 -7 9 q-4 5 0 11 q7 5 14 0 q4 -6 0 -11 q2 -7 -7 -9Z" fill="#b8622a" stroke="#5a3a1c"/>'
    if kind == 'umbrella': return '<path d="M-10 -6 Q0 -18 10 -6Z" fill="#ff8045"/><line x1="0" y1="-6" x2="0" y2="6" stroke="#8a5a3c" stroke-width="1.6"/>'
    if kind == 'tree': return '<circle r="8" cy="-8" fill="#5fa86b"/><rect x="-1.5" y="-2" width="3" height="6" fill="#8a5a3c"/>'
    return ''

# etiquetas sin solapes (colocación voraz)
placed = []
EXT = {}  # enlaces externos en el mapa (ninguno: los municipios con guía propia tienen ficha corta)
def free(r):
    x0, y0, x1, y1 = r
    if x0 < 6 or x1 > W - 6 or y0 < 6 or y1 > H - 6: return False
    if x0 < 720 and y0 < 300: return False
    return all(x1 < a or x0 > c or y1 < b or y0 > dd for a, b, c, dd in placed)
pts = {t['name']: P(t['lon'], t['lat']) for t in T}
for x, y in pts.values(): placed.append((x - 7, y - 7, x + 7, y + 7))
marks = []; icons = []
order = sorted(T, key=lambda t: (t['name'] not in ('la Granada','les Cabanyes','Pacs del Penedès'), -len(t['name'])))
for t in order:
    x, y = pts[t['name']]; nm = t['name'][0].upper() + t['name'][1:] if t['name'].startswith(('el ', 'la ', 'les ')) else t['name']
    w = len(nm) * 7.3 + 18; ok = None
    for dx, dy in [(0, -24), (0, 26), (w/2 + 12, 0), (-w/2 - 12, 0)] + [(sx*(w/2 + a), b) for a, b in ((14, -22), (14, 22), (30, -44), (30, 44), (40, 0), (60, -30), (60, 30)) for sx in (1, -1)] + [(0, -46), (0, 48), (0, -68), (0, 70), (0, -90), (0, 92), (0, -115), (0, 118)] + [(sx*(w/2 + a), b) for a, b in ((80, -60), (80, 60), (110, 0), (100, -90), (100, 90)) for sx in (1, -1)] + [ (w/2 + 12, 0), (-w/2 - 12, 0), (0, -46), (0, 48), (w/2 + 14, -22), (-w/2 - 14, -22), (w/2 + 14, 22), (-w/2 - 14, 22), (0, -68), (0, 70), (w/2 + 30, -44), (-w/2 - 30, -44), (w/2 + 30, 44), (-w/2 - 30, 44)][:0]:
        lx, ly = x + dx, y + dy; r = (lx - w/2 - 2, ly - 13, lx + w/2 + 2, ly + 12)
        if free(r): ok = (lx, ly, r); break
    if not ok:
        lx, ly = x, y - 24; ok = (lx, ly, (lx - w/2, ly - 12, lx + w/2, ly + 11)); print('solape', t['name'])
    lx, ly, r = ok; placed.append(r)
    href = EXT.get(t['name'], f'/{slug(t["name"])}/')
    marks.append(f'<a href="{href}" class="mk"><line x1="{x:.0f}" y1="{y:.0f}" x2="{lx:.0f}" y2="{ly:.0f}" stroke="#43243b" stroke-width="1" opacity=".5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="5.5" fill="#43243b" stroke="#fff" stroke-width="2"/>'
                 f'<rect x="{lx-w/2:.0f}" y="{ly-12:.0f}" width="{w:.0f}" height="22" rx="11" fill="#fffdf7" stroke="#e7d9c2"/><text x="{lx:.0f}" y="{ly+4:.0f}" text-anchor="middle">{nm}</text></a>')
for t in T:
    k = ICON.get(t['name'])
    if not k: continue
    x, y = pts[t['name']]
    for dx, dy in ((26, -4), (-26, -4), (0, -30), (0, 34), (30, 18), (-30, 18)):
        r = (x + dx - 16, y + dy - 34, x + dx + 16, y + dy + 8)
        if free(r): placed.append(r); icons.append(f'<g transform="translate({x+dx:.0f},{y+dy:.0f}) scale(1.35)">{icon(k)}</g>'); break

waves = ''.join(f'<path d="M{x},{y} q8 -6 16 0 t16 0" stroke="#fff" stroke-width="2" fill="none" opacity=".45" stroke-linecap="round"/>' for x, y in [(420, 860), (640, 840), (900, 860), (1100, 830), (1300, 800), (1480, 760), (760, 880), (1220, 870), (520, 800), (1400, 860)])
boats = ''.join(f'<g transform="translate({x},{y})"><path d="M-14 0 L14 0 L9 7 L-9 7 Z" fill="#fff"/><path d="M0 -26 L0 0 L13 -2 Z" fill="#ff8045"/><path d="M0 -22 L0 -2 L-10 -3 Z" fill="#fffdf7"/></g>' for x, y in [(700, 880), (900, 840), (1380, 830), (460, 880)])
def lab(lon, lat, txt, cls='rg'): x, y = P(lon, lat); return f'<text x="{x:.0f}" y="{y:.0f}" class="{cls}" text-anchor="middle">{txt}</text>'
labels = lab(1.86, 41.268, 'Massís del Garraf') + lab(1.93, 41.375, "Serra d'Ordal") + lab(1.83, 41.505, 'Montserrat', 'rg sm') + \
         lab(1.47, 41.445, 'Alt Penedès', 'cm') + lab(1.36, 41.255, 'Baix Penedès', 'cm')
inner = open(f'{GEN}/hero_inner.txt').read(); vb = open(f'{GEN}/hero_vb.txt').read()
inset = f'''<defs><linearGradient id="fx" x1="0" x2="1"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><linearGradient id="fy" x1="0" y1="0" x2="0" y2="1"><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="mk1"><rect width="720" height="300" fill="url(#fx)"/></mask><mask id="mk2"><rect width="720" height="300" fill="url(#fy)"/></mask></defs>
<g mask="url(#mk1)"><g mask="url(#mk2)"><svg x="0" y="0" width="720" height="300" viewBox="{vb}" preserveAspectRatio="xMaxYMax slice">{inner}</svg></g></g>
<text x="44" y="78" font-family="Georgia,serif" font-size="46" fill="#43243b">Penedès <tspan fill="#a33348">Sí</tspan></text><text x="47" y="108" font-size="14" font-weight="700" letter-spacing="2.5" fill="#136563">ALT PENEDÈS · BAIX PENEDÈS</text>'''
svg = f'''<svg class="mapa" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Mapa del Penedès con sus 41 municipios" font-family="system-ui,sans-serif">
<defs><linearGradient id="sea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fd3d6"/><stop offset="1" stop-color="#3fa5b5"/></linearGradient>
<linearGradient id="land" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#f6ecd4"/><stop offset="1" stop-color="#efe2c2"/></linearGradient>
<style>.rg{{paint-order:stroke;stroke:#f3ead0;stroke-width:5px;font:italic 600 22px Georgia,serif;fill:#5d6b3a;opacity:.8;letter-spacing:1px}}.rg.sm{{font-size:18px;fill:#8a5a55}}.cm{{font:700 15px system-ui;letter-spacing:4px;text-transform:uppercase;fill:#a33348;opacity:.55;paint-order:stroke;stroke:#f6ecd4;stroke-width:5px}}.mk text{{pointer-events:none}}.mk:hover rect{{fill:#f2c9cf}}</style></defs>
<rect width="{W}" height="{H}" fill="url(#land)"/>
{montserrat}
{vines}
{mountains}
{rivers}
<path d="{sea}" fill="url(#sea)"/>
<path d="{d}" fill="none" stroke="#f3e3bd" stroke-width="12" opacity=".9" stroke-linejoin="round" transform="translate(0,-5)"/>
<path d="{d}" fill="none" stroke="#fff" stroke-width="5" opacity=".7" stroke-linejoin="round"/>
{waves}
{inset}
{labels}
{boats}
{''.join(icons)}
<text x="1010" y="880" font-family="Georgia,serif" font-style="italic" font-size="38" fill="#ffffff" opacity=".85">Mar Mediterrània</text>
<g transform="translate(1530,690)" opacity=".75"><circle r="30" fill="none" stroke="#43243b"/><path d="M0 -36 L6 0 L0 36 L-6 0 Z" fill="#43243b"/><path d="M-36 0 L0 6 L36 0 L0 -6 Z" fill="#43243b" opacity=".5"/><text y="-42" text-anchor="middle" fill="#43243b" font-size="14">N</text></g>
<g font-size="13" font-weight="650" fill="#43243b">{''.join(marks)}</g>
</svg>'''
open(f'{GEN}/map.svg', 'w').write(svg)
print('ok', len(svg))
