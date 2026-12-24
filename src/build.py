"""Builds every page of the Nexas Glass site.   python3 src/build.py
Contact details, domain and analytics live in src/config.json. Leave a value empty and it stays off the site."""
import json,os,re,html,hashlib,datetime,shutil,sys
S=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(S);sys.path.insert(0,S);sys.dont_write_bytecode=True
from content import *
C=json.load(open(S+'/config.json'));I=json.load(open(S+'/images.json'));BR=json.load(open(S+'/bricks.json'))
C['base']=C['base'].rstrip('/')+'/';C['whatsapp']=re.sub(r'\D','',C['whatsapp'])
SZ={'solid':('Solid brick','200 × 100 × 50 mm',43),'hollow':('Hollow block','190 × 190 × 80 mm',25),'half':('Half brick','100 × 100 × 50 mm',83),'special':('Ice Block','190 × 90 × 75 mm',50)}
E=lambda s:html.escape(s,quote=True)
h8=lambda f:hashlib.md5(open(O+'/'+f,'rb').read()).hexdigest()[:8]
PX={p['s']:p for p in P}
from PIL import Image
BS={b[0]:Image.open(f'{O}/assets/bricks/{b[0]}.webp').size for b in BR}

def pic(R,n,alt,sizes,eager=False,st=''):
    m=I[n];ss=lambda x:', '.join(f'{R}assets/img/{n}-{w}.{x} {w}w' for w in m['ws'])
    return f'<picture><source type="image/avif" srcset="{ss("avif")}" sizes="{sizes}"><img src="{R}assets/img/{n}-{m["ws"][min(1,len(m["ws"])-1)]}.webp" srcset="{ss("webp")}" sizes="{sizes}" width="{m["w"]}" height="{m["h"]}" alt="{E(alt)}"'+(' fetchpriority="high"' if eager else ' loading="lazy"')+' decoding="async"'+(f' style="{st}"' if st else '')+'></picture>'
def brick(R,i,alt='',lazy=True,ex=''):
    w,h=BS[i];return f'<img src="{R}assets/bricks/{i}.webp" width="{w}" height="{h}" alt="{E(alt)}"{" loading=lazy" if lazy else ""} decoding="async"{ex}>'
LOGO=open(S+'/logo.svg').read();inner=re.search(r'<svg[^>]*>(.*)</svg>',LOGO,re.S).group(1).replace('class="xb"','fill="@X@"')
inner=re.sub(r'\d+\.\d+',lambda m:('%.1f'%float(m.group())).rstrip('0').rstrip('.'),inner)
SPR=f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="nxg" gradientUnits="userSpaceOnUse" x1="210" y1="100" x2="300" y2="0"><stop offset="0" stop-color="#F0B27A"/><stop offset=".32" stop-color="#E58FAE"/><stop offset=".56" stop-color="#A99CEB"/><stop offset=".8" stop-color="#84C8E6"/><stop offset="1" stop-color="#8FC4B4"/></linearGradient></defs><symbol id="lg" viewBox="0 0 524 100">{inner}</symbol></svg>'
logo='<svg viewBox="0 0 524 100" aria-hidden="true"><use href="#lg"/></svg>'
ARW='<svg viewBox="0 0 18 14" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="%s"/></svg>'
AL,AR=ARW%'M17 7H1M7 1 1 7l6 6',ARW%'M1 7h16M11 1l6 6-6 6'
def dg(k):
    a,b,l='#C9DEFA','#1558C4','#7FB0F5';T='font-family="Hanken,sans-serif" font-size="11" fill="#0B1C38"'
    body={'toughened':f'<rect x="146" y="30" width="28" height="180" fill="{a}" stroke="{b}"/><path d="M151 30v180M169 30v180" stroke="{b}" stroke-dasharray="3 4"/><g {T}><text x="196" y="80">Surface in compression</text><text x="196" y="150">Core in tension</text></g><path d="M190 76h-18M190 146h-30" stroke="{b}"/>','laminated':f'<rect x="128" y="30" width="24" height="180" fill="{a}" stroke="{b}"/><rect x="153" y="30" width="8" height="180" fill="{l}"/><rect x="162" y="30" width="24" height="180" fill="{a}" stroke="{b}"/><g {T}><text x="208" y="70">Glass</text><text x="208" y="124">Interlayer</text><text x="208" y="178">Glass</text></g><path d="M202 66h-18M202 120h-44M202 174h-62" stroke="{b}"/>','dgu':f'<rect x="112" y="30" width="18" height="180" fill="{a}" stroke="{b}"/><rect x="186" y="30" width="18" height="180" fill="{a}" stroke="{b}"/><path d="M130 30h56v14h-56zM130 196h56v14h-56z" fill="{b}"/><g {T}><text x="158" y="124" text-anchor="middle">Air or gas</text><text x="224" y="42">Spacer and seal</text><text x="224" y="124">Inner pane</text><text x="34" y="124">Outer pane</text></g><path d="M218 38h-34M218 120h-14M96 120h16" stroke="{b}"/>'}[k]
    return f'<svg class="dg" viewBox="0 0 320 240" role="img" aria-label="Cross-section of {k.upper() if k=="dgu" else k} glass"><rect width="320" height="240" fill="#EDF3FC"/>{body}</svg>'

NAV={'studio':[('#finishes','Collection'),('/seamless-luxury/','Windows and doors'),('#bricks','Glass bricks'),('#rooms','Rooms'),('#builder','Wall builder'),('#process','Process')],'corp':[('#products','Glass'),('/corporate/windows/','Windows and doors'),('#applications','Applications'),('#process','How we work'),('#estimate','Estimate'),('#guides','Guides')]}
def spr(k):return SPR.replace('@X@','url(#nxg)' if k=='studio' else '#2F7BEE')
def page(path,title,desc,body,R,kind='studio',home=False,over=False,ld=(),og='og-studio',scripts='',index=True,bodyR=None,nav=None):
    url=C['base']+path;hb='' if home else (R+'corporate/' if kind=='corp' else R)
    nav=''.join(f'<a href="{h}">{t}</a>' for h,t in nav) if nav else ''.join(f'<a href="{R+h[1:] if h[0]=="/" else hb+h}">{t}</a>' for h,t in NAV[kind])
    tag='<span class="tagc">Corporate</span>' if kind=='corp' else ''
    cross=f'<a href="{R}corporate/">For builders and contractors</a>' if kind=='studio' else f'<a href="{R or "./"}">Nexas Glass for interiors</a>'
    org={'@type':'Organization','@id':C['base']+'#org','name':'Nexas Glass','url':C['base'],'logo':C['base']+'assets/icon-512.png','description':'Supplier of glass bricks, specialised glass and processed glass for interiors and buildings in India.','areaServed':'IN'}
    if C['email']:org['email']=C['email']
    if C['whatsapp']:org['contactPoint']={'@type':'ContactPoint','contactType':'sales','telephone':'+'+C['whatsapp'],'areaServed':'IN'}
    if C['address']:org['address']=C['address']
    sa=[x for x in(C['instagram'],C['linkedin']) if x]
    if sa:org['sameAs']=sa
    J=json.dumps({'@context':'https://schema.org','@graph':[org]+list(ld)},ensure_ascii=False).replace('</','<\\/')
    nx=json.dumps({'R':R,'kind':kind,'wa':C['whatsapp'],'bricks':{b[0]:[b[1],SZ[b[2]][1],b[3],b[2]] for b in BR},'fin':FIN},ensure_ascii=False,separators=(',',':'))
    ga=f'<script async src="https://www.googletagmanager.com/gtag/js?id={C["google_tag"]}"></script><script>window.dataLayer=[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{C["google_tag"]}")</script>' if C['google_tag'] else ''
    HI='Hi Nexas Glass, I would like to discuss a glass requirement.'
    hm=(R+'corporate/' if kind=='corp' else R) if not home else './'
    con=(f'<a href="#" data-wa="{HI}">WhatsApp</a>'+(f'<a href="mailto:{E(C["email"])}">{E(C["email"])}</a>' if C['email'] else '')+(f'<a href="{E(C["instagram"])}" rel="noopener">Instagram</a>' if C['instagram'] else '')+(f'<a href="{E(C["linkedin"])}" rel="noopener">LinkedIn</a>' if C['linkedin'] else '')+(f'<p class="sm" style="padding-top:8px">{E(C["address"])}</p>' if C['address'] else ''))
    pl=lambda g:''.join(f'<a href="{R}products/{p["s"]}/">{p["n"]}</a>' for p in P if p['g']==g)
    gd=''.join(f'<a href="{R}guides/{g["s"]}/">{g["t"]}</a>' for g in G)
    fcols=(f'<div><h2>Collection</h2>{pl("studio")}</div><div><h2>Plan</h2><a href="{hb}#builder">Wall builder</a><a href="{hb}#estimate">Panel estimator</a><a href="{hb}#rooms">Rooms</a><a href="{hb}#process">Process</a></div><div><h2>More from Nexas</h2><a href="{R}seamless-luxury/">Seamless Luxury windows and doors</a>{cross}</div>' if kind=='studio' else f'<div><h2>Products</h2>{pl("corp")}</div><div><h2>Guides</h2>{gd}</div><div><h2>Company</h2><a href="{R}corporate/profile/">Company profile</a><a href="{R}corporate/windows/">Windows and doors</a><a href="{hb}#process">How we work</a><a href="{hb}#estimate">Estimate</a>{cross}</div>')
    H=f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{"index,follow,max-image-preview:large" if index else "noindex"}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Nexas Glass"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="{E(title.replace(" | Nexas Glass",""))}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{C["base"]}assets/img/{og}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{"#0D0A08" if kind=="studio" else "#FFFFFF"}">
<link rel="icon" href="{R}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{R}assets/icon-180.png"><link rel="manifest" href="{R}site.webmanifest">
{"".join(f'<link rel="preload" href="{R}assets/fonts/{x}.woff2" as="font" type="font/woff2" crossorigin>' for x in(("forum","jost") if kind=="studio" else ("hanken",)))}
<link rel="stylesheet" href="{R}assets/css/site.css?v={h8("assets/css/site.css")}">
<script type="application/ld+json">{J}</script>{ga}
</head>
<body class="{"studio dk" if kind=="studio" else "corp"}{" over" if over else ""}">
{spr(kind)}<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="w"><a class="logo" href="{hm}" aria-label="Nexas Glass {"Corporate " if kind=="corp" else ""}home">{logo}{tag}</a><nav aria-label="Main">{nav}</nav><a class="b" href="#enquire">Enquire<span class="cnt" hidden></span></a><button class="mb" aria-label="Open menu" aria-expanded="false"><i></i></button></div></header>
<div class="mn" role="dialog" aria-modal="true" aria-label="Menu" data-lenis-prevent hidden><div class="mt"><span class="logo">{logo}{tag}</span><button type="button">Close</button></div><div class="big">{nav}<a href="#enquire">Enquire</a></div><div class="row"><a class="b" href="#" data-wa="{HI}">Chat on WhatsApp</a></div></div>
<main id="main">
{body}
</main>
<footer class="ft"><div class="w"><div class="lg">{logo}</div>
<div class="fc">{fcols}<div><h2>Contact</h2>{con}<a href="#enquire">Enquiry form</a></div></div>
<div class="fl"><span>© {datetime.date.today().year} Nexas Glass</span><span>Interiors shown are design visualisations and representative photography.</span></div></div></footer>
<div class="bar"><a href="#" data-wa="{HI}">WhatsApp</a><a href="#enquire">Enquire<span class="cnt" hidden></span></a></div>
<div class="toast" id="toast" role="status"></div>
<script>window.NX={nx}</script>
<script src="{R}assets/js/lenis.min.js" defer></script>{scripts}<script src="{R}assets/js/site.js?v={h8("assets/js/site.js")}" defer></script>
</body>
</html>
'''
    if bodyR:H=H.replace('href="'+R,'href="'+bodyR)
    f=O+'/'+path+('index.html' if not path.endswith('.html') else '');os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf-8').write(H)
FIN=[['Fluted','Ribbed glass bends the room into soft vertical bands. Light passes and detail goes.','textured-fluted-glass','fluted glass'],['Frosted','An even haze. Bright rooms stay bright, and nobody can see in.','textured-fluted-glass','textured glass'],['Dichroic','Colour that moves as you do. Drag slowly and watch it change.','dichroic-glass','dichroic glass'],['Glass brick','Each block holds its own small, bent picture of the room.','glass-bricks','glass bricks'],['One-way','From the bright side, the room looks back at itself.','one-way-vision-glass','one-way glass']]

def roles(id,L):
    t=''.join(f'<button type="button" role="tab" id="{id}t{i}" aria-controls="{id}p{i}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{r[0]}</button>' for i,r in enumerate(L))
    p=''.join(f'<div class="rp" role="tabpanel" id="{id}p{i}" aria-labelledby="{id}t{i}"{"" if i==0 else " hidden"}><div><h3 class="h3">{r[2]}</h3><p class="lead">{r[3]}</p><a class="b" href="#enquire" data-role-go="{r[1]}">Start an enquiry</a></div><div><h4>What we help with</h4><ul class="li">{"".join(f"<li>{x}</li>" for x in r[4])}</ul></div><div><h4>What to send us</h4><ul class="li">{"".join(f"<li>{x}</li>" for x in r[5])}</ul></div></div>' for i,r in enumerate(L))
    return f'<div class="tabs" role="tablist" aria-label="Choose your role">{t}</div>{p}'
def est(R):
    return '''<div class="est"><div class="eo"><div class="f"><span class="lb2">Glass type</span><div class="ch" id="eY" role="group" aria-label="Glass type"><button type="button" aria-pressed="true" data-v="Toughened">Toughened</button><button type="button" aria-pressed="false" data-v="Laminated">Laminated</button><button type="button" aria-pressed="false" data-v="DGU">DGU</button><button type="button" aria-pressed="false" data-v="Decorative">Decorative</button></div></div>
<div class="fg2"><div class="f"><label for="eW">Panel width (mm)</label><input id="eW" type="number" inputmode="numeric" min="50" value="1200"></div><div class="f"><label for="eH">Panel height (mm)</label><input id="eH" type="number" inputmode="numeric" min="50" value="2100"></div><div class="f"><label for="eQ">Number of panels</label><input id="eQ" type="number" inputmode="numeric" min="1" value="10"></div><div class="f"><label for="eT" id="eTl">Thickness (mm)</label><select id="eT"></select></div></div></div>
<div class="eo"><div class="res" aria-live="polite"><div><b id="rA">25.2</b><span>square metres<br><span id="rF">271.3 sq ft</span></span></div><div><b id="rK">756</b><span>kg, approximate<br><span id="rP">75.6 kg per panel</span></span></div></div><div class="row"><button type="button" class="b" id="eAdd">Add to enquiry</button><a class="b ln" id="eWa" href="#" target="_blank" rel="noopener">Send on WhatsApp</a></div><p class="sm">Based on 2.5 kg per m² for each millimetre of glass. DGU weight leaves out the spacer and sealant. For planning only.</p></div></div>'''
def faq(L):return '<div class="faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in L)+'</div>'
def guides(R,skip=None):return '<div class="gl">'+''.join(f'<a href="{R}guides/{g["s"]}/"><div><h3 class="h3">{g["t"]}</h3><p class="sm" style="margin-top:8px">{g["i"]}</p></div><span class="sm">Read</span></a>' for g in G if g['s']!=skip)+'</div>'
def enquiry(kind,h='Tell us about the project',chips=None):
    ch=''.join(f'<button type="button" aria-pressed="false" data-add="{p["n"]}">{p["n"]}</button>' for p in [{'n':c} for c in chips or []] or [x for x in P if x['g']==kind]+[{'n':'Partition or shower glass'}]*(kind=='studio')+[{'n':'Not sure yet'}])
    R0=['Architect','Interior designer','Hospitality team','Homeowner','Builder or developer','Contractor or facade firm','Fabricator or dealer','Other']
    if kind=='corp':R0=R0[4:7]+R0[:4]+['Other']
    cat={'studio':[('Ask for the glass brick catalogue','Hi Nexas Glass, please share your glass brick and decorative glass catalogue.')],'corp':[('Ask for the project glass catalogue','Hi Nexas Glass, please share your project glass catalogue (toughened, laminated, DGU, railings, partitions, facade).'),('Ask for trade sizes and prices','Hi Nexas Glass, please share your standard sizes and trade price list.')]}[kind]
    if chips:cat=[('Ask for the brochure','Hi Nexas, please share your windows and doors brochure.'),('Book a site measurement','Hi Nexas, I would like to book a site visit and measurement for windows and doors.')]
    return f'''<section class="s dk" id="enquire" aria-labelledby="eqh"><div class="w eq"><div class="eql"><h2 class="h2" id="eqh">{h}</h2><p class="lead">Rough sizes and a photo are enough to start. Your message opens in WhatsApp, where you can attach drawings before you send it.</p><div>{"<br>".join(f'<a class="lk" href="#" data-wa="{m}">{t}</a>' for t,m in cat)}</div><div id="slw" hidden><p style="margin-bottom:8px">In your enquiry</p><ul class="sl" id="sl"></ul></div></div>
<div><form id="ef" novalidate><div class="fg2 enqf"><div class="f"><label for="fN">Your name</label><input id="fN" autocomplete="name" required aria-describedby="fE"></div><div class="f"><label for="fC">Company or studio</label><input id="fC" autocomplete="organization"></div><div class="f"><label for="fR">You are</label><select id="fR">{"".join(f"<option>{r}</option>" for r in R0)}</select></div><div class="f"><label for="fL">Project city</label><input id="fL" autocomplete="address-level2"></div><div class="f fu"><span class="lb2" style="margin-bottom:12px">Interested in</span><div class="ch" role="group" aria-label="Interested in">{ch}</div></div><div class="f"><label for="fQ">Size or quantity</label><input id="fQ" placeholder="3 × 2.4 m wall, or 40 panels"></div><div class="f"><label for="fT">Timeline</label><select id="fT"><option>Exploring options</option><option>Quote needed now</option><option>Within 1 month</option><option>1 to 3 months</option><option>Later than 3 months</option></select></div><div class="f fu"><label for="fM">Anything else</label><textarea id="fM"></textarea></div></div><div class="row" style="margin-top:28px"><button class="b" type="submit">Send enquiry on WhatsApp</button><span class="err" id="fE" hidden>Please add your name so we know who to reply to.</span></div></form>
<div class="ok" id="ok" hidden><p>Your enquiry is ready in WhatsApp. If it did not open, use the buttons below.</p><pre id="okT" data-lenis-prevent></pre><div class="row"><a class="b" id="okA" href="#" target="_blank" rel="noopener">Open WhatsApp</a><button type="button" class="b ln" id="okC">Copy message</button></div></div></div></div></section>'''
def rnav(i,l):return f'<div class="rnav" data-for="{i}"><button type="button" aria-label="Previous {l}">{AL}</button><button type="button" aria-label="Next {l}">{AR}</button></div>'
COL={'clear':('Clear','#E9F0EE'),'blue':('Blue','#1C47C9'),'green':('Green','#2E8B2E'),'yellow':('Yellow','#E6B91E'),'orange':('Orange','#E07A1F'),'red':('Red','#C8202B'),'black':('Black','#1A1A1A'),'white':('White','#FAFAFA')}
LO=["super-clear","rock-blue","clear-orange","lattice-block","cloud-white","clear-red","tropical-green","line-block","clear-yellow","midnight-black"]
def library(R):
    bs=sorted(BR,key=lambda b:LO.index(b[0]) if b[0] in LO else 99);c=''
    for k,(i,n,f,kg,co,_) in enumerate(bs):
        l,s,m=SZ[f];c+=f'<article class="bk{" x" if k>9 else (" x8" if k>7 else "")}" data-f="{"half" if f=="special" else f}" data-c="{co}"><div class="ph">{brick(R,i,n+", "+l.lower())}</div><h3>{n}</h3><p>{s}<br>{kg:.2f} kg, about {m} per m²</p><button type="button" class="add" data-brick="{i}" aria-pressed="false">Shortlist</button></article>'
    ff=''.join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if v=="all" else "false"}">{t}</button>' for v,t in(('all','All formats'),('solid','Solid'),('hollow','Hollow'),('half','Half and special')))
    fc='<button type="button" data-v="all" aria-pressed="true">All colours</button>'+''.join(f'<button type="button" data-v="{v}" aria-pressed="false"><i style="background:{h}"></i>{t}</button>' for v,(t,h) in COL.items())
    return f'<div class="flt"><div class="fg" role="group" aria-label="Format" data-k="f">{ff}</div><div class="fg" role="group" aria-label="Colour" data-k="c">{fc}</div></div><p class="vh" id="libC" aria-live="polite"></p><div class="lib" id="lib">{c}</div><div class="row" style="margin-top:44px;justify-content:space-between"><button type="button" class="b" id="libAll">Show all 35 bricks</button><p class="sm" style="max-width:56ch">Pieces per m² assume 10 mm joints. Colour and texture vary slightly between batches, so ask for a sample before you specify.</p></div>'
def studio_js(R):return f'<script src="{R}assets/js/studio.js?v={h8("assets/js/studio.js")}" defer></script>'
ldfaq=lambda L:{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in L]}
crumb=lambda L:{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':C['base']+u} for i,(n,u) in enumerate(L)]}
site={'@type':'WebSite','@id':C['base']+'#site','name':'Nexas Glass','url':C['base'],'inLanguage':'en-IN','publisher':{'@id':C['base']+'#org'}}

# ---------------- Studio (home)
R=''
hero_pre='<section class="hero" aria-labelledby="h1">'+pic(R,'hero','Fluted, dichroic, amber and mirrored glass panels standing in warm sunlight','100vw',True)
card=lambda p,sz:f'<a href="products/{p["s"]}/"><div class="im">{pic(R,p["img"],p["alt"],sz)}</div><h3 class="h3">{p["n"]}</h3><p class="sm">{p["i"]}</p></a>'
rooms=[('blockcorridor','Curved glass block wall along a residential corridor','Homes','A hollow-block curve carries daylight deep into the plan and keeps the hallway private.','glass-bricks','Glass bricks'),('retail','Iridescent glass wall behind a retail counter','Retail','Dichroic panels change with every step a customer takes towards the counter.','dichroic-glass','Dichroic glass'),('goldswirl-wide','Backlit decorative glass wall in a private lounge','Lounges','Backlit pattern does the work of artwork, wallpaper and lighting in a single wall.','decorative-glass','Decorative glass'),('stained','Printed glass panels casting patterns on a timber floor','Public spaces','Printed and coloured panels throw their design across the floor as the sun moves.','decorative-glass','Custom glass')]
scene=lambda a,b,c,d,e,f:f'<article class="sc"><div class="tx"><h3 class="h2">{c}</h3><p class="lead">{d}</p><a class="lk" href="products/{e}/">{f}</a></div><div class="im">{pic(R,a,b,"(max-width:800px) 86vw, 62vw")}</div></article>'
body=f'''{hero_pre}<div class="w"><h1 class="h1" id="h1">See what glass can do</h1><div class="ft2"><p class="lead">Glass bricks, fluted, dichroic and decorative glass for homes, hotels, shops and offices. Supplied across India.</p><div class="row"><a class="b" href="#bricks">Explore the bricks</a><a class="b ln" href="#enquire">Enquire</a></div></div></div></section>

<section class="dk" aria-labelledby="lth" id="look"><div class="lt-stage" id="lt">{pic(R,'lobby','Hotel lobby with a curved stone desk, seen through a movable pane of glass','100vw')}</div><div class="w" style="padding-bottom:clamp(72px,9vw,150px)"><div class="lt-ctl"><div><h2 class="vh" id="lth">Look through each glass finish</h2><div class="fin" role="group" aria-label="Glass finish">{''.join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}">{f[0]}</button>' for i,f in enumerate(FIN))}</div></div><div><label for="ltR">Drag the pane across the room</label><input type="range" id="ltR" min="0" max="100" value="62"><p class="lead" id="ltT" aria-live="polite" style="margin:12px 0 8px;min-height:4.5em">{FIN[0][1]}</p><a class="lk" id="ltA" href="products/{FIN[0][2]}/">About {FIN[0][3]}</a></div></div></div></section>

<section class="s" aria-label="About Nexas Glass"><div class="w"><p class="say">Glass holds light the way stone holds weight. Nexas helps architects, designers and homeowners choose it, source it and have it made.</p></div></section>

<section class="s fr" id="finishes" aria-labelledby="fih"><div class="w"><div class="top"><h2 class="h2" id="fih">The collection</h2>{rnav('r1','glass')}</div></div><div class="rail" id="r1">{''.join(card(p,'(max-width:700px) 78vw, 27vw') for p in P if p['g']=='studio')}</div></section>

<section id="rooms" aria-labelledby="aph"><div class="w s" style="padding-bottom:clamp(36px,5vw,84px)"><h2 class="h2" id="aph">Where it changes a room</h2></div><div class="scn">{''.join(scene(*x) for x in rooms)}</div></section>

<section class="dk" id="bricks" aria-labelledby="brh"><div class="w s" style="padding-bottom:clamp(40px,5vw,80px)"><div class="top"><h2 class="h2" id="brh">Thirty-five glass bricks</h2><p class="lead">Move across the wall to light them. The full range, with sizes and weights, is just below.</p></div><div class="lb" id="lb"><div class="glow"></div><div class="lw">{''.join(brick(R,i,'',True,f' data-id="{i}" draggable="false"') for i in ["super-clear","rock-blue","cloud-dark-blue","aqua-green","tropical-green","clear-yellow","rock-yellow","cloud-white","clear-orange","rock-orange","cloud-orange","clear-red","rock-red","midnight-black","cloud-black","clear-rock","cloud-blue","cloud-yellow"])}</div></div><div class="rd"><span id="lbN"><b>Rock Blue Brick</b>, 200 × 100 × 50 mm, 2.41 kg</span><span>Move to light the wall</span></div></div></section>
<section class="s" aria-label="Brick library" style="padding-top:clamp(56px,6vw,96px)"><div class="w">{library(R)}</div></section>

<section class="s dk2" id="builder" aria-labelledby="wbh"><div class="w"><div class="top"><h2 class="h2" id="wbh">Plan it here</h2><p class="lead">Paint a brick wall or size up glass panels, then send the numbers with your enquiry.</p></div>
<div class="tabs" role="tablist" aria-label="Planning tools"><button type="button" role="tab" id="tb1" aria-controls="tp1" aria-selected="true" data-hash="builder">Brick wall</button><button type="button" role="tab" id="tb2" aria-controls="tp2" aria-selected="false" tabindex="-1" data-hash="estimate">Glass panels</button></div>
<div id="tp1" role="tabpanel" aria-labelledby="tb1"><div class="wb"><div><div class="wall" id="wall" role="group" aria-label="Brick wall. Use arrow keys to move and Enter to paint."></div><div class="pal" id="pal" role="group" aria-label="Choose a brick"></div></div>
<div class="wbs"><div><h3 class="h3" id="wS">Super Clear Brick</h3><p class="sm" style="margin-top:6px">Tap or drag on the wall to paint.</p></div><div class="sl2 f"><div><label for="wC">Width</label><input type="range" id="wC" min="6" max="20" value="12"></div><div><label for="wR">Height</label><input type="range" id="wR" min="3" max="12" value="6"></div></div><div class="pat"><button type="button" data-pt="amber">Amber</button><button type="button" data-pt="quiet">Quiet</button><button type="button" data-pt="fade">Spectrum</button><button type="button" data-pt="stripe">Stripes</button><button type="button" data-pt="fill">Fill</button><button type="button" data-pt="clear">Clear</button></div>
<div><div class="tot"><div><b id="wN">72</b><span>bricks</span></div><div><b id="wK">0</b><span>kg of glass</span></div><div><b id="wA">0</b><span>m²</span></div></div><p class="sm" id="wD" style="margin-top:12px"></p></div><div class="bom" data-lenis-prevent><table><tbody id="bom"></tbody></table></div><div class="row"><button type="button" class="b" id="wAdd">Add to enquiry</button><button type="button" class="b ln" id="wPic">Share as picture</button></div><p class="sm">Weight is glass only. Support and installation must be confirmed for your project.</p></div></div></div>
<div id="tp2" role="tabpanel" aria-labelledby="tb2" hidden>{est(R)}</div></div></section>

<section class="s fr" aria-labelledby="roh"><div class="w"><div class="top"><h2 class="h2" id="roh">Who are you planning for?</h2></div>{roles('ro',RS)}</div></section>

<section class="s" id="process" aria-labelledby="prh"><div class="w"><div class="top"><h2 class="h2" id="prh">From a picture to a finished wall</h2></div><ol class="st"><li><h3>Share the brief</h3><p class="sm">Drawings, a reference image or a description, with the city and timeline.</p></li><li><h3>Choose and sample</h3><p class="sm">We shortlist suitable glass and send samples or detailed photos where available.</p></li><li><h3>Check and quote</h3><p class="sm">Sizes, quantities and logistics are checked before you get a clear quote.</p></li><li><h3>Make</h3><p class="sm">Cutting, toughening, laminating or sourcing, coordinated to your schedule.</p></li><li><h3>Deliver</h3><p class="sm">Packed for transit and sent to site, with one contact throughout.</p></li></ol></div></section>

<section class="wdw" aria-labelledby="wdh">{pic(R,'lux-room','Living room at dusk with slim aluminium sliding doors open to a lake','100vw')}<div class="w"><div><h2 class="h2" id="wdh">Seamless Luxury</h2><p class="lead">Slim aluminium windows and doors that leave the view alone.</p></div><a class="b" href="seamless-luxury/">Open the brochure</a></div></section>
<section class="s fr" aria-labelledby="cmh"><div class="w cm"><div class="im">{pic(R,'amberrooms','Sequence of textured glass partitions glowing amber','(max-width:800px) 92vw, 50vw',st='object-position:50% 40%')}</div><div class="eql"><h2 class="h2" id="cmh">Bring a picture. We will find the glass.</h2><p class="lead">A hotel you stayed in, a page from a magazine, a sketch on a napkin. Send it with a rough size and we will tell you which glass comes closest and what is feasible.</p><a class="b" href="#" data-wa="Hi Nexas Glass, I have a reference image I would like you to look at.">Send a picture</a></div></div></section>

<section class="s" id="questions" aria-labelledby="qh"><div class="w two"><h2 class="h2" id="qh">Questions</h2>{faq(FS)}</div></section>
<div class="xl"><div class="w"><p class="lead">Buying glass for a building or a site?</p><a class="lk" href="corporate/">Go to Nexas Corporate</a></div></div>
{enquiry('studio','Tell us what you are imagining')}'''
page('','Glass bricks, fluted, dichroic and decorative glass | Nexas Glass','Glass bricks in 35 designs, fluted, dichroic, one-way and decorative glass for homes, hotels, shops and offices. Design a wall online. Supplied across India.',body,R,home=True,over=True,ld=[site,ldfaq(FS)],scripts=studio_js(R))

# ---------------- Corporate
R='../'
capps=[('tower','Residential tower under construction','Residential towers','Windows, balcony railings and bathroom glass, supplied floor by floor.'),('partition','Glass-walled meeting room','Offices','Cabins, meeting rooms and frameless doors.'),('install','Crew installing glass on a steel frame, seen from below','Commercial facades','DGU and laminated packages for facade contractors.'),('railing','Staircase with a glass balustrade','Stairs and balconies','Railings sized for the location, with fittings.'),('windows','Living room with tall windows','Homes and villas','Large windows and sliding doors with insulated glass.'),('shower','Bathroom with a glass shower','Hotels and bathrooms','Shower enclosures repeated across rooms.')]
pc=lambda p:f'<article><a href="{R}products/{p["s"]}/"><div class="im">{dg(p["dg"]) if p.get("dg") else pic(R,p["img"],p["alt"],"(max-width:700px) 78vw, 31vw")}</div><h3 class="h3">{p["n"]}</h3></a><p class="sm">{p["i"]}</p><button type="button" class="add" data-add="{p["n"]}" aria-pressed="false">Add to enquiry</button></article>'
cp=[p for p in P if p['g']=='corp']
body=f'''<section class="ch1" aria-labelledby="h1"><div class="w"><h1 class="h1" id="h1">Glass for whole buildings</h1><div class="sub"><p class="lead">Toughened, laminated and double-glazed glass, railings, partitions and facades, processed to your drawing. For builders, contractors, architects and fabricators.</p><div class="row"><a class="b" href="#enquire">Request a quote</a><a class="b ln" href="#estimate">Estimate area and weight</a></div></div></div><div class="im wide">{pic(R,'curtainwall','Curved glass curtain wall against a pale sky','100vw',True)}</div></section>

<section class="s" id="products" aria-labelledby="pdh"><div class="w"><div class="top"><h2 class="h2" id="pdh">Project glass</h2><p class="lead">Each one can be cut, edged and drilled to your drawing. Thickness, standards and scope are confirmed with every quote.</p></div><div class="pg">{''.join(pc(p) for p in cp)}</div></div></section>

<section class="s" aria-labelledby="wbh" style="padding-top:0"><div class="w"><div class="top"><h2 class="h2" id="wbh">Windows, doors and the company behind them</h2></div><div class="brs"><a href="windows/"><div class="im">{pic(R,'room-day','Bright living room with tall sliding doors facing a lake','(max-width:700px) 92vw, 46vw')}</div><h3 class="h3">The science of window making</h3><p class="sm">uPVC windows and doors for monsoon, wind, heat and noise.</p></a><a href="profile/"><div class="im">{pic(R,'villa-day','Modern white villa with full-width glass doors facing a pool','(max-width:700px) 92vw, 46vw')}</div><h3 class="h3">Company profile</h3><p class="sm">Our product series, engineering and finishes.</p></a></div></div></section>

<section class="s fr" aria-labelledby="roh"><div class="w"><div class="top"><h2 class="h2" id="roh">Built around how you buy</h2></div>{roles('ro',RC)}</div></section>

<section class="s" id="applications" aria-labelledby="aph"><div class="w"><div class="top"><h2 class="h2" id="aph">Where our glass goes</h2>{rnav('r1','application')}</div></div><div class="rail" id="r1">{''.join(f'<div><div class="im">{pic(R,a,b,"(max-width:700px) 78vw, 27vw")}</div><h3 class="h3">{c}</h3><p class="sm">{d}</p></div>' for a,b,c,d in capps)}</div></section>

<section class="s dk" id="process" aria-labelledby="prh"><div class="w"><div class="top"><h2 class="h2" id="prh">From drawing to dispatch</h2><p class="lead">The same six steps for every order, with one contact from first message to delivery.</p></div><ol class="st six"><li><h3>Share the requirement</h3><p class="sm">Drawings, a BOQ, a window schedule or a photo.</p></li><li><h3>Technical review</h3><p class="sm">Glass type, thickness, processing and fittings are checked against the use.</p></li><li><h3>Quote and samples</h3><p class="sm">A line-item quote with lead times. Samples where available.</p></li><li><h3>Order and schedule</h3><p class="sm">Sizes and quantities confirmed, with delivery split by floor or phase.</p></li><li><h3>Processing and checks</h3><p class="sm">Cut, edged, drilled, toughened, laminated or assembled, then inspected.</p></li><li><h3>Packing and dispatch</h3><p class="sm">Labelled, protected and coordinated with your site team.</p></li></ol></div></section>

<section class="s dk2" aria-labelledby="cph"><div class="w two"><div class="im pph">{pic(R,'fabrication','Technician in safety gear guiding a sheet of glass through a workshop','(max-width:900px) 92vw, 38vw',st='object-position:40% 40%')}</div><div><h2 class="h2" id="cph" style="margin-bottom:44px">One order for all the processing</h2><dl class="cap"><div><dt>Cutting</dt><dd>Straight, shaped and template cuts.</dd></div><div><dt>Edge work</dt><dd>Flat polish, pencil and bevel.</dd></div><div><dt>Drilling and notching</dt><dd>For patch fittings, hinges and handles.</dd></div><div><dt>Toughening</dt><dd>Safety glass for doors, showers and railings.</dd></div><div><dt>Lamination</dt><dd>For railings, overhead and acoustic glass.</dd></div><div><dt>DGU assembly</dt><dd>Insulated units made to the opening.</dd></div><div><dt>Schedule tracking</dt><dd>By line item, floor and phase.</dd></div><div><dt>Packing and dispatch</dt><dd>Protected and labelled for site.</dd></div></dl></div></div></section>

<section class="s lt2" id="estimate" aria-labelledby="esh"><div class="w"><div class="top"><h2 class="h2" id="esh">Area and weight, worked out</h2><p class="lead">Enter your panel sizes for handling and transport planning, then send them for a price.</p></div>{est(R)}</div></section>

<section class="s dk" aria-labelledby="sth"><div class="w two" style="align-items:center"><div class="eql"><h2 class="h2" id="sth">For the wall everyone photographs</h2><p class="lead">Lobbies, sales galleries and clubhouses often need one memorable piece. The interiors range has 35 glass bricks, plus dichroic, fluted and decorative glass.</p><div><a class="b" href="{R}">See the interiors range</a></div></div><div class="bs">{''.join(brick(R,i,next(b[1] for b in BR if b[0]==i)) for i in ["super-clear","cloud-blue","clear-yellow","rock-red","tropical-green","clear-orange","cloud-white","rock-blue","midnight-black","cloud-orange"])}</div></div></section>

<section class="s fr" id="guides" aria-labelledby="gdh"><div class="w two"><div><h2 class="h2" id="gdh" style="margin-bottom:40px">Guides</h2>{guides(R)}</div><div><h2 class="h2" style="margin-bottom:40px">Questions</h2>{faq(FC)}</div></div></section>
{enquiry('corp','Send us your requirement')}'''
page('corporate/','Toughened, laminated and DGU glass for projects | Nexas Glass','Processed glass for builders, contractors and facade firms: toughened, laminated, DGU, railings, partitions and facades, made to your drawing.',body,R,'corp',home=True,ld=[crumb([('Nexas Glass',''),('Corporate','corporate/')]),ldfaq(FC)],og='og-corporate')

# ---------------- Products
R='../../'
for p in P:
    k=p['g'];up=('Studio','') if k=='studio' else ('Corporate','corporate/')
    li=lambda L:'<ul class="li">'+''.join(f'<li>{x}</li>' for x in L)+'</ul>'
    rel=[x for x in P if x['g']==k and x is not p];ix=[x for x in P if x['g']==k].index(p);rel=(rel[ix:]+rel[:ix])[:5]
    lib=f'<section class="s fr" aria-labelledby="lbh"><div class="w"><div class="top"><h2 class="h2" id="lbh">The full range</h2></div>{library(R)}</div></section>' if p['s']=='glass-bricks' else ''
    fig=f'<div class="two" style="align-items:stretch;margin-top:clamp(28px,4vw,64px)"><div class="im" style="min-height:300px">{dg(p["dg"])}</div><div class="im" style="max-height:640px">{pic(R,p["img"],p["alt"],"(max-width:900px) 92vw, 56vw",True)}</div></div>' if p.get('dg') else ''
    m=I[p['img']];tall=m['h']>m['w']
    if not fig and tall:
        hero=f'<div class="two"><div><h1 class="h1" id="h1" style="font-size:clamp(46px,6.4vw,112px)">{p["n"]}</h1><p class="lead" style="margin:28px 0">{p["i"]}</p><div class="row"><a class="b" href="#enquire">Request a quote</a><button type="button" class="b ln" data-add="{p["n"]}" aria-pressed="false">Add to enquiry</button></div></div><div class="im" style="{"max-width:520px" if m["w"]<500 else ""}">{pic(R,p["img"],p["alt"],"(max-width:900px) 92vw, 54vw",True,"max-height:86vh")}</div></div>'
    else:
        hero=f'<h1 class="h1" id="h1">{p["n"]}</h1><div class="row" style="justify-content:space-between;margin-top:28px;gap:24px"><p class="lead">{p["i"]}</p><div class="row"><a class="b" href="#enquire">Request a quote</a><button type="button" class="b ln" data-add="{p["n"]}" aria-pressed="false">Add to enquiry</button></div></div>'+(fig or f'<div class="im" style="margin-top:clamp(28px,4vw,64px);max-height:80vh">{pic(R,p["img"],p["alt"],"92vw",True)}</div>')
    body=f'''<section class="ph1" aria-labelledby="h1"><div class="w"><nav aria-label="Breadcrumb"><ol class="bc"><li><a href="{R}">Nexas Glass</a></li>{f'<li><a href="{R}corporate/">Corporate</a></li>' if k=='corp' else ''}<li aria-current="page">{p["n"]}</li></ol></nav>{hero}</div></section>
<section class="s" aria-label="About {p["n"].lower()}"><div class="w"><p class="say" style="font-size:clamp(25px,2.7vw,44px);line-height:1.2;max-width:31em;margin-bottom:clamp(56px,7vw,110px)">{p["b"]}</p><div class="cols3"><div><h2>Where it is used</h2>{li(p["u"])}</div><div><h2>Options</h2>{li(p["o"])}</div><div><h2>What to send for a quote</h2>{li(p["q"])}</div></div></div></section>{lib}
<section class="s{'' if lib else ' fr'}" aria-labelledby="fqh"><div class="w two"><h2 class="h2" id="fqh">Questions</h2>{faq(p["f"])}</div></section>
<section class="s" aria-labelledby="rlh" style="{'padding-top:0' if lib else ''}"><div class="w"><div class="top"><h2 class="h2" id="rlh">See also</h2>{rnav('r1','product')}</div></div><div class="rail" id="r1">{''.join(f'<a href="{R}products/{x["s"]}/"><div class="im">{pic(R,x["img"],x["alt"],"(max-width:700px) 78vw, 27vw")}</div><h3 class="h3">{x["n"]}</h3></a>' for x in rel)}</div></section>
{enquiry(k,'Ask about '+(p['n'] if p['n'].startswith('DGU') else p['n'][0].lower()+p['n'][1:]))}'''
    path=f'products/{p["s"]}/';bc=[('Nexas Glass','')]+([up] if k=='corp' else [])+[(p['n'],path)]
    page(path,p['t'],p['m'],body,R,k,ld=[crumb(bc),{'@type':'Service','name':p['n'],'serviceType':p['n'],'description':p['m'],'url':C['base']+path,'image':f'{C["base"]}assets/img/{p["img"]}-{m["w"]}.webp','areaServed':'IN','provider':{'@id':C['base']+'#org'}},ldfaq(p['f'])],og='og-studio' if k=='studio' else 'og-corporate',scripts=studio_js(R) if lib else '')

# ---------------- Guides
for g in G:
    path=f'guides/{g["s"]}/'
    body=f'''<section class="ph1" aria-labelledby="h1"><div class="w"><nav aria-label="Breadcrumb"><ol class="bc"><li><a href="{R}">Nexas Glass</a></li><li><a href="{R}corporate/#guides">Guides</a></li><li aria-current="page">{g["t"]}</li></ol></nav><h1 class="h1" id="h1" style="font-size:clamp(42px,6.6vw,116px);max-width:11em">{g["t"]}</h1><p class="lead" style="margin-top:28px">{g["i"]}</p></div></section>
<section class="s" aria-label="Guide"><div class="w"><div class="prose">{g["b"].replace("{R}",R)}</div></div></section>
<section class="s fr" aria-labelledby="mgh"><div class="w two"><h2 class="h2" id="mgh">More guides</h2>{guides(R,g["s"])}</div></section>{enquiry('corp','Have a project in mind?')}'''
    page(path,g['tt'],g['m'],body,R,'corp',ld=[crumb([('Nexas Glass',''),('Guides','corporate/#guides'),(g['t'],path)]),{'@type':'Article','headline':g['t'],'description':g['m'],'inLanguage':'en-IN','image':C['base']+'assets/img/og-corporate.jpg','author':{'@id':C['base']+'#org'},'publisher':{'@id':C['base']+'#org'},'mainEntityOfPage':C['base']+path}],og='og-corporate')

# ---------------- Brochures
import brochures
BU=brochures.build(globals())

# ---------------- 404, sitemap, robots, manifest
root=re.sub(r'^https?://[^/]+','',C['base'])
page('404.html','Page not found | Nexas Glass','This page does not exist.',f'<section class="ph1 s"><div class="w"><h1 class="h1">This page isn’t here</h1><p class="lead" style="margin:28px 0">The link may be old. Start again from glass for interiors, or glass for buildings.</p><div class="row"><a class="b" href="{root}">Interiors</a><a class="b ln" href="{root}corporate/">Buildings</a></div></div></section>'+enquiry('studio'),root,index=False)
today=datetime.date.today().isoformat()
U=['','corporate/']+[f'products/{p["s"]}/' for p in P]+[f'guides/{g["s"]}/' for g in G]+BU
open(O+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{C["base"]}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in U)+'</urlset>\n')
open(O+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {C["base"]}sitemap.xml\n')
json.dump({'name':'Nexas Glass','short_name':'Nexas','start_url':'./','display':'browser','background_color':'#0D0A08','theme_color':'#0D0A08','icons':[{'src':f'assets/icon-{s}.png','sizes':f'{s}x{s}','type':'image/png'} for s in(180,512)]},open(O+'/site.webmanifest','w'))
long=[(p['s'],len(p['t']),len(p['m'])) for p in P if len(p['t'])>62 or len(p['m'])>160]
print(len(U)+1+3-len(BU),'pages built.','WhatsApp number set.' if C['whatsapp'] else 'WhatsApp number still empty.',long)
