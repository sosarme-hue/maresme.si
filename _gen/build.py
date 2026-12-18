# Genera /<municipio>/index.html y /<municipio>/logo.svg a partir de _gen/towns/<slug>.json
# Uso: python3 _gen/build.py [slug ...]   (sin argumentos: todos los que tengan ficha)
import os,sys,json,html,glob,datetime,urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from footer import FO, FC
GEN=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(GEN)
_TD={t['name']:t for t in json.load(open(os.path.join(GEN,'data','towns.json')))}
def LD(s,T_):
    d=_TD.get(T_['name'],{})
    o={'@context':'https://schema.org','@type':'TouristDestination','name':T_['name'],'url':f'https://maresme.si/{s}/','description':T_['intro']['es'],
       'image':f'https://maresme.si/img/{s}/hero.jpg','containedInPlace':{'@type':'AdministrativeArea','name':'Maresme, Barcelona, Cataluña, España'}}
    if d.get('lat'): o['geo']={'@type':'GeoCoordinates','latitude':round(d['lat'],5),'longitude':round(d['lon'],5)}
    same=[d[k] for k in ('item','es','ca','en') if d.get(k)]
    if same: o['sameAs']=same
    return json.dumps(o,ensure_ascii=False).replace('</','<\\/')
E=html.escape
TOWNS={t['name']:t for t in json.load(open(f'{GEN}/data/towns.json'))}
AG=json.load(open(f'{GEN}/data/agenda.json')) if os.path.exists(f'{GEN}/data/agenda.json') else {}
CAT={'Mexican restaurant':('Mexicano','Mexicà','Mexican'),'Barbecue restaurant':('Brasa','Brasa','Grill'),'Spanish restaurant':('Cocina española','Cuina espanyola','Spanish'),'Resort hotel':('Hotel resort','Hotel resort','Resort hotel'),'Espresso bar':('Cafetería','Cafeteria','Café'),'Historical landmark':('Monumento','Monument','Landmark'),'Restaurant':('Restaurante','Restaurant','Restaurant'),'Mediterranean restaurant':('Cocina mediterránea','Cuina mediterrània','Mediterranean'),
'Catalonian restaurant':('Cocina catalana','Cuina catalana','Catalan cuisine'),'Seafood restaurant':('Marisquería','Marisqueria','Seafood'),
'Tapas bar':('Tapas','Tapes','Tapas'),'Wine bar':('Vinoteca','Vinoteca','Wine bar'),'Bar & grill':('Brasa','Brasa','Grill'),
'Pizza restaurant':('Pizzería','Pizzeria','Pizza'),'Italian restaurant':('Italiano','Italià','Italian'),'Japanese restaurant':('Japonés','Japonès','Japanese'),
'Café':('Cafetería','Cafeteria','Café'),'Bakery':('Panadería','Fleca','Bakery'),'Pastry shop':('Pastelería','Pastisseria','Pastry shop'),
'Ice cream shop':('Heladería','Gelateria','Ice cream'),'Beach bar':('Chiringuito','Xiringuito','Beach bar'),'Bar':('Bar','Bar','Bar'),
'Hotel':('Hotel','Hotel','Hotel'),'Holiday apartment rental':('Apartamento turístico','Apartament turístic','Holiday rental'),
'Campground':('Camping','Càmping','Campsite'),'Guest house':('Pensión','Pensió','Guest house'),'Bed & breakfast':('Casa de huéspedes','Casa d\'hostes','B&B'),
'Country house':('Casa rural','Casa rural','Country house'),'Hostel':('Albergue','Alberg','Hostel'),
'Winery':('Bodega','Celler','Winery'),'Garden center':('Centro de jardinería','Centre de jardineria','Garden centre'),'Spa':('Spa','Spa','Spa'),
'Wedding venue':('Masía para eventos','Masia per a esdeveniments','Event venue'),'Museum':('Museo','Museu','Museum'),'Marina':('Puerto deportivo','Port esportiu','Marina'),
'Shop':('Tienda','Botiga','Shop'),'Gourmet grocery store':('Tienda gourmet','Botiga gourmet','Gourmet shop'),'Butcher shop':('Carnicería','Carnisseria','Butcher'),
'Market':('Mercado','Mercat','Market'),'Bookstore':('Librería','Llibreria','Bookshop'),'Boat tour agency':('Excursiones en barco','Excursions en vaixell','Boat trips'),
'Water sports':('Deportes náuticos','Esports nàutics','Water sports'),'Golf course':('Golf','Golf','Golf course'),'Amusement park':('Parque de ocio','Parc de lleure','Leisure park'),
'Chocolate shop':('Chocolatería','Xocolateria','Chocolate shop'),'Wine store':('Tienda de vinos','Botiga de vins','Wine shop'),'Florist':('Floristería','Floristeria','Florist'),
'Brewery':('Cervecería artesana','Cerveseria artesana','Brewery'),'Diving center':('Centro de buceo','Centre de busseig','Diving centre'),'Riding school':('Hípica','Hípica','Riding school'),
'Escape room center':('Escape room','Escape room','Escape room'),'Farm shop':('Tienda de payés','Botiga de pagès','Farm shop'),'Bicycle rental':('Alquiler de bicis','Lloguer de bicis','Bike hire'),'Bicycle store':('Tienda de bicis','Botiga de bicis','Bike shop'),'Climbing gym':('Rocódromo','Rocòdrom','Climbing gym'),'Takeaway':('Comida para llevar','Menjar per emportar','Takeaway'),'Sushi restaurant':('Sushi','Sushi','Sushi'),'Hamburger restaurant':('Hamburguesería','Hamburgueseria','Burgers'),'Argentinian restaurant':('Cocina argentina','Cuina argentina','Argentinian'),'Fine dining restaurant':('Alta cocina','Alta cuina','Fine dining'),'Theatre':('Teatro','Teatre','Theatre'),'Social club':('Casino y ateneo','Casino i ateneu','Social club'),'Sports club':('Club deportivo','Club esportiu','Sports club'),'Hiking area':('Zona de excursiones','Zona d’excursions','Hiking area'),'Park':('Parque','Parc','Park'),'Beach':('Playa','Platja','Beach')}
def tr(es,ca,en): return E(f'{es}|{ca}|{en}',quote=True)
def T(d): return tr(d['es'],d['ca'],d['en'])
def cat(c): return tr(*CAT.get(c,(c,c,c)))
def biz(line):
    n,c,a,p,u,r,v=[x.strip() for x in line.split('|')]
    q=urllib.parse.quote(f'{n}, {a}')
    web=f'<a href="{E(u,quote=True)}" target="_blank" rel="noopener nofollow">Web</a>' if u else ''
    tel=f'<a href="tel:{E(p)}">{E(p[:3]+" "+p[3:6]+" "+p[6:8]+" "+p[8:10]+" "+p[10:])}</a>' if p else ''
    return (f'<article class="biz"><div class="r"><b>★ {float(r):.1f}</b><small>{int(v):,} <span data-t="{tr("opiniones","opinions","reviews")}"></span></small></div>'
            f'<div><h4>{E(n)}</h4><small class="c" data-t="{cat(c)}"></small><p>{E(a)}</p><nav>{tel}{web}'
            f'<a href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener" data-t="{tr("Mapa","Mapa","Map")}"></a></nav></div></article>').replace(',',',') 
def logo(name,coast):
    w=60+len(name)*19
    icon=('<circle cx="16" cy="9" r="5"/><path d="M2 19q4 -4 9 0t10 0t9 0M2 25q4 -4 9 0t10 0t9 0"/>' if coast else '<path d="M2 25L13 6 24 25ZM18 15L22 10 30 25H21M9 14l4 2 4 -2"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w+70} 52" role="img" aria-label="{E(name)} Sí">'
            f'<circle cx="26" cy="26" r="24" fill="{"#dbf3f5" if coast else "#e8efd9"}"/><g transform="translate(10 10)" fill="none" stroke="{"#137789" if coast else "#507747"}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
            f'<text x="60" y="36" font-family="Georgia,serif" font-size="30" letter-spacing="-1.4" fill="#103548">{E(name)} <tspan fill="#d95121" font-weight="bold">Sí</tspan></text></svg>')
MES={'es':'ene feb mar abr may jun jul ago sep oct nov dic','ca':'gen febr març abr maig juny jul ag set oct nov des','en':'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'}
def fd(iso):
    d=datetime.date.fromisoformat(iso[:10]); return '|'.join(f'{d.day} {MES[l].split()[d.month-1]}' for l in ('es','ca','en'))
def agenda(slug):
    ev=[e for e in AG.get('events',{}).get(slug,[]) if e['end']>=datetime.date.today().isoformat()]
    if not ev:
        return f'<p class="muted" data-t="{tr("No hay actos publicados en la agenda cultural para las próximas semanas.","No hi ha actes publicats a l’agenda cultural per a les properes setmanes.","No events listed in the cultural agenda for the coming weeks.")}"></p>'
    out=[]
    for e in ev[:8]:
        a,b=fd(e['start']),fd(e['end']); when=a if a==b else '|'.join(f'{x} – {y}' for x,y in zip(a.split('|'),b.split('|')))
        href=f'/{slug}/agenda/{e["slug"]}/' if e.get('slug') else e.get('url','/agenda/')
        out.append(f'<a class="ev" href="{E(href,quote=True)}"><span class="d" data-t="{E(when,quote=True)}"></span><span><b>{E(e["title"])}</b><small>{E(e.get("place",""))}</small></span></a>')
    return ''.join(out)+f'<p><a class="pill" href="/{slug}/agenda/" data-t="{tr("Ver toda la agenda →","Veure tota l’agenda →","See all events →")}"></a></p>'

DEMO=json.load(open(f'{GEN}/data/demografia.json')) if os.path.exists(f'{GEN}/data/demografia.json') else {}
def _n(x): return f'{x:,.0f}'.replace(',', '.')
def demo(T_):
    d=DEMO.get(T_['name'])
    if not d or not d['pops']: return ''
    P={int(k):v for k,v in d['pops'].items()}; y=max(P); pop=P[y]
    allp=sorted(((max(map(int,v['pops'])) and v['pops'][max(v['pops'])]) for v in DEMO.values() if v['pops']),reverse=True)
    rank=allp.index(pop)+1; tot=sum(allp)
    def ch(a):
        if a not in P: return ''
        v=(pop-P[a])/P[a]*100; s=('+' if v>=0 else '')+f'{v:.1f}'.replace('.',',')+' %'
        return f'<div class="st"><b>{s}</b><span data-t="{tr("desde "+str(a),"des de "+str(a),"since "+str(a))}"></span></div>'
    stats=[f'<div class="st"><b>{_n(pop)}</b><span data-t="{tr("habitantes ("+str(y)+")","habitants ("+str(y)+")","inhabitants ("+str(y)+")")}"></span></div>']
    if d.get('area'):
        stats.append(f'<div class="st"><b>{str(d["area"]).replace(".",",")} km²</b><span data-t="Superficie|Superfície|Area"></span></div>')
        stats.append(f'<div class="st"><b>{_n(pop/d["area"])}</b><span data-t="hab./km²|hab./km²|people/km²"></span></div>')
    if d.get('elev') is not None: stats.append(f'<div class="st"><b>{_n(d["elev"])} m</b><span data-t="Altitud|Altitud|Altitude"></span></div>')
    stats.append(f'<div class="st"><b>{rank}.º</b><span data-t="{tr("de 30 en población","de 30 en població","of 30 by population")}"></span></div>')
    stats.append(f'<div class="st"><b>{str(round(pop/tot*100,1)).replace(".",",")} %</b><span data-t="{tr("de la población del Maresme","de la població del Maresme","of the Maresme population")}"></span></div>')
    stats+= [ch(2001), ch(2015)]
    yrs=[a for a in (1857,1900,1920,1940,1960,1970,1981,1991,2001,2011,2021) if a in P]+[y]
    mx=max(P[a] for a in yrs); W=640; bw=W/len(yrs)
    bars=''.join(f'<g><rect x="{i*bw+6:.0f}" y="{200-P[a]/mx*170:.0f}" width="{bw-12:.0f}" height="{P[a]/mx*170:.0f}" rx="4" fill="{"#d95121" if a==y else "#2f7d8c"}"/><text x="{i*bw+bw/2:.0f}" y="{194-P[a]/mx*170:.0f}" text-anchor="middle" font-size="11" fill="#103548">{_n(P[a])}</text><text x="{i*bw+bw/2:.0f}" y="218" text-anchor="middle" font-size="12" fill="#4a5a63">{a}</text></g>' for i,a in enumerate(yrs))
    svg=f'<svg class="demo-ch" viewBox="0 0 {W} 226" role="img" aria-label="Evolución de la población de {E(T_["name"])}">{bars}</svg>'
    return (f'<section class="wrap" id="demografia"><div class="tag" data-t="Datos demográficos|Dades demogràfiques|Demographics"></div>'
            f'<h2 data-t="{tr(T_["name"]+" en cifras",T_["name"]+" en xifres",T_["name"]+" in figures")}"></h2>'
            f'<style>.demo-g{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:14px 0}}.demo-g .st{{background:#fff;border:1px solid #eadfcd;border-radius:14px;padding:12px 14px}}.demo-g b{{display:block;font:400 26px Georgia,serif;color:#103548}}.demo-g span{{font-size:13px;color:#4a5a63}}.demo-ch{{width:100%;max-width:760px;height:auto;margin:6px 0}}@media(max-width:700px){{.demo-g{{grid-template-columns:1fr 1fr}}}}</style>'
            f'<div class="demo-g">{"".join(stats)}</div><h3 data-t="Evolución de la población|Evolució de la població|Population over time"></h3>{svg}'
            f'<p class="muted"><span data-t="Fuente|Font|Source"></span>: <span data-t="{tr("Padrón municipal (INE e Idescat), vía Wikidata","Padró municipal (INE i Idescat), via Wikidata","Municipal register (INE and Idescat), via Wikidata")}"></span> · <a href="https://www.idescat.cat/emex/?id={d.get("idescat") or ""}" target="_blank" rel="noopener" data-t="{tr("Más datos en Idescat →","Més dades a Idescat →","More data on Idescat →")}"></a></p></section>')
SALUD=json.load(open(f'{GEN}/data/salud.json'))
def tel_a(t):
    t=(t or '').replace(' ','').replace('+34','')
    return f' · <a href="tel:+34{t}">{t[:3]} {t[3:6]} {t[6:]}</a>' if t else ''
def services(T_,base):
    s=T_['slug']; d=SALUD.get(s,{'abs':None,'prov':'BARCELONA','farm':[],'cap':[]})
    bcn=d['prov']=='BARCELONA'
    guard=('https://www.farmaguia.net/','Farmaguia · COFB') if bcn else ('https://www.coft.cat/','COFT · Col·legi de Farmacèutics de Tarragona')
    farm=''.join(f'<li><b>{E(f["n"])}</b>{" <small>("+tr("botiquín","farmaciola","first-aid point")+")</small>" if f["t"]=="Farmaciola" else ""}<br><span>{E(f["a"])}</span>{tel_a(f["tel"])}</li>' for f in d['farm'])
    if not farm: farm=f'<li data-t="{tr("No hay farmacia en el municipio: consulta la más cercana en el enlace de guardias.","No hi ha farmàcia al municipi: consulta la més propera a l’enllaç de guàrdies.","No pharmacy in the village: check the nearest one with the duty link.")}"></li>'
    cap=''.join(f'<li><b>{E(c["n"])}</b><br><span>{E(c["a"])}</span>{tel_a(c["tel"])}</li>' for c in d['cap'])
    absn=f'<p class="muted"><span data-t="Área básica de salud|Àrea bàsica de salut|Primary care area"></span>: <b>{E(d["abs"])}</b></p>' if d['abs'] else ''
    if not cap: cap=f'<li data-t="{tr("Atención primaria en el CAP de referencia de su área básica de salud.","Atenció primària al CAP de referència de la seva àrea bàsica de salut.","Primary care at the reference CAP of its health area.")}"></li>'
    return f"""<section class="band" id="util"><div class="wrap"><div class="tag" data-t="Útil|Útil|Useful"></div><h2 data-t="{tr("Tiempo, farmacias y salud","Temps, farmàcies i salut","Weather, pharmacies & health")}"></h2>
<h3 class="sub" data-t="{tr("Previsión del tiempo","Previsió del temps","Weather forecast")}"></h3><div class="wx" id="wx" data-lat="{base["lat"]:.4f}" data-lon="{base["lon"]:.4f}"><p class="muted" data-t="Cargando…|Carregant…|Loading…"></p></div>
<script src="/wx.js" defer></script><p class="muted"><span data-t="Fuente|Font|Source"></span>: <a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo</a></p>
<div class="svc"><div><h3 class="sub" data-t="Farmacias|Farmàcies|Pharmacies"></h3><ul class="svcl">{farm}</ul>
<a class="pill" href="{guard[0]}" target="_blank" rel="noopener" data-t="{tr("Farmacias de guardia hoy →","Farmàcies de guàrdia avui →","On-duty pharmacies today →")}"></a>
<p class="muted"><span data-t="Guardias|Guàrdies|Duty rota"></span>: {E(guard[1])}. <span data-t="{tr("Listado oficial: Departament de Salut (establiments sanitaris autoritzats).","Llistat oficial: Departament de Salut (establiments sanitaris autoritzats).","Official list: Catalan Health Department (authorised establishments).")}"></span></p></div>
<div><h3 class="sub" data-t="{tr("Centros de salud públicos","Centres de salut públics","Public health centres")}"></h3>{absn}<ul class="svcl">{cap}</ul>
<p class="sos"><a href="tel:061">061</a> <span data-t="{tr("CatSalut Respon, 24 h","CatSalut Respon, 24 h","CatSalut Respon, 24 h")}"></span> · <a href="tel:112">112</a> <span data-t="Emergencias|Emergències|Emergencies"></span></p></div></div></div></section>
"""
CSS=open(f'{GEN}/town.css').read()+open(f'{GEN}/dir.css').read()
def page(T_):
    s=T_['slug']; base=TOWNS[T_.get('key',T_['name'])]; coast=base['coast']; img=json.load(open(f'{GEN}/towns/{s}.img.json'))
    upd=AG.get('updated','')
    sights=''.join(f'<figure class="sight"><img src="/img/{s}/{x["key"]}.jpg" alt="" loading="lazy" width="800" height="560"><figcaption><h4 data-t="{T(x["name"])}"></h4><p data-t="{T(x["d"])}"></p></figcaption></figure>' for x in T_['sights'])
    hotels=''.join(biz(x) for x in T_.get('hotel',[]))
    near=T_.get('near',[])
    nearh=(f'<h3 class="sub" data-t="{tr("Cerca, en "+T_.get("near_town","municipios vecinos"),"A prop, a "+T_.get("near_town","municipis veïns"),"Nearby, in "+T_.get("near_town","neighbouring towns"))}"></h3><div class="list">'+''.join(biz(x) for x in near)+'</div>') if near else ''
    credits=' · '.join(f'<a href="{E(m["page"],quote=True)}" target="_blank" rel="noopener">{E(m["artist"] or "Wikimedia Commons")}</a> ({E(m["lic"])})' for m in img.values())
    idx=base['idescat']
    return f'''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(T_["name"])} (Maresme): qué ver, dónde comer y dormir · Maresme Sí</title><meta name="description" content="{E(T_["intro"]["es"])}">
<link rel="icon" href="/{s}/logo.svg"><link rel="canonical" href="https://maresme.si/{s}/"><meta property="og:title" content="{E(T_["name"])} · Maresme Sí"><meta property="og:image" content="https://maresme.si/img/{s}/hero.jpg"><script type="application/ld+json">{LD(s,T_)}</script>
<style>{CSS}</style>
<header class="wrap"><a class="brand" href="/">Maresme <b>Sí</b></a><nav><a href="#ver" data-t="Qué ver|Què veure|Sights"></a><a href="#comer" data-t="Comer|Menjar|Eat"></a><a href="#dormir" data-t="Dormir|Dormir|Stay"></a><a href="#demografia" data-t="Cifras|Xifres|Figures"></a><a href="#agenda" data-t="Agenda|Agenda|What’s on"></a><a class="gai" href="https://guias.ai/?origen=maresme.si" data-t="Guias.ai · Para empresas|Guias.ai · Per a empreses|Guias.ai · For businesses"></a></nav><select id="lang" aria-label="Idioma"><option>ES</option><option>CA</option><option>EN</option></select></header>
<main><div class="hero" style="background-image:linear-gradient(90deg,#08222fcc,#08222f55 55%,#0000),url(/img/{s}/hero.jpg)"><div class="wrap">
<img class="logo" src="/{s}/logo.svg" alt="{E(T_["name"])} Sí" width="300" height="52">
<div class="tag"><a href="/" data-t="Maresme|Maresme|Maresme"></a> / <span data-t="{tr("Costa","Costa","Coast") if coast else tr("Interior","Interior","Inland")}"></span></div>
<h1>{E(T_["name"])}</h1><p data-t="{T(T_["intro"])}"></p></div></div>
<section class="wrap two"><div><div class="tag" data-t="Breve historia|Breu història|A short history"></div><h2 data-t="{tr("Un poco de historia","Una mica d’història","A little history")}"></h2></div><p class="lead" data-t="{T(T_["hist"])}"></p></section>
<section class="wrap" id="ver"><div class="tag" data-t="Imprescindibles|Imprescindibles|Must-sees"></div><h2 data-t="{tr("Qué ver en "+T_["name"],"Què veure a "+T_["name"],"What to see in "+T_["name"])}"></h2><div class="sights">{sights}</div></section>
<section class="band" id="comer"><div class="wrap"><div class="tag" data-t="Los mejor valorados|Els més ben valorats|Top rated"></div><h2 data-t="Dónde comer|On menjar|Where to eat"></h2><div class="list">{"".join(biz(x) for x in T_["rest"])}</div></div></section>
<section class="wrap" id="dormir"><div class="tag" data-t="Alojamiento|Allotjament|Accommodation"></div><h2 data-t="Dónde dormir|On dormir|Where to stay"></h2>{'<div class="list">'+hotels+'</div>' if hotels else ''}{nearh}{'' if hotels or nearh else '<p class="note" data-t="No hay hoteles destacados dentro del municipio: la oferta más cercana está en los pueblos vecinos de la costa.|No hi ha hotels destacats dins el municipi: l&#39;oferta més propera és als pobles veïns de la costa.|There are no notable hotels within the town: the nearest are in the neighbouring coastal towns."></p>'}</section>
<section class="band" id="negocios"><div class="wrap"><div class="tag" data-t="Comercio y experiencias|Comerç i experiències|Shops & experiences"></div><h2 data-t="Negocios destacados|Negocis destacats|Local favourites"></h2><div class="list">{"".join(biz(x) for x in T_.get("biz",[]))}</div>
<p class="muted" data-t="{tr("Valoraciones y número de opiniones de Google Maps. Selección por nota y volumen de opiniones.","Valoracions i nombre d’opinions de Google Maps. Selecció per nota i volum d’opinions.","Ratings and review counts from Google Maps. Chosen by score and number of reviews.")}"></p></div></section>
<section class="wrap" id="agenda"><div class="tag" data-t="{tr("Se actualiza cada semana","S’actualitza cada setmana","Updated weekly")}"></div><h2 data-t="{tr("Agenda en "+T_["name"],"Agenda a "+T_["name"],"What’s on in "+T_["name"])}"></h2><div class="agenda">{agenda(s)}</div>
<p class="muted"><span data-t="Fuente|Font|Source"></span>: <a href="https://agenda.cultura.gencat.cat/" target="_blank" rel="noopener" data-t="Agenda cultural de Catalunya|Agenda cultural de Catalunya|Catalonia cultural agenda"></a>{" · "+upd if upd else ""}</p></section>
{demo(T_)}{services(T_,base)}<section class="wrap row more"><a class="pill" href="https://www.idescat.cat/emex/?id={idx}" target="_blank" rel="noopener">Idescat →</a><a class="pill alt" href="/" data-t="← Los 30 municipios|← Els 30 municipis|← All 30 towns"></a></section></main>
{FO}<small><span data-t="Fotos|Fotos|Photos"></span>: {credits}</small>{FC}
<script>
let l=Math.max(0,['es','ca','en'].indexOf(new URLSearchParams(location.search).get('lang')||localStorage.ml||'es'))
const t=s=>s.split('|')[l]
function translate(){{document.documentElement.lang=['es','ca','en'][l];document.querySelectorAll('[data-t]').forEach(x=>x.textContent=t(x.dataset.t));document.getElementById('lang').selectedIndex=l;localStorage.ml=['es','ca','en'][l]}}
document.getElementById('lang').onchange=e=>{{l=e.target.selectedIndex;translate()}}
translate()
</script><script src="/lang.js"></script></html>'''
args=sys.argv[1:] or [os.path.basename(p)[:-5] for p in glob.glob(f'{GEN}/towns/*.json') if not p.endswith('.img.json')]
for s in args:
    T_=json.load(open(f'{GEN}/towns/{s}.json')); os.makedirs(f'{ROOT}/{s}',exist_ok=True)
    open(f'{ROOT}/{s}/index.html','w').write(page(T_))
    open(f'{ROOT}/{s}/logo.svg','w').write(logo(T_['name'],TOWNS[T_.get('key',T_['name'])]['coast']))
    print('ok',s)
# lista de fichas publicadas para la portada
pub=sorted(os.path.basename(p)[:-5] for p in glob.glob(f'{GEN}/towns/*.json') if not p.endswith('.img.json'))
open(f'{ROOT}/municipios.js','w').write('window.PAGES='+json.dumps({(lambda j:j.get("key",j["name"]))(json.load(open(f"{GEN}/towns/{p}.json"))):p for p in pub},ensure_ascii=False)+'\n')
# Municipios con directorio completo (_gen/dir/<slug>.txt): secciones enlazadas a fichas
import re
sys.path.insert(0,GEN)
import dirdata,dirpages
for s in args:
    if not os.path.exists(f'{GEN}/dir/{s}.txt'): continue
    T_=json.load(open(f'{GEN}/towns/{s}.json')); name=T_['name']; items=dirdata.load(s)
    n=dirpages.build(s,name,items)
    out=[]
    for i,(k,es,ca,en) in enumerate(dirdata.SECTIONS):
        xs=[x for x in items if x['sec']==k]
        if not xs:
            if k=='dormir': out.append(f'<section id="dormir"><div class="wrap"><h2 data-t="Dónde dormir|On dormir|Where to stay"></h2><p class="note" data-t="{tr("No hay hoteles con buenas valoraciones dentro del municipio: la oferta más cercana está en los pueblos vecinos.","No hi ha hotels amb bones valoracions dins del municipi: l’oferta més propera és als pobles veïns.","There are no well-rated hotels within the town itself: the nearest are in neighbouring towns.")}"></p></div></section>')
            continue
        cards=''.join(dirpages.card(s,x) for x in xs[:9])
        more=f'<p class="secmore"><a class="pill alt" href="/{s}/directorio/#{k}" data-t="{tr("Ver los "+str(len(xs))+" →","Veure’ls tots ("+str(len(xs))+") →","See all "+str(len(xs))+" →")}"></a></p>' if len(xs)>9 else ''
        anchor={'comer':'comer','dormir':'dormir'}.get(k,k)
        out.append(f'<section class="{"band" if len(out)%2==0 else ""}" id="{anchor}"><div class="wrap"><div class="tag" data-t="Los mejor valorados|Els més ben valorats|Top rated"></div><h2 data-t="{tr(es,ca,en)}"></h2><div class="dgrid">{cards}</div>{more}</div></section>')
    out.append(f'<section class="wrap row more"><a class="pill" href="/{s}/directorio/" data-t="{tr("Directorio completo: "+str(n)+" negocios →","Directori complet: "+str(n)+" negocis →","Full directory: "+str(n)+" places →")}"></a> <span style="display:inline-flex;gap:12px;align-items:center;flex-wrap:wrap"><span data-t="¿Tu negocio no aparece?|El teu negoci no hi surt?|Is your business missing?" style="color:#555"></span><a class="pill alt" href="/anade-tu-negocio/?m={s}" data-t="Añádelo gratis →|Afegeix-lo gratis →|Add it for free →"></a></span></section>')
    h=open(f'{ROOT}/{s}/index.html').read()
    h=re.sub(r'<section class="band" id="comer">.*?(?=<section class="wrap" id="agenda">)',lambda m:''.join(out),h,flags=re.S)
    h=h.replace('<a href="#dormir" data-t="Dormir|Dormir|Stay"></a>','<a href="#dormir" data-t="Dormir|Dormir|Stay"></a><a href="/'+s+'/directorio/" data-t="Directorio|Directori|Directory"></a>')
    open(f'{ROOT}/{s}/index.html','w').write(h)
    print('dir',s,n)

# Agenda (listas y fichas de cada acto) y sitemap: se regeneran siempre tras los municipios,
# así la tarea semanal (fetch_agenda.py + build.py) lo deja todo al día.
import agenda as _agenda, runpy as _runpy
_agenda.build()
_runpy.run_path(os.path.join(GEN, 'sitemap.py'))
# Páginas por interés, buscador universal, versiones /ca/ y /en/ y sitemap (en este orden).
import interes as _interes, buscar as _buscar, i18n as _i18n
_interes.build(); _buscar.build(); _i18n.build()
_runpy.run_path(os.path.join(GEN, 'sitemap.py'))

if __name__ == '__main__':
    # Bloque de enlaces a prevenir.si (seguros y prevención) en las páginas que encajan
    import sys as _s_pv; _s_pv.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import red_prevenir; red_prevenir.apply('maresme.si', ROOT)
