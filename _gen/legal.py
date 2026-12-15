# Páginas legales de maresme.si (aviso legal, privacidad, cookies, créditos de las fotos), en ES/CA/EN.
import os, sys, json, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blog
E = html.escape
ROOT = blog.ROOT; GEN = blog.GEN
P = {
'aviso-legal': ({'es': 'Aviso legal', 'ca': 'Avís legal', 'en': 'Legal notice'}, {
 'es': ['Titular del sitio web maresme.si: Alejandro Rosás Navarro. Contacto: info@guias.ai.',
        'Maresme Sí es una guía informativa independiente, sin relación con el Consorci de Turisme del Maresme, con los ayuntamientos de la comarca ni con los negocios que aparecen en ella, salvo que se indique.',
        'Procuramos que la información sea correcta y esté actualizada, pero horarios, precios y fechas pueden cambiar. Confirma siempre los datos importantes con el negocio o la fuente oficial.',
        'Los textos están bajo licencia CC BY-NC 4.0. Las fotografías proceden de Wikimedia Commons y mantienen la licencia de sus autores, indicada junto a cada imagen y en la página de créditos.',
        'Los datos del directorio (nombre, dirección, teléfono, web y valoración) son públicos y proceden de Google Maps. Si tu negocio aparece y prefieres no estar, o algún dato no es correcto, escríbenos y lo retiraremos o corregiremos.'],
 'ca': ['Titular del lloc web maresme.si: Alejandro Rosás Navarro. Contacte: info@guias.ai.',
        'Maresme Sí és una guia informativa independent, sense relació amb el Consorci de Turisme del Maresme, amb els ajuntaments de la comarca ni amb els negocis que hi apareixen, llevat que s’indiqui.',
        'Procurem que la informació sigui correcta i estigui actualitzada, però horaris, preus i dates poden canviar. Confirma sempre les dades importants amb el negoci o la font oficial.',
        'Els textos estan sota llicència CC BY-NC 4.0. Les fotografies provenen de Wikimedia Commons i mantenen la llicència dels seus autors, indicada al costat de cada imatge i a la pàgina de crèdits.',
        'Les dades del directori (nom, adreça, telèfon, web i valoració) són públiques i provenen de Google Maps. Si el teu negoci hi apareix i prefereixes no ser-hi, o alguna dada no és correcta, escriu-nos i el retirarem o el corregirem.'],
 'en': ['Owner of the maresme.si website: Alejandro Rosás Navarro. Contact: info@guias.ai.',
        'Maresme Sí is an independent information guide, not affiliated with the Maresme Tourism Consortium, the local town councils or the businesses listed, unless stated.',
        'We try to keep information accurate and up to date, but opening hours, prices and dates can change. Always confirm important details with the business or the official source.',
        'Texts are licensed under CC BY-NC 4.0. Photos come from Wikimedia Commons and keep their authors’ licences, shown next to each image and on the credits page.',
        'Directory data (name, address, phone, website and rating) is public and comes from Google Maps. If your business is listed and you would rather not be, or something is wrong, write to us and we will remove or correct it.']}),
'privacidad': ({'es': 'Política de privacidad', 'ca': 'Política de privacitat', 'en': 'Privacy policy'}, {
 'es': ['Responsable: Alejandro Rosás Navarro, titular de maresme.si.',
        'Esta web no tiene formularios que guarden datos en el servidor. La página «Añade tu negocio» solo prepara un correo en tu propio programa de correo; tú decides si lo envías.',
        'Si nos escribes, usamos tus datos (nombre, correo, teléfono y mensaje) solo para responderte y, si es el caso, publicar o corregir la ficha de tu negocio. Base legal: tu consentimiento.',
        'No usamos herramientas de estadísticas ni de publicidad, no cedemos tus datos a terceros y los conservamos el tiempo necesario para atender tu petición.',
        'Puedes pedir acceso, rectificación o supresión de tus datos escribiendo a info@guias.ai. También puedes reclamar ante la Agencia Española de Protección de Datos.'],
 'ca': ['Responsable: Alejandro Rosás Navarro, titular de maresme.si.',
        'Aquest web no té formularis que desin dades al servidor. La pàgina «Afegeix el teu negoci» només prepara un correu al teu propi programa de correu; tu decideixes si l’envies.',
        'Si ens escrius, fem servir les teves dades (nom, correu, telèfon i missatge) només per respondre’t i, si escau, publicar o corregir la fitxa del teu negoci. Base legal: el teu consentiment.',
        'No fem servir eines d’estadístiques ni de publicitat, no cedim les teves dades a tercers i les conservem el temps necessari per atendre la teva petició.',
        'Pots demanar accés, rectificació o supressió de les teves dades escrivint a info@guias.ai. També pots reclamar davant l’Agència Espanyola de Protecció de Dades.'],
 'en': ['Data controller: Alejandro Rosás Navarro, owner of maresme.si.',
        'This website has no forms that store data on the server. The “Add your business” page only prepares an email in your own email app; you decide whether to send it.',
        'If you write to us, we use your details (name, email, phone and message) only to reply and, where relevant, to publish or correct your business listing. Legal basis: your consent.',
        'We use no analytics or advertising tools, we do not share your data with third parties and we keep it only as long as needed to handle your request.',
        'You can ask to access, correct or delete your data by writing to info@guias.ai. You can also complain to the Spanish Data Protection Agency (AEPD).']}),
'cookies': ({'es': 'Política de cookies', 'ca': 'Política de galetes', 'en': 'Cookie policy'}, {
 'es': ['Maresme Sí no usa cookies de publicidad ni de estadísticas.',
        'El navegador guarda en su almacenamiento local (no es una cookie) el idioma que eliges, para mostrarte la web en ese idioma la próxima vez. Puedes borrarlo desde la configuración de tu navegador.',
        'Los enlaces a Google Maps, a las webs de los negocios y a otras guías abren servicios de terceros, con sus propias políticas de cookies.'],
 'ca': ['Maresme Sí no fa servir galetes de publicitat ni d’estadístiques.',
        'El navegador desa al seu emmagatzematge local (no és una galeta) l’idioma que tries, per mostrar-te el web en aquest idioma la propera vegada. Pots esborrar-lo des de la configuració del navegador.',
        'Els enllaços a Google Maps, als webs dels negocis i a altres guies obren serveis de tercers, amb les seves pròpies polítiques de galetes.'],
 'en': ['Maresme Sí uses no advertising or analytics cookies.',
        'Your browser keeps the language you choose in its local storage (not a cookie), so the site opens in that language next time. You can clear it in your browser settings.',
        'Links to Google Maps, business websites and other guides open third-party services with their own cookie policies.']}),
}
def lg(fn):
    return ''.join(f'<div class="lg" data-l="{i}"{" hidden" if i else ""}>{fn(L)}</div>' for i, L in enumerate(('es', 'ca', 'en')))
SW = "<script>self.onlang=()=>document.querySelectorAll('.lg').forEach(d=>d.hidden=+d.dataset.l!==l)</script>"
def t3(d): return blog.tr(d['es'], d['ca'], d['en'])
def build():
    for slug, (title, body) in P.items():
        h = f'''<article class="wrap fic post"><nav class="crumbs"><a href="/">Maresme</a> / Legal</nav><div class="tag">Legal</div>
<h1 data-t="{t3(title)}"></h1>{lg(lambda L: "".join(f"<p>{E(p)}</p>" for p in body[L]))}</article>{SW}'''
        os.makedirs(f'{ROOT}/{slug}', exist_ok=True)
        open(f'{ROOT}/{slug}/index.html', 'w').write(blog.shell(f'{title["es"]} · Maresme Sí', title['es'] + ' de maresme.si', f'/{slug}/', h))
    # créditos de todas las fotos usadas
    rows = []
    for f in sorted(glob.glob(f'{GEN}/towns/*.img.json')):
        s = os.path.basename(f)[:-9]; name = blog.TOWNS.get(s, {}).get('name', s); m = json.load(open(f))
        items = ''.join(f'<li><a href="{E(v["page"])}" rel="noopener">{E(v.get("file","").rsplit(".",1)[0])}</a> — {E(v.get("artist",""))} · {E(v.get("lic",""))}</li>' for k, v in m.items() if isinstance(v, dict) and v.get('page'))
        rows.append(f'<h2>{E(name)}</h2><ul>{items}</ul>')
    h = f'''<article class="wrap fic post"><nav class="crumbs"><a href="/">Maresme</a> / Legal</nav><div class="tag">Legal</div>
<h1 data-t="Créditos de las fotos|Crèdits de les fotos|Photo credits"></h1>
<p data-t="{blog.tr('Todas las fotos de Maresme Sí proceden de Wikimedia Commons. Gracias a sus autores. Cada enlace lleva a la ficha original con la licencia completa.','Totes les fotos de Maresme Sí provenen de Wikimedia Commons. Gràcies als seus autors. Cada enllaç porta a la fitxa original amb la llicència completa.','All Maresme Sí photos come from Wikimedia Commons. Thanks to their authors. Each link opens the original file page with the full licence.')}"></p>
{"".join(rows)}</article>'''
    os.makedirs(f'{ROOT}/creditos-de-las-fotos', exist_ok=True)
    open(f'{ROOT}/creditos-de-las-fotos/index.html', 'w').write(blog.shell('Créditos de las fotos · Maresme Sí', 'Autores y licencias de las fotos de maresme.si', '/creditos-de-las-fotos/', h))
    print('legal ok', len(rows))
if __name__ == '__main__': build()
