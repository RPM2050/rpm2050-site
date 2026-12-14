import ast,re
import json,os
ROOT=os.getcwd()
C=json.load(open('content/copy.json'))
PAM='<p>My wife, Pamela, helps keep me grounded and reminds me of what matters most. Together, we share a love for adventure, Montana’s extraordinary beauty and living a life filled with purpose.</p>'
LOGIN="https://claude.ai/artifact/QrftBgo3ky6Fg7pzcxjmAQ"
SCE=open('assets/sce406.svg').read().replace('<svg ','<svg class="sce406" ',1)
LOCK='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
EMB='<svg class="emb" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18.5"/><path d="M7 27l8-11 5 6 4-7 9 12z"/></svg>'
ST={"Live":("live","Live"),"In development":("dev","In development"),"Future initiative":("future","Future initiative")}
def pic(name,alt,sizes="100vw",widths=(720,1200,2400),eager=False,lazy=True,data=False):
    a='data-srcset' if data else 'srcset'
    ws=", ".join(f"img/photo/{name}-{w}.webp {w}w" for w in widths); js=", ".join(f"img/photo/{name}-{w}.jpg {w}w" for w in widths)
    src=f'img/photo/{name}-{widths[min(1,len(widths)-1)]}.jpg'
    return f'<picture><source type="image/webp" {a}="{ws}" sizes="{sizes}"><img {"data-src" if data else "src"}="{src}" {a}="{js}" sizes="{sizes}" alt="{alt}" {"fetchpriority=high" if eager else ("loading=lazy" if lazy else "")} decoding="async"></picture>'
# hero sequence: Bitterroot scenery + our own equipment photos
SL=[("hero","Golden cottonwoods below the Bitterroot Mountains near Florence, Montana",(720,1200,2400),"Bitterroot Valley near Florence · Photo: U.S. Forest Service, Roger Peterson"),
    ("slide-hands","Rob and Pamela holding hands on a hillside at golden hour",(720,1200,2048),"Rob & Pamela · family photo, used with permission"),
    ("vision","Autumn cottonwoods reflected in the Bitterroot River near Florence",(720,1200,2400),"Bitterroot River, Florence · Photo: U.S. Forest Service, Roger Peterson"),
    ("slide-haul","Rob and Pamela with their flatbed and trailer hauling equipment on a mountain pass",(720,1200,2400),"Bringing equipment home · our photo"),
    ("innovation","Trapper Peak in the Bitterroot Mountains",(720,1200,2400),"Trapper Peak · Photo: U.S. Forest Service, Roger Peterson")]
VID='<div class="slide vslide" data-credit="Sweeney Creek Equipment · our video"><video muted loop playsinline preload="none" poster="media/clip-skid-poster.jpg" aria-label="Pamela operating an orange mini skid steer"><source src="media/clip-skid.mp4" type="video/mp4"></video></div>'
slides="\n".join(f'<div class="slide{" on" if k==0 else ""}" data-credit="{c}">{pic(n,a,widths=w,eager=k==0,lazy=False,data=k>0)}</div>' for k,(n,a,w,c) in enumerate(SL))
slides=slides.replace('</div>\n',f'</div>\n{VID}\n',1)
NS=len(SL)+1
dots="".join(f'<button type="button" class="dot{" on" if k==0 else ""}" aria-label="Show photo {k+1} of {NS}"{" aria-current=true" if k==0 else ""}></button>' for k in range(NS))
# company cards
CARD={"Sweeney Creek Equipment":("sce","card-sce2","Our equipment · Florence",True),
"Sweeney Creek Timber":("timber","card-timber","Bitterroot National Forest · USFS",False),
"Sweeney Creek Trading Company":("trading","card-trading","Bitterroot River · USFS",False),
"The Chalet at Sweeney Creek":("chalet","card-chalet","Lake Como, Bitterroot · USFS",False),
"Sweeney Creek Outfitters":("outfitters","card-outfitters","Trapper Peak · USFS",False),
"Sweeney Creek Media":("media","card-media","Bitterroot River · USFWS",False),
"RPM 2050 Technology":("tech","card-tech","Lee Metcalf Refuge · USFWS",False),
"RPM 2050 Properties":("properties","card-properties","Bitterroot Valley · USFS",False)}
SPLIT={'Sweeney Creek Trading Company':('Sweeney Creek','Trading Company'),'The Chalet at Sweeney Creek':('Sweeney Creek','The Chalet')}
def card(s,n,d):
    k,img,cap,own=CARD[n]; pre,last=SPLIT.get(n) or (n.rsplit(' ',1) if not n.startswith('RPM') else ('RPM 2050',n[9:]))
    title=(f'{SCE}<h3><span class="vh">Sweeney Creek </span>Equipment</h3>' if k=="sce" else f'<span class="kick">{pre}</span><h3>{last}</h3>')
    link='<a class="go" href="https://sce406.com">Visit sce406.com<span aria-hidden="true"> →</span></a>' if k=="sce" else ''
    alt=("Pamela with an orange mini skid steer at Sweeney Creek Equipment" if own else f"Bitterroot scenery representing {n}")
    return f'''<article class="co" data-st="{ST[s][0]}" style="--acc:var(--c-{k})"><div class="ph">{pic(img,alt,sizes="(max-width:860px) 50vw, 300px",widths=(800,))}<span class="st {ST[s][0]}">{ST[s][1]}</span><span class="pc">{cap}</span></div><div class="bd">{title}<p>{d}</p>{link}</div></article>'''
cards="\n".join(card(*c) for c in C['cos'])
cnt={k:sum(1 for s,_,_ in C['cos'] if ST[s][0]==k) for k in ("live","dev","future")}
# RPM in Motion: owner-approved entries only on the live site; preview shows drafts flagged for Rob
MOTION=[dict(e,concept=False) for e in json.load(open('content/motion.json'))['entries'] if e.get('published')]
def mi(m):
    return f'''<article class="mi"><div class="ph">{pic(m["img"],m["alt"],sizes="(max-width:860px) 82vw, 380px",widths=(800,))}{'<span class="concept">Future concept</span>' if m["concept"] else ''}</div><div class="bd"><span class="kind {m.get('kind','completed')}">{'Coming next' if m.get('kind')=='future' else 'Completed'}</span><span class="meta">{m["meta"]}</span><h3>{m["title"]}</h3><p>{m["body"]}</p>{f'<a class="go" href="{m["link"][0]}">{m["link"][1]} →</a>' if m["link"] else ''}</div></article>'''
motion="\n".join(mi(m) for m in MOTION)
# founder: full letter preserved; first four paragraphs shown, rest behind "Read the full letter"
paras=re.findall(r'<p>.*?</p>',C['letter'],re.S); _k=[j for j,x in enumerate(paras) if 'enjoy the journey' in x][0]; paras.insert(_k+1,PAM); first="\n".join(paras[:4]); rest="\n".join(paras[4:])
# innovation network illustration (public, no data)
import math
names=["Equipment","Timber","Trading","Chalet","Outfitters","Media","Technology","Properties"]
cx,cy,R=200,170,128; nodes=[];lines=[];labels=[]
for i,nm in enumerate(names):
    a=-math.pi/2+i*2*math.pi/8; x=cx+R*math.cos(a); y=cy+R*math.sin(a)
    lines.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}"/>'); nodes.append(f'<circle class="n" cx="{x:.1f}" cy="{y:.1f}" r="6"/>')
    ly=y+(18 if math.sin(a)>0.3 else (-12 if math.sin(a)<-0.3 else 4)); lx=x+(12 if math.cos(a)>0.3 else (-12 if math.cos(a)<-0.3 else 0))
    anc="start" if math.cos(a)>0.3 else ("end" if math.cos(a)<-0.3 else "middle")
    labels.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anc}">{nm}</text>')
net=f'<svg class="net" viewBox="0 0 400 340" role="img" aria-label="Illustration: one RPM 2050 system connecting eight companies">{"".join(lines)}<circle class="c" cx="{cx}" cy="{cy}" r="30"/><text class="hub" x="{cx}" y="{cy+5}" text-anchor="middle">RPM</text>{"".join(nodes)}{"".join(labels)}</svg>'
PART="mailto:rob@rpm2050.com?subject="+ "Partnership%20inquiry%20%E2%80%93%20RPM%202050" + "&body=" + "Name%3A%0ACompany%20or%20organization%3A%0APhone%3A%0AWhat%20you%20have%20in%20mind%3A%0A"
page=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>RPM 2050 | Different Businesses. One Shared Purpose.</title>
<meta name="description" content="RPM 2050 is a Montana family of businesses rooted at Sweeney Creek in Florence – equipment, timber, trading, hospitality, media and technology. Build Businesses. Create Freedom. Leave a Legacy.">
<meta name="google-site-verification" content="3VmUm4TK3IfkSOOYZoqJaXU6QfKMkC1_l_slxFFnf_A">
<link rel="canonical" href="https://rpm2050.com/"><meta name="theme-color" content="#17191B">
<meta property="og:type" content="website"><meta property="og:site_name" content="RPM 2050"><meta property="og:url" content="https://rpm2050.com/">
<meta property="og:title" content="RPM 2050 | Different Businesses. One Shared Purpose.">
<meta property="og:description" content="A Montana family of businesses rooted at Sweeney Creek in Florence. Build Businesses. Create Freedom. Leave a Legacy.">
<meta property="og:image" content="https://rpm2050.com/img/photo/hero-1200.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="736"><meta property="og:image:alt" content="Golden cottonwoods below the Bitterroot Mountains near Florence, Montana">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"RPM 2050","url":"https://rpm2050.com/","email":"rob@rpm2050.com","founder":{{"@type":"Person","name":"Rob Allen"}},"address":{{"@type":"PostalAddress","addressLocality":"Florence","addressRegion":"MT","addressCountry":"US"}},"subOrganization":[{{"@type":"Organization","name":"Sweeney Creek Equipment","url":"https://sce406.com/"}}]}}</script>
<link rel="preload" href="fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" href="img/photo/hero-1200.webp" imagesrcset="img/photo/hero-720.webp 720w, img/photo/hero-1200.webp 1200w, img/photo/hero-2400.webp 2400w" imagesizes="100vw" type="image/webp">
<link rel="stylesheet" href="assets/rpm2050.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hd" id="hd"><div class="wrap">
 <div><a class="brand" href="#top" aria-label="RPM 2050 – home"><span class="bl">{EMB}RPM 2050</span><span class="sub">Florence, Montana</span></a><a class="mlogin" href="{LOGIN}" rel="noopener">{LOCK}Corporate login</a></div>
 <nav class="nav" id="nav" aria-label="Main"><a href="#top">Home</a><a href="#companies">Our Companies</a><a href="#vision">Vision</a><a href="#innovation">Innovation</a><a href="#contact">Contact</a></nav>
 <a class="login" href="{LOGIN}" rel="noopener">{LOCK}Corporate login</a>
 <button class="mb" id="mb" type="button" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
</div></header>
<main id="main">
<section class="hero" id="top" aria-labelledby="h1" aria-roledescription="slideshow">
 <div class="slides" id="slides">{slides}</div>
 <div class="wrap">
  <div class="eyebrow">RPM 2050 · Bitterroot Valley</div>
  <h1 id="h1">Different Businesses. One Shared Purpose.</h1>
  <p class="tag">Build Businesses. Create Freedom. Leave a Legacy.</p>
  <p class="lead">{C['lead']}</p>
  <div class="btns"><a class="btn solid" href="#companies">Explore Our Companies</a><a class="btn line" href="#vision">Our Vision</a></div>
 </div>
 <div class="hctl"><button type="button" id="hp" aria-pressed="false" aria-label="Pause slideshow"><svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3" y="2" width="3.5" height="12"/><rect x="9.5" y="2" width="3.5" height="12"/></svg></button><button type="button" id="hprev" class="hpn" aria-label="Previous photo"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10.5 2.5 5 8l5.5 5.5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="dots" role="group" aria-label="Choose a photo">{dots}</div><button type="button" id="hnext" class="hpn" aria-label="Next photo"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5.5 2.5 11 8l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div>
 <p class="credit" id="hcredit">{SL[0][3]}</p>
</section>

<section class="s" id="companies" aria-labelledby="h-co"><div class="wrap">
 <div class="cohead reveal"><div><div class="eyebrow">Our Companies</div><h2 id="h-co">A family of businesses</h2><p class="intro">Each one grows from the same roots: Montana, craftsmanship, adventure and service.</p></div></div>
 <div class="filters reveal" role="group" aria-label="Filter companies by status">
  <button type="button" data-f="all" aria-pressed="true">All <b>{len(C['cos'])}</b></button><button type="button" data-f="live" aria-pressed="false">Live <b>{cnt['live']}</b></button><button type="button" data-f="dev" aria-pressed="false">In development <b>{cnt['dev']}</b></button><button type="button" data-f="future" aria-pressed="false">Future <b>{cnt['future']}</b></button>
 </div>
 <div class="grid" id="grid">
{cards}
 </div>
 <p class="vh" id="fcount" aria-live="polite"></p>
</div></section>

<section class="s" id="motion" aria-labelledby="h-mo"><div class="wrap">
 <div class="reveal"><div class="eyebrow">From vision to reality</div><h2 id="h-mo">RPM in Motion</h2><p class="intro">Follow our journey as we build, create and explore.</p></div>
 <div class="mo reveal">
{motion}
 </div>
</div></section>

<section class="s band" id="vision" aria-labelledby="h-mv">
 <div class="bg">{pic("vision","Autumn cottonwoods reflected in the Bitterroot River near Florence, Montana")}</div>
 <div class="wrap">
  <div class="reveal"><div class="eyebrow">Why we build</div><h2 id="h-mv">Mission &amp; Vision</h2></div>
  <div class="mv reveal"><div><h3>Our Mission</h3><p>{C['mission']}</p></div><div><h3>Our Vision</h3><p>{C['vision']}</p></div></div>
 </div>
 <p class="credit">Bitterroot River, Florence · Photo: U.S. Forest Service, Roger Peterson</p>
</section>

<section class="s" id="founder" aria-labelledby="h-f"><div class="wrap fd">
 <div class="fq reveal"><div class="eyebrow">From the founder</div><h2 id="h-f">Building More Than Businesses</h2><figure class="fph">{pic("founder","Rob Allen smiling beside a mountain river",sizes="(max-width:1080px) 100vw, 460px",widths=(720,1200))}</figure><blockquote>“Let’s build something that matters.”</blockquote><div class="rule"></div><div class="who"><b>Rob Allen</b>Founder &amp; Owner, RPM 2050 · Florence, Montana</div></div>
 <div class="letter reveal">
{first}
  <div id="rest" hidden>
{rest}
  <div class="sig"><b>Rob Allen</b>Founder &amp; Owner, RPM 2050</div>
  </div>
  <button class="more" id="more" type="button" aria-expanded="false" aria-controls="rest">Read the full letter</button>
 </div>
</div></section>

<section class="s band" id="values" aria-labelledby="h-v">
 <div class="bg">{pic("values","Bitterroot River near Victor, Montana, in autumn")}</div>
 <div class="wrap">
  <div class="reveal"><div class="eyebrow">What guides us</div><h2 id="h-v">Our Values</h2></div>
  <ul class="values reveal">{''.join(f'<li><span>{i:02d}</span>{v}</li>' for i,v in enumerate(["Faith","Gratitude","Craftsmanship","Adventure","Integrity","Self-sufficiency","Family","Service","Stewardship"],1))}</ul>
 </div>
 <p class="credit">Bitterroot River near Victor · Photo: U.S. Forest Service, Roger Peterson</p>
</section>

<section class="s band" id="innovation" aria-labelledby="h-in">
 <div class="bg">{pic("innovation","Trapper Peak in the Bitterroot Mountains south of Darby, Montana")}</div>
 <div class="wrap inn">
  <div class="reveal"><div class="eyebrow">Innovation</div><h2 id="h-in">Build Businesses. Create Freedom. Leave a Legacy.</h2>{net}<p class="illus">Illustration only – one system connecting our companies.</p></div>
  <div class="inncard reveal"><h3>RPM 2050 Technology</h3><p>Intelligent systems that create freedom through innovation.</p><span class="st">In development</span></div>
 </div>
 <p class="credit">Trapper Peak · Photo: U.S. Forest Service, Roger Peterson</p>
</section>

<section class="s band" id="closing" aria-labelledby="h-c">
 <div class="bg">{pic("closing","Evening light over the Bitterroot Mountains and a valley pasture")}</div>
 <div class="wrap closing reveal">
  <div class="eyebrow">Looking ahead</div>
  <h2 id="h-c">We're just getting started.</h2>
  <div class="adv">{pic("adv-valley","Rob and Pamela on a trail above a wide valley",sizes="(max-width:860px) 45vw, 260px",widths=(720,))}{pic("adv-lake","Rob and Pamela at an overlook above a mountain lake",sizes="(max-width:860px) 45vw, 260px",widths=(720,1200))}</div>
  <p>{C['closing']}</p>
  <p>Let's build something that matters.</p>
  <p class="motto">Inspired by Creation. Built with Intention. Shared with Purpose.</p>
  <p class="together">{C['together']}</p>
  <p class="whoc">Rob &amp; Pamela Allen</p>
 </div>
 <p class="credit">Bitterroot sunset · Photo: U.S. Forest Service</p>
</section>

<section class="s" id="contact" aria-labelledby="h-ct"><div class="wrap ct reveal">
 <div><div class="eyebrow">Contact</div><h2 id="h-ct">Let's talk</h2><p>Florence, Montana</p>
  <div class="btns"><a class="btn solid" href="mailto:rob@rpm2050.com" data-inquiry="general">rob@rpm2050.com</a><a class="btn dark" href="https://sce406.com">Equipment: sce406.com</a></div></div>
 <div class="ctc"><h3>Partnerships</h3><p style="margin:0">Interested in working with RPM 2050 or one of our companies? Send a partnership inquiry.</p>
  <div class="btns"><a class="btn dark" href="{PART}" data-inquiry="partnership">Partnership inquiry</a></div><p style="font-size:13.5px">Opens your email app with a short form filled in – press Send to reach us.</p></div>
</div></section>
</main>
<footer><div class="wrap">
 <div><a class="brand" href="#top" aria-label="RPM 2050 – home"><span class="bl">{EMB}RPM 2050</span><span class="sub">Florence, Montana</span></a><p style="margin:18px 0 0">© 2026 RPM 2050 · Inspired by Creation. Built with Intention. Shared with Purpose.</p></div>
 <div class="fl"><a href="#companies">Our Companies</a><a href="#vision">Vision</a><a href="#innovation">Innovation</a><a href="#contact">Contact</a><a href="{LOGIN}" rel="noopener">Corporate login</a></div>
 <details><summary>Photo credits</summary><ul>
  <li>Bitterroot Valley near Florence, Bitterroot River (Florence, Victor), Trapper Peak, Bitterroot Valley near Darby – U.S. Forest Service Northern Region photos by Roger Peterson; Bitterroot sunset, Lake Como and Trapper Bunkhouse timber – U.S. Forest Service Northern Region; Burnt Fork Creek – U.S. Fish &amp; Wildlife Service. Public domain, via <a href="https://commons.wikimedia.org/wiki/Category:Bitterroot_Valley">Wikimedia Commons</a>.</li>
  <li>January Ice Fog, Lee Metcalf National Wildlife Refuge – Bob Danley / USFWS, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>, via <a href="https://commons.wikimedia.org/wiki/File:January_Ice_Fog_(8662560141).jpg">Wikimedia Commons</a>.</li>
  <li>Founder, family, equipment and adventure photos and video – Rob &amp; Pamela Allen and family, used with permission.</li>
  <li>Company card photos other than Sweeney Creek Equipment show Bitterroot scenery, not company property or operations.</li>
  <li>Fonts: Cormorant Garamond and Inter, SIL Open Font License.</li></ul></details>
</div></footer>
<script>(function(){{
var hd=document.getElementById('hd'),mb=document.getElementById('mb'),nav=document.getElementById('nav'),ly=scrollY;
var mob=matchMedia('(max-width:860px)'),rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
function sc(){{var y=scrollY;hd.classList.toggle('solid',y>40||hd.classList.contains('open'));
 if(mob.matches&&!hd.classList.contains('open')){{hd.classList.toggle('away',y>ly&&y>220);}}else hd.classList.remove('away');ly=y;}}
addEventListener('scroll',sc,{{passive:true}});sc();
function setOpen(o){{hd.classList.toggle('open',o);hd.classList.remove('away');mb.setAttribute('aria-expanded',String(o));mb.setAttribute('aria-label',o?'Close menu':'Open menu');document.documentElement.style.setProperty('--hh',hd.offsetHeight+'px');document.body.style.overflow=o?'hidden':'';sc();}}
mb.addEventListener('click',function(){{setOpen(!hd.classList.contains('open'))}});
nav.querySelectorAll('a').forEach(function(a){{a.addEventListener('click',function(){{setOpen(false)}})}});
addEventListener('keydown',function(e){{if(e.key==='Escape'&&hd.classList.contains('open')){{setOpen(false);mb.focus();}}}});
/* hero slideshow: gentle crossfade, pause control, no motion when reduced motion is set */
var sl=[].slice.call(document.querySelectorAll('.slide')),ds=[].slice.call(document.querySelectorAll('.dots .dot')),cr=document.getElementById('hcredit'),hp=document.getElementById('hp'),i=0,t=null;
function load(s){{s.querySelectorAll('[data-srcset]').forEach(function(e){{e.setAttribute('srcset',e.dataset.srcset);e.removeAttribute('data-srcset')}});s.querySelectorAll('[data-src]').forEach(function(e){{e.src=e.dataset.src;e.removeAttribute('data-src')}});}}
function vid(s,on){{var v=s.querySelector('video');if(!v)return;if(on){{v.preload='auto';var p=v.play();if(p&&p.catch)p.catch(function(){{}})}}else v.pause()}}
function go(n){{vid(sl[i],false);sl[i].classList.remove('on');ds[i].classList.remove('on');ds[i].removeAttribute('aria-current');i=(n+sl.length)%sl.length;load(sl[i]);sl[i].classList.add('on');ds[i].classList.add('on');ds[i].setAttribute('aria-current','true');cr.textContent=sl[i].dataset.credit;if(t)vid(sl[i],true);load(sl[(i+1)%sl.length]);}}
function play(){{stop();t=setInterval(function(){{go(i+1)}},7000);vid(sl[i],true);hp.setAttribute('aria-pressed','false');hp.setAttribute('aria-label','Pause slideshow');hp.innerHTML='<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3" y="2" width="3.5" height="12"/><rect x="9.5" y="2" width="3.5" height="12"/></svg>';}}
function stop(){{if(t)clearInterval(t);t=null;vid(sl[i],false);hp.setAttribute('aria-pressed','true');hp.setAttribute('aria-label','Play slideshow');hp.innerHTML='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2l10 6-10 6z"/></svg>';}}
hp.addEventListener('click',function(){{t?stop():play()}});
function jump(n){{var was=!!t;if(was)stop();go(n);if(was)play();}}
document.getElementById('hprev').addEventListener('click',function(){{jump(i-1)}});document.getElementById('hnext').addEventListener('click',function(){{jump(i+1)}});
ds.forEach(function(d,k){{d.addEventListener('click',function(){{if(k!==i)jump(k)}})}});
document.addEventListener('visibilitychange',function(){{if(document.hidden&&t){{clearInterval(t);t=-1}}else if(t===-1)play()}});
if(rm)stop();else addEventListener('load',function(){{load(sl[1]);play()}});
/* company filters */
var bs=[].slice.call(document.querySelectorAll('.filters button')),cs=[].slice.call(document.querySelectorAll('.co')),fc=document.getElementById('fcount');
bs.forEach(function(b){{b.addEventListener('click',function(){{var f=b.dataset.f,n=0;bs.forEach(function(x){{x.setAttribute('aria-pressed',String(x===b))}});
 cs.forEach(function(c){{var on=f==='all'||c.dataset.st===f;c.hidden=!on;if(on)n++;}});fc.textContent='Showing '+n+' of '+cs.length+' companies';}})}});
/* founder letter */
var mo=document.getElementById('more'),rest=document.getElementById('rest');
mo.addEventListener('click',function(){{var o=rest.hidden;rest.hidden=!o;mo.setAttribute('aria-expanded',String(o));mo.textContent=o?'Show less':'Read the full letter';if(!o)document.getElementById('founder').scrollIntoView();}});
/* reveal + nav highlight */
var links=[].slice.call(nav.querySelectorAll('a')),secs=links.map(function(a){{return document.querySelector(a.getAttribute('href'))}});
if('IntersectionObserver' in window){{
 var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)e.target.classList.add('in')}})}},{{threshold:.1}});
 document.querySelectorAll('.reveal').forEach(function(el){{io.observe(el)}});
 var so=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var k=secs.indexOf(e.target);links.forEach(function(l,j){{l.setAttribute('aria-current',String(j===k))}})}}}})}},{{rootMargin:'-45% 0px -50% 0px'}});
 secs.forEach(function(s){{if(s)so.observe(s)}});
}} else document.querySelectorAll('.reveal').forEach(function(el){{el.classList.add('in')}});
}})();</script>
</body></html>
'''
open('index.html','w').write(page); print(len(page))
