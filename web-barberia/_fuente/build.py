# Genera web-barberia/ (web + reservas + imágenes + SEO) a partir de:
#  - _fuente/plantilla-web.html
#  - web-reservas/index.html (app de reservas, fuente de los datos)
# Uso: python3 -I build.py   (necesita Pillow y google-chrome para el prerender)
import re, os, io, json, base64, subprocess, shutil, html
from PIL import Image
DOMINIO = 'https://adrianbarber.netlify.app'   # cambiar por el dominio real
DEMO = True   # datos de ejemplo: los buscadores no indexan la web. Poner False con datos reales
RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
BASE=RAIZ+'/web-barberia'
SRC=RAIZ+'/web-reservas/index.html'
FUENTE=BASE+'/_fuente'
os.makedirs(BASE+'/img/barberos',exist_ok=True); os.makedirs(BASE+'/reservas',exist_ok=True)
s=open(SRC).read()
def blk(name,pat):
    m=re.search(pat,s,re.S); assert m,name; return m.group(0)
barb=blk('b',r'const DEF_BARBEROS=\[.*?\n\];')
# fotos a archivos
def foto(m):
    bid=m.group(1); data=base64.b64decode(m.group(2))
    im=Image.open(io.BytesIO(data)).convert('RGB'); im.save(f'{BASE}/img/barberos/{bid}.jpg',quality=82,optimize=True,progressive=True)
    return f"{{id:'{bid}',sede:'{m.group(3)}',foto:'img/barberos/{bid}.jpg',"
barb=re.sub(r"\{id:'([a-z0-9]+)',sede:'([a-z0-9]+)',foto:'data:image/jpeg;base64,([^']+)',",lambda m:foto(type('M',(),{'group':lambda self,i:[None,m.group(1),m.group(3),m.group(2)][i]})()),barb)
blocks=[barb,blk('s',r'const DEF_SERVICIOS=\[.*?\n\];'),blk('se',r'const DEF_SEDES=\[.*?\n\];'),blk('h',r'const DEF_HORARIO=\{[^\n]*\};'),blk('r',r"const DEF_RESENA='[^']*';"),blk('w',r"const DEF_WHATSAPP='[^']*';"),
        "const HERO='img/logo.webp';","const ICON='img/icono.webp';"]
# logo e iconos
logo=Image.open(RAIZ+'/web-reservas/logo-recortado.png').convert('RGBA')
h=logo.copy(); h.thumbnail((720,720)); h.save(BASE+'/img/logo.webp',quality=86)
em=logo.crop((0,0,logo.width,int(logo.height*0.8)))
i=em.copy(); i.thumbnail((120,120)); i.save(BASE+'/img/icono.webp',quality=88)
def cuadrado(sz,fondo=(18,17,16,255)):
    bg=Image.new('RGBA',(sz,sz),fondo); e=em.copy(); e.thumbnail((int(sz*.88),int(sz*.88)),Image.LANCZOS)
    bg.alpha_composite(e,((sz-e.width)//2,(sz-e.height)//2)); return bg
cuadrado(64).save(BASE+'/img/favicon.png'); cuadrado(180).convert('RGB').save(BASE+'/img/apple-touch-icon.png'); cuadrado(512).save(BASE+'/img/icon-512.png')
og=Image.new('RGBA',(1200,630),(18,17,16,255))
l=logo.copy(); l.thumbnail((560,560)); og.alpha_composite(l,((1200-l.width)//2,(630-l.height)//2)); og.convert('RGB').save(BASE+'/img/og.jpg',quality=85)
# datos para SEO
def js_list(code):  # convierte el literal JS sencillo a datos python
    t=re.sub(r"^const \w+=",'',code).rstrip(';')
    t=re.sub(r"([{,])\s*([a-zA-Z_]\w*)\s*:",r'\1"\2":',t); t=t.replace("'",'"')
    return json.loads(t)
sedes=js_list(blocks[2]); servicios=js_list(blocks[1])
horario=json.loads(re.sub(r'(\d+):',r'"\1":',blocks[3].split('=',1)[1].rstrip(';')))
dias=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
hm=lambda m:f'{m//60:02d}:{m%60:02d}'
ohs=[{"@type":"OpeningHoursSpecification","dayOfWeek":dias[int(d)],"opens":hm(t[0]),"closes":hm(t[1])} for d,ts in horario.items() for t in ts]
precios=[x['p'] for x in servicios]
zonas=', '.join(x['n'] for x in sedes)
ld={"@context":"https://schema.org","@graph":[{"@type":"Organization","@id":DOMINIO+"/#org","name":"Adrián Barber","url":DOMINIO+"/","logo":DOMINIO+"/img/icon-512.png"}]+[
  {"@type":"BarberShop","@id":f"{DOMINIO}/#sede-{x['id']}","name":f"Adrián Barber {x['n']}","parentOrganization":{"@id":DOMINIO+"/#org"},
   "image":DOMINIO+"/img/og.jpg","url":f"{DOMINIO}/#barberias","address":{"@type":"PostalAddress","streetAddress":x['dir'],"addressCountry":"ES"},
   "priceRange":f"{min(precios)}–{max(precios)} €","openingHoursSpecification":ohs,
   "potentialAction":{"@type":"ReserveAction","target":f"{DOMINIO}/reservas/#sede-{x['id']}"}} for x in sedes]}
ROBOTS='<meta name="robots" content="noindex">'
titulo=f"Adrián Barber · Barbería en {zonas} | Reserva tu cita online"
desc=f"Barbería Adrián Barber: cortes, degradados y barba a navaja desde {min(precios)} €. {len(sedes)} barberías ({zonas}). Elige barbero y hora y reserva tu cita online."
head=f'''<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMINIO}/">
<meta name="theme-color" content="#121110">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Adrián Barber">
<meta property="og:title" content="{html.escape(titulo)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{DOMINIO}/"><meta property="og:image" content="{DOMINIO}/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
'''+(ROBOTS if DEMO else f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>')
t=open(FUENTE+'/plantilla-web.html').read()
t=re.sub(r'<title>.*?</title>',lambda m:head,t,count=1,flags=re.S)
t=t.replace('/*DATOS*/','\n'.join(blocks))
t=t.replace('<img id="icono" alt="">','<img id="icono" src="img/icono.webp" alt="" width="44" height="38">')
t=t.replace('<img id="logo" alt="Logo de Adrián Barber">','<img id="logo" src="img/logo.webp" alt="Logo de Adrián Barber" width="440" height="397" loading="lazy">')
t=t.replace('<img src="${b.foto}" alt="${esc(b.n)}">','<img src="${b.foto}" alt="${esc(b.n)}" loading="lazy" width="40" height="40">')
t=t.replace('<img src="${b.foto}" alt="Foto de ${esc(b.n)}">','<img src="${b.foto}" alt="Foto de ${esc(b.n)}, barbero en Adrián Barber" loading="lazy" width="400" height="480">')
open(BASE+'/_previo.html','w').write(t)
# prerender: el contenido queda en el HTML aunque el buscador no ejecute JavaScript
out=subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--user-data-dir=/tmp/chprof-build','--virtual-time-budget=4000','--dump-dom','file://'+BASE+'/_previo.html'],capture_output=True,text=True,timeout=90).stdout
assert 'id="sedes"' in out and 'class="sede' in out, 'prerender falló'
open(BASE+'/index.html','w').write(out if out.lstrip().lower().startswith('<!doctype') else '<!DOCTYPE html>\n'+out)
os.remove(BASE+'/_previo.html')
# letras: una sola copia en fonts/, compartida por la web y las reservas
shutil.copytree(RAIZ+'/web-reservas/fonts',BASE+'/fonts',dirs_exist_ok=True)
assert 'url(fonts/' in s, 'faltan las letras en web-reservas/index.html'
r=s.replace('url(fonts/','url(../fonts/')
if DEMO: r=r.replace('<title>',ROBOTS+'\n<title>',1)
open(BASE+'/reservas/index.html','w').write(r)
open(BASE+'/robots.txt','w').write(f"User-agent: *\nAllow: /\n"+("" if DEMO else f"Sitemap: {DOMINIO}/sitemap.xml\n"))
open(BASE+'/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{DOMINIO}/</loc><priority>1.0</priority></url>\n  <url><loc>{DOMINIO}/reservas/</loc><priority>0.8</priority></url>\n</urlset>\n')
print('ok', os.path.getsize(BASE+'/index.html'))
