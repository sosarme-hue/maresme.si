# Versiones por idioma con URL propia: /  (es), /ca/ y /en/.
# Toma cada página en castellano generada, rellena en el HTML el texto de cada idioma (data-t="es|ca|en"),
# añade hreflang + canonical, reescribe los enlaces internos y fija el idioma por la URL.
# Es idempotente: se puede ejecutar tantas veces como haga falta (lo llaman build.py y blog.py al final).
import os, re, html
GEN = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(GEN)
LANGS = ('es', 'ca', 'en'); PRE = ('', '/ca', '/en')
SKIP = {'_gen', '.git', 'ca', 'en', 'img', 'node_modules'}
U = html.unescape

def pages():
    for d, ds, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        top = rel.split(os.sep)[0]
        if top in SKIP: ds[:] = []; continue
        if 'index.html' in fs:
            yield '/' if rel == '.' else '/' + rel.replace(os.sep, '/') + '/'

TXT = re.compile(r'(<(\w+)\b[^>]*?\sdata-t="([^"]*)"[^>]*>)([^<]*)(</\2>)')
PH = re.compile(r'(<input\b[^>]*?\sdata-p="([^"]*)")([^>]*>)')
LG = re.compile(r'<div class="lg" data-l="(\d)"( hidden)?>')
HREF = re.compile(r'href="(/[^"#?]*)([^"]*)"')
DESC = re.compile(r'<meta name="description" content="[^"]*">')
TITLE = re.compile(r'<title>[^<]*</title>')
CANON = re.compile(r'<link rel="canonical" href="[^"]*">')
ALTS = re.compile(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">')

def part(v, L):
    p = v.split('|')
    return p[L] if L < len(p) and p[L] else p[0]

def fill(h, L):
    h = TXT.sub(lambda m: m.group(1) + part(m.group(3), L) + m.group(5), h)
    h = PH.sub(lambda m: re.sub(r'\splaceholder="[^"]*"', '', m.group(1)) + f' placeholder="{part(m.group(2), L)}"' + m.group(3), h)
    h = LG.sub(lambda m: f'<div class="lg" data-l="{m.group(1)}"' + ('' if int(m.group(1)) == L else ' hidden') + '>', h)
    return h

def is_page(p):
    return os.path.exists(os.path.join(ROOT, p.strip('/'), 'index.html')) if p != '/' else True

def links(h, L):
    if not L: return h
    def r(m):
        p, rest = m.group(1), m.group(2)
        if p.startswith(('/ca/', '/en/')) or not (p.endswith('/') and is_page(p)): return m.group(0)
        return f'href="{PRE[L]}{p}{rest}"'
    return HREF.sub(r, h)

def cut(t, n=158):
    t = ' '.join(U(t).split())
    if len(t) <= n: return t
    s = t[:n].rsplit('. ', 1)[0]
    if len(s) < 60: s = t[:n - 1].rsplit(' ', 1)[0].rstrip(',;:')
    return s.rstrip('.') + '.'

def first(h, pat):
    m = re.search(pat, h, re.S)
    return re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else ''

def head(h, url, L, src):
    alts = ''.join(f'<link rel="alternate" hreflang="{LANGS[k]}" href="https://maresme.si{PRE[k]}{url}">' for k in range(3))
    alts += f'<link rel="alternate" hreflang="x-default" href="https://maresme.si{url}">'
    h = ALTS.sub('', h)
    canon = f'<link rel="canonical" href="https://maresme.si{PRE[L]}{url}">'
    h = CANON.sub(canon, h, 1) if CANON.search(h) else h.replace('</title>', '</title>' + canon, 1)
    h = h.replace(canon, canon + alts, 1)
    if L:
        h1 = first(h, r'<h1\b[^>]*>(.*?)</h1>')
        lead = first(h, r'<p class="lead"[^>]*>(.*?)</p>')
        if url == '/':
            h1 = ('', 'Maresme Sí · Guia dels 30 municipis del Maresme', 'Maresme Sí · Guide to the 30 towns of the Maresme')[L]
        tm = re.search(r'<title>(.+?) \(Maresme\): qué ver, dónde comer y dormir · Maresme Sí</title>', h)
        if tm:
            h1 = (None, f'{tm.group(1)} (Maresme): què veure, on menjar i dormir', f'{tm.group(1)} (Maresme): things to do, where to eat and stay')[L]
        if h1: h = TITLE.sub(lambda m: f'<title>{html.escape(U(h1))}{"" if "Maresme Sí" in h1 else " · Maresme Sí"}</title>', h, 1)
        if lead: h = DESC.sub(lambda m: f'<meta name="description" content="{html.escape(cut(lead), quote=True)}">', h, 1)
    h = re.sub(r'<html lang="[a-z]{2}"', f'<html lang="{LANGS[L]}"', h, count=1)
    return h

def script(h, url, L):
    alt = '[' + ','.join(f'"{PRE[k]}{url}"' for k in range(3)) + ']'
    # idioma fijado por la URL; los botones ES/CA/EN llevan a la versión de ese idioma
    h = h.replace("new URLSearchParams(location.search).get('lang')||localStorage.ml||'es'", f"'{LANGS[L]}'")
    h = re.sub(r"let l=Math\.max\(0,\['es','ca','en'\]\.indexOf\('[a-z]{2}'\)\)", f"let l=Math.max(0,['es','ca','en'].indexOf('{LANGS[L]}'))", h)
    h = h.replace("let l=0,f=0", f"let l={L},f=0")
    h = re.sub(r"let l=\d,f=0", f"let l={L},f=0", h)
    nav = "{const i=e.target.selectedIndex;if(i!==l){location.href=self.ALT[i]+location.search.replace(/[?&]lang=[a-z]+/,'')+location.hash}}"
    h = h.replace("document.getElementById('lang').onchange=e=>{l=e.target.selectedIndex;translate()}", "document.getElementById('lang').onchange=e=>" + nav)
    h = h.replace("$('#lang').onchange=e=>{l=e.target.selectedIndex;translate()}", "$('#lang').onchange=e=>" + nav)
    h = re.sub(r'<script>self\.ALT=\[[^\]]*\]</script>', '', h)
    h = h.replace('<script', f'<script>self.ALT={alt}</script><script', 1)
    # enlaces construidos en JS (portada y buscador)
    h = h.replace("location.href='/'+PAGES[data[i][0]]+'/?lang='+['es','ca','en'][l]", "location.href=['','/ca','/en'][l]+'/'+PAGES[data[i][0]]+'/'")
    h = h.replace("'/'+PAGES[n]+'/?lang='+['es','ca','en'][l]", "['','/ca','/en'][l]+'/'+PAGES[n]+'/'")
    h = h.replace("location.href='/buscar/?q='+encodeURIComponent(v)+'&lang='+['es','ca','en'][l]", "location.href=['','/ca','/en'][l]+'/buscar/?q='+encodeURIComponent(v)")
    return h

def build():
    n = 0
    for url in pages():
        src = os.path.join(ROOT, url.strip('/'), 'index.html') if url != '/' else os.path.join(ROOT, 'index.html')
        h0 = open(src, encoding='utf-8').read()
        for L in range(3):
            h = script(head(links(fill(h0, L), L), url, L, src), url, L)
            out = src if not L else os.path.join(ROOT, LANGS[L], url.strip('/'), 'index.html')
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w', encoding='utf-8').write(h)
            n += 1
    print('i18n:', n, 'páginas')
if __name__ == '__main__': build()
