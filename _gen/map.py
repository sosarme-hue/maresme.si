import json, math, unicodedata, re, glob, os
T=json.load(open('/home/user/maresme.si/_gen/data/towns.json'))
slugs={os.path.basename(f)[:-5] for f in glob.glob('/home/user/maresme.si/_gen/towns/*.json') if not f.endswith('.img.json')}
def slug(n):
    s=unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower().replace("'",'-')
    s=re.sub(r'[^a-z0-9]+','-',s).strip('-'); return s
W,H=1600,900
# rotate so coast runs along the canvas: coast axis from Montgat to Malgrat
c=math.cos(math.radians(41.58))
def raw(lon,lat): return ((lon-2.25)*c, (lat-41.45))
a0=raw(2.279,41.467); a1=raw(2.743,41.646)
ang=math.atan2(a1[1]-a0[1],a1[0]-a0[0])
TILT=math.radians(17)  # keep some diagonal like a classic map
rot=-(ang-TILT)
K=3700
def P(lon,lat):
    x,y=raw(lon,lat); x-=a0[0]; y-=a0[1]
    xr=x*math.cos(rot)-y*math.sin(rot); yr=x*math.sin(rot)+y*math.cos(rot)
    return (110+xr*K, 790-yr*K)
coastpts=[(2.240,41.448),(2.2795,41.4645),(2.300,41.4745),(2.3180,41.4790),(2.3620,41.4885),(2.3928,41.5015),(2.4140,41.5160),(2.4500,41.5300),(2.4828,41.5690),(2.5086,41.5760),(2.5286,41.5690),(2.5503,41.5790),(2.5828,41.5880),(2.6244,41.6000),(2.6642,41.6140),(2.6911,41.6240),(2.7081,41.6330),(2.7428,41.6420),(2.7800,41.6500),(2.8200,41.6720)]
cp=[P(*q) for q in coastpts]
d='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in cp)
land=d+f' L{W+50},{-50} L{-50},{-50} L{-50},{H+50} L{cp[0][0]:.0f},{H+50} Z'
sea=d+f' L{W+60},{-60} L{W+60},{H+60} L{cp[0][0]:.0f},{H+60} Z'
# smooth with quadratic curves: use stroke-linejoin round; fine for stylized
# hills: inland band offset from coast
def inland(q,off): 
    lon,lat=q; return P(lon-off*0.35,lat+off)
hb=[inland(q,0.055) for q in coastpts]
hills='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in hb)+f' L{W+50},{-50} L{-50},{-50} L{-50},{hb[0][1]:.0f} Z'
hb2=[inland(q,0.11) for q in coastpts]
hills2='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in hb2)+f' L{W+50},{-50} L{-50},{-50} L{-50},{hb2[0][1]:.0f} Z'
road=[P(lon-0.004*0.35,lat+0.006) for lon,lat in coastpts[1:-2]]
roadd='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in road)
ICON={'Tiana':'church','el Masnou':'boat','Teià':'church','Premià de Dalt':'church','Premià de Mar':'umbrella','Vilassar de Dalt':'castle','Vilassar de Mar':'flower','Cabrils':'church','Caldes d\'Estrac':'spa','Sant Andreu de Llavaneres':'church','Sant Vicenç de Montalt':'palm','Arenys de Munt':'church','Santa Susanna':'palm','Pineda de Mar':'umbrella','Montgat':'umbrella','Alella':'vine','Arenys de Mar':'boat','Calella':'light','Palafolls':'castle','Cabrera de Mar':'castle','Canet de Mar':'mod','Mataró':'mod','Sant Pol de Mar':'church','Tordera':'church','Argentona':'jug','Sant Cebrià de Vallalta':'straw','Dosrius':'tree','Sant Iscle de Vallalta':'tree','Òrrius':'church','Montgat':'tunnel','Malgrat de Mar':'castle'}
OFF={ # label dx,dy
'Tiana':(-10,-26),'Montgat':(4,30),'el Masnou':(10,32),'Alella':(-16,-26),'Teià':(14,-22),'Premià de Dalt':(-50,-24),'Premià de Mar':(18,32),'Vilassar de Dalt':(-10,-26),'Vilassar de Mar':(26,32),'Cabrils':(10,-26),'Cabrera de Mar':(26,32),'Òrrius':(-4,-26),'Argentona':(0,-26),'Mataró':(18,32),'Dosrius':(0,-26),'Sant Andreu de Llavaneres':(10,34),'Sant Vicenç de Montalt':(-10,-26),'Caldes d\'Estrac':(10,34),'Arenys de Mar':(14,34),'Arenys de Munt':(0,-26),'Canet de Mar':(14,34),'Sant Iscle de Vallalta':(-20,-26),'Sant Cebrià de Vallalta':(14,-26),'Sant Pol de Mar':(14,34),'Calella':(10,34),'Pineda de Mar':(10,34),'Santa Susanna':(10,34),'Malgrat de Mar':(12,34),'Palafolls':(0,-26),'Tordera':(0,-26)}
marks=[]
for t in T:
    x,y=P(t['lon'],t['lat']); s=slug(t['name']); assert s in slugs, s
    dx,dy=OFF.get(t['name'],(0,-26)); lx,ly=x+dx,y+dy
    nm=t['name'].replace("el Masnou","El Masnou")
    wpx=len(nm)*7.4+18
    marks.append(f'<a href="/{s}/" class="mk"><line x1="{x:.0f}" y1="{y:.0f}" x2="{lx:.0f}" y2="{ly:.0f}" stroke="#103548" stroke-width="1" opacity=".5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="5.5" fill="#103548" stroke="#fff" stroke-width="2"/>'
                 f'<rect x="{lx-wpx/2:.0f}" y="{ly-12:.0f}" width="{wpx:.0f}" height="22" rx="11" fill="#fffdf7" stroke="#e7d9c2"/><text x="{lx:.0f}" y="{ly+4:.0f}" text-anchor="middle">{nm}</text></a>')
def icon(kind,x,y):
    x,y=x-0,y-0
    if kind=='church': return f'<g transform="translate({x+16},{y-6})"><rect x="-7" y="-10" width="14" height="14" fill="#f3d7b4" stroke="#8a5a3c"/><rect x="-3" y="-24" width="6" height="14" fill="#f3d7b4" stroke="#8a5a3c"/><path d="M-4 -24 L0 -31 L4 -24Z" fill="#c4511d"/></g>'
    if kind=='light': return f'<g transform="translate({x-16},{y-4})"><path d="M-4 4 L-3 -22 L3 -22 L4 4Z" fill="#fff" stroke="#8a5a3c"/><rect x="-4" y="-27" width="8" height="5" fill="#ffb347"/><path d="M-5 -27 L0 -32 L5 -27Z" fill="#c4511d"/></g>'
    if kind=='castle': return f'<g transform="translate({x+16},{y-6})"><path d="M-10 4 V-12 h4 v4 h4 v-4 h4 v4 h4 v-4 h4 V4Z" fill="#e8d2ad" stroke="#8a5a3c"/></g>'
    if kind=='boat': return f'<g transform="translate({x+8},{y+18})"><path d="M-12 0 L12 0 L8 6 L-8 6Z" fill="#c4511d"/><path d="M0 -18 L0 0 L10 -2Z" fill="#fff" stroke="#8a5a3c" stroke-width=".6"/></g>'
    if kind=='vine': return f'<g transform="translate({x-18},{y-6})"><circle cx="0" cy="0" r="4" fill="#7b3f73"/><circle cx="6" cy="0" r="4" fill="#7b3f73"/><circle cx="3" cy="5" r="4" fill="#7b3f73"/><path d="M3 -4 q2 -6 7 -7" stroke="#4d8a3e" stroke-width="2" fill="none"/></g>'
    if kind=='mod': return f'<g transform="translate({x+18},{y-6})"><path d="M-9 4 V-10 Q0 -20 9 -10 V4Z" fill="#f2c7a5" stroke="#8a5a3c"/><circle cx="0" cy="-6" r="3" fill="#7fbfd0"/></g>'
    if kind=='jug': return f'<g transform="translate({x+16},{y-6})"><path d="M-6 4 Q-9 -4 -4 -10 H4 Q9 -4 6 4Z" fill="#d9773e" stroke="#8a5a3c"/></g>'
    if kind=='straw': return f'<g transform="translate({x+16},{y-6})"><path d="M0 4 Q-8 -4 -5 -9 Q0 -11 5 -9 Q8 -4 0 4Z" fill="#e0344b"/><path d="M-4 -9 L0 -13 L4 -9" stroke="#4d8a3e" stroke-width="2" fill="none"/></g>'
    if kind=='tree': return f'<g transform="translate({x+16},{y-4})"><circle r="8" cy="-8" fill="#5fa86b"/><rect x="-1.5" y="-2" width="3" height="6" fill="#8a5a3c"/></g>'
    if kind=='umbrella': return f'<g transform="translate({x+16},{y+16})"><path d="M-10 -6 Q0 -18 10 -6Z" fill="#ff8045"/><path d="M-10 -6 Q-5 -9 0 -6 Q5 -9 10 -6" fill="#fff" opacity=".6"/><line x1="0" y1="-6" x2="0" y2="6" stroke="#8a5a3c" stroke-width="1.6"/></g>'
    if kind=='palm': return f'<g transform="translate({x+16},{y-4})"><path d="M0 6 Q1 -6 0 -14" stroke="#8a5a3c" stroke-width="2.2" fill="none"/><path d="M0 -14 Q-9 -16 -12 -9 M0 -14 Q9 -16 12 -9 M0 -14 Q-5 -21 -10 -20 M0 -14 Q5 -21 10 -20" stroke="#3f8f4f" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>'
    if kind=='flower': return f'<g transform="translate({x+16},{y-6})"><circle cx="0" cy="-4" r="3.4" fill="#e85d8a"/><circle cx="-4" cy="0" r="3.4" fill="#e85d8a"/><circle cx="4" cy="0" r="3.4" fill="#e85d8a"/><circle cx="0" cy="4" r="3.4" fill="#e85d8a"/><circle r="2.4" fill="#ffd25e"/></g>'
    if kind=='spa': return f'<g transform="translate({x+16},{y+16})"><path d="M0 -10 Q8 0 0 6 Q-8 0 0 -10Z" fill="#5bb8d6"/><path d="M-3 -1 q3 -3 6 0" stroke="#fff" fill="none" stroke-width="1.4"/></g>'
    if kind=='tunnel': return ''
    return ''
def big(svg,x,y): return f'<g transform="translate({x:.0f},{y:.0f}) scale(1.7) translate({-x:.0f},{-y:.0f})">{svg}</g>'
icons=''.join(big(icon(ICON[t['name']],*P(t['lon'],t['lat'])),*P(t['lon'],t['lat'])) for t in T if t['name'] in ICON)
trees=''.join(f'<g transform="translate({x},{y})" opacity=".8"><circle r="9" cy="-9" fill="#6fb37a"/><rect x="-1.5" y="-2" width="3" height="6" fill="#8a5a3c"/></g>' for x,y in [(300,380),(420,300),(560,260),(700,230),(860,190),(1000,160),(1150,130),(1300,110),(380,450),(640,330),(940,250),(1240,180)])
import random
random.seed(7)
def peak(x,y,sz):
    l=f'<path d="M{x-sz},{y} L{x},{y-sz*1.15} L{x+sz},{y} Z" fill="#7fb98a"/>'
    r=f'<path d="M{x},{y-sz*1.15} L{x+sz},{y} L{x+sz*0.15},{y} Z" fill="#5f9e6e"/>'
    snow=f'<path d="M{x-sz*0.28},{y-sz*0.83} L{x},{y-sz*1.15} L{x+sz*0.28},{y-sz*0.83} L{x+sz*0.1},{y-sz*0.9} L{x-sz*0.05},{y-sz*0.8}Z" fill="#cfe7c9"/>'
    return l+r+snow
mts=[]
for q in coastpts[1:-1]:
    for off,szr in ((0.075,(26,40)),(0.12,(34,56)),(0.17,(30,48))):
        for j in range(2):
            lon,lat=q; jx=random.uniform(-0.012,0.012)
            x,y=P(lon-off*0.35+jx,lat+off+random.uniform(-0.01,0.01))
            if -40<x<W+40 and 20<y<H: mts.append((y,peak(x,y,random.uniform(*szr))))
mts.sort()
mountains=''.join(m for _,m in mts)
waves=''.join(f'<path d="M{x},{y} q8 -6 16 0 t16 0" stroke="#fff" stroke-width="2" fill="none" opacity=".45" stroke-linecap="round"/>' for x,y in [(640,840),(900,780),(1000,860),(1200,660),(1380,700),(1250,780),(820,700),(1100,600),(1500,520),(420,860),(700,760),(980,700)])
riv=[P(2.795,41.652),P(2.778,41.665),P(2.765,41.690),P(2.735,41.712),P(2.70,41.735)]
river='<path d="M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in riv)+'" stroke="#6cc0d4" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
rx,ry=P(2.745,41.70)
labels=f'<text x="{P(2.38,41.585)[0]:.0f}" y="{P(2.38,41.585)[1]:.0f}" class="rg">Serralada de Marina</text><text x="{P(2.56,41.665)[0]:.0f}" y="{P(2.56,41.665)[1]:.0f}" class="rg">Montnegre i el Corredor</text>'
boats=''.join(f'<g transform="translate({x},{y})"><path d="M-14 0 L14 0 L9 7 L-9 7 Z" fill="#fff"/><path d="M0 -26 L0 0 L13 -2 Z" fill="#ff8045"/><path d="M0 -22 L0 -2 L-10 -3 Z" fill="#fffdf7"/></g>' for x,y in [(760,820),(1080,700),(1330,560),(560,860),(1450,760)])
inner=open('hero_inner.txt').read(); vb=open('hero_vb.txt').read()
inset=f'''<defs><linearGradient id="fx" x1="0" x2="1"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><linearGradient id="fy" x1="0" y1="0" x2="0" y2="1"><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="mk1"><rect width="720" height="300" fill="url(#fx)"/></mask><mask id="mk2"><rect width="720" height="300" fill="url(#fy)"/></mask></defs>
<g mask="url(#mk1)"><g mask="url(#mk2)"><svg x="0" y="0" width="720" height="300" viewBox="{vb}" preserveAspectRatio="xMinYMin slice">{inner}</svg></g></g>
<text x="44" y="78" font-family="Georgia,serif" font-size="46" fill="#103548">Maresme <tspan fill="#e05a2b">Sí</tspan></text><text x="47" y="108" font-size="14" font-weight="700" letter-spacing="2.5" fill="#136563">COSTA DE BARCELONA</text>'''
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,sans-serif">
<defs><linearGradient id="sea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fd3d6"/><stop offset="1" stop-color="#3fa5b5"/></linearGradient>
<linearGradient id="land" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#f6ecd4"/><stop offset="1" stop-color="#efe2c2"/></linearGradient>
<style>.rg{{paint-order:stroke;stroke:#e9f3df;stroke-width:5px;font:italic 600 22px Georgia,serif;fill:#2f6b45;opacity:.75;letter-spacing:1px}}.rv{{font:italic 14px Georgia,serif;fill:#2f7f99}}.mk text{{pointer-events:none}}.mk:hover rect{{fill:#ff8045}}</style><filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#103548" flood-opacity=".25"/></filter><filter id="soft"><feGaussianBlur stdDeviation="14"/></filter></defs>
<rect width="{W}" height="{H}" fill="url(#land)"/>
<path d="{hills2}" fill="#7fbf8e" opacity=".55" filter="url(#soft)"/>
<path d="{hills}" fill="#a9d6a5" opacity=".6" filter="url(#soft)"/>
<path d="{sea}" fill="url(#sea)"/>
<path d="{d}" fill="none" stroke="#fff" stroke-width="6" opacity=".7" stroke-linejoin="round"/>
<path d="{d}" fill="none" stroke="#f3e3bd" stroke-width="12" opacity=".9" stroke-linejoin="round" transform="translate(-4,-6)"/>
<path d="{roadd}" fill="none" stroke="#d9573a" stroke-width="3" stroke-linejoin="round" opacity=".8"/>
{waves}
{river}
{mountains}
{inset}
{labels}
{boats}
{trees}
{icons}
<text x="1180" y="840" font-family="Georgia,serif" font-style="italic" font-size="38" fill="#ffffff" opacity=".85">Mar Mediterrània</text>
<g transform="translate(1490,640)" opacity=".8"><circle r="34" fill="none" stroke="#fff"/><path d="M0 -40 L6 0 L0 40 L-6 0 Z" fill="#fff"/><path d="M-40 0 L0 6 L40 0 L0 -6 Z" fill="#fff" opacity=".6"/><text y="-46" text-anchor="middle" fill="#fff" font-size="14">N</text></g>
<g font-size="13" font-weight="650" fill="#103548">{''.join(marks)}</g>
</svg>'''
open('map.svg','w').write(svg)
print('ok')
