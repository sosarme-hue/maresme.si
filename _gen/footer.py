# Pie de página común de maresme.si (mismo modelo que las otras guías: guía, otras guías, legal).
# Uso en las plantillas: {FO} <nota propia de la página> {FC}
import html, json, glob, os
_G=os.path.dirname(os.path.abspath(__file__))
TOWNS=sorted(((os.path.basename(f)[:-5], json.load(open(f))['name']) for f in glob.glob(_G+'/towns/*.json') if not f.endswith('.img.json')), key=lambda x: __import__('unicodedata').normalize('NFD',x[1]).encode('ascii','ignore').decode().lower().replace('l\'','').replace('el ',''))
E = html.escape
def tr(es, ca, en): return E(f'{es}|{ca}|{en}', quote=True)
GUIAS = [('cambrils.si', 'Cambrils'), ('salou.si', 'Salou'), ('sitges.si', 'Sitges'), ('garraf.si', 'Garraf'),
         ('vilanova.si', 'Vilanova i la Geltrú'), ('castelldefels.si', 'Castelldefels'), ('santcugat.si', 'Sant Cugat del Vallès'),
         ('calafell.si', 'Calafell'), ('vilafranca.si', 'Vilafranca del Penedès'), ('santperederibes.si', 'Sant Pere de Ribes'),
         ('cadaques.si', 'Cadaqués'), ('eivissa.si', 'Eivissa')]
CSS = ('<style>.mfoot{background:#10303d;color:#d7e3e6;margin-top:56px;padding:44px 0 18px;font-size:15px}.mfoot a{color:#fff;text-decoration:none}.mfoot a:hover{text-decoration:underline}'
       '.mfoot .fcols{display:grid;grid-template-columns:1.4fr 1fr 1.4fr 1fr;gap:28px}.mfoot h2{font:700 12px system-ui;letter-spacing:1.5px;text-transform:uppercase;color:#ff9a69;margin:0 0 12px}'
       '.mfoot ul{list-style:none;margin:0;padding:0}.mfoot li{margin:6px 0}.mfoot .og ul{columns:2;column-gap:18px}.mfoot .fname{font:400 26px Georgia,serif;color:#fff}.mfoot .fname b{color:#ff8045;font-weight:400}'
       '.mfoot .about p{margin:10px 0;line-height:1.55}.mfoot .fbar{border-top:1px solid #2a4d5a;margin-top:30px;padding-top:16px;display:flex;flex-wrap:wrap;gap:8px 22px;font-size:13px;color:#a9bfc5}'
       '.mfoot .fbar small{flex-basis:100%;font-size:13px}.mfoot .fbar a{color:#d7e3e6;text-decoration:underline}.mfoot .gl{display:inline-block;margin-top:10px;background:#ff8045;color:#0b1020!important;border-radius:999px;padding:6px 12px;font-weight:700}'
       '.mfoot .ftowns{margin-top:28px}.mfoot .ftowns p{margin:0;line-height:1.9;color:#7f9aa2}'
       '@media(max-width:900px){.mfoot .fcols{grid-template-columns:1fr 1fr}}@media(max-width:560px){.mfoot .fcols{grid-template-columns:1fr}}</style>')
def li(href, t, ext=False):
    r = ' rel="noopener"' if ext else ''
    return f'<li><a href="{href}"{r} data-t="{t}"></a></li>'
FO = (CSS + '<footer class="mfoot"><div class="wrap fcols">'
      '<div class="about"><div class="fname">Maresme <b>Sí</b></div>'
      f'<p data-t="{tr("Guía independiente de los 30 municipios del Maresme. No es una web oficial: la información turística oficial está en turismemaresme.cat y en la web de cada ayuntamiento.","Guia independent dels 30 municipis del Maresme. No és un web oficial: la informació turística oficial és a turismemaresme.cat i al web de cada ajuntament.","Independent guide to the 30 towns of the Maresme. Not an official site: official tourist information is at turismemaresme.cat and on each town council website.")}"></p></div>'
      f'<div class="fc"><h2 data-t="La guía|La guia|The guide"></h2><ul>'
      + li('/#towns', 'Los 30 municipios|Els 30 municipis|All 30 towns') + li('/escapadas/', 'Escapadas|Escapades|Day trips') + li('/agenda/', 'Agenda del Maresme|Agenda del Maresme|What’s on') + li('/blog/', 'Blog|Blog|Blog')
      + li('/mataro/directorio/', 'Directorio de Mataró|Directori de Mataró|Mataró directory') + li('/anade-tu-negocio/', 'Añade tu negocio|Afegeix el teu negoci|Add your business')
      + li('https://guias.ai/?origen=maresme.si', 'Guias.ai · Para empresas|Guias.ai · Per a empreses|Guias.ai · For businesses', True) + '</ul></div>'
      f'<div class="fc og"><h2 data-t="Otras guías|Altres guies|Other guides"></h2><ul>'
      + ''.join(f'<li><a href="https://{d}/?origen=maresme.si" rel="noopener">{E(n)}</a></li>' for d, n in GUIAS)
      + f'</ul><a class="gl" href="https://guias.ai/?origen=maresme.si" rel="noopener" data-t="{tr("Todas las guías en Guias.ai →","Totes les guies a Guias.ai →","All guides on Guias.ai →")}"></a></div>'
      f'<div class="fc"><h2>Legal</h2><ul>'
      + li('/aviso-legal/', 'Aviso legal|Avís legal|Legal notice') + li('/privacidad/', 'Privacidad|Privacitat|Privacy') + li('/cookies/', 'Cookies|Galetes|Cookies')
      + li('/creditos-de-las-fotos/', 'Créditos de las fotos|Crèdits de les fotos|Photo credits') + '</ul></div>'
      '</div><div class="wrap ftowns"><h2 data-t="Los 30 municipios del Maresme|Els 30 municipis del Maresme|The 30 towns of the Maresme"></h2><p>'
      + ' · '.join(f'<a href="/{s}/">{E(n)}</a>' for s, n in TOWNS) + '</p></div><div class="wrap fbar">')
FC = (f'<span>© 2026 Alejandro Rosàs · <span data-t="{tr("Textos bajo licencia","Textos sota llicència","Text licensed under")}"></span> <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license noopener">CC BY-NC 4.0</a>'
      f' · <span data-t="{tr("Fotos de Wikimedia Commons con la licencia de sus autores","Fotos de Wikimedia Commons amb la llicència dels seus autors","Photos from Wikimedia Commons under their authors’ licences")}"></span></span>'
      f'<span>Maresme.si © 2026 — <span data-t="{tr("Creado y administrado por","Creat i administrat per","Created and run by")}"></span> Alejandro Rosás Navarro</span></div></footer>')
