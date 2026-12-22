import json,html,re,math,random,os
R=json.load(open('data/content.json'))
H,K='home','kj-home'
MAIL='info@permanentmakeuptraining.co.uk'
IM={}   # url -> local file
def img(url,alt='',cls='',eager=False,big=False):
    if url.startswith('~'): url=('https://katyjobbins.com/wp-content/uploads/' if url[1]!='~' else 'https://permanentmakeuptraining.co.uk/wp-content/uploads/')+url.lstrip('~')
    if big: url=re.sub(r'-\d+x\d+(?=\.\w+$)','',url)
    if 'ytimg' in url: src=url
    else:
        site='a' if 'katyjobbins.com' in url else 'b'
        base=re.sub(r'[^A-Za-z0-9]+','-',url.split('uploads/')[-1].rsplit('.',1)[0]).strip('-').lower()
        IM[url]=IM.get(url) or f'{site}-{base}'
        src='assets/img/'+IM[url]+'.webp'
    d=DIM.get(src); wh=f' width="{d[0]}" height="{d[1]}"' if d else ''
    return f'<img src="{src}" alt="{html.escape(alt,True)}"{wh}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{"" if eager else " loading=lazy"}>'
DIM=json.load(open('data/dim.json')) if os.path.exists('data/dim.json') else {}
def E(s):
    s=re.sub(r'in\*\*@\*+co\.uk',MAIL,s)
    s=html.escape(s,False).replace('\n','<br>')
    s=re.sub(r'\b1 to 1\b','1\u00a0to\u00a01',s)
    s=re.sub(r'(?<![\w@./])([\w.]+@[\w.]+\w)',r'<a href="mailto:\1">\1</a>',s)
    return re.sub(r'01444 300 ?157',lambda m:f'<a href="tel:+441444300157">{m[0]}</a>',s)
def X(p,i): return R[p][i][1]
def T(p,i): return E(X(p,i))
def Ps(p,*ix): return ''.join(f'<p>{T(p,i)}</p>' for i in ix)
def rng(a,b): return range(a,b+1)
def ul(items): return '<ul class="ticks">'+''.join(f'<li>{x}</li>' for x in items)+'</ul>'

PAGES=[('index','Home'),('treatments','Client Treatments'),('paramedical','Paramedical Tattooing'),('gift-voucher','Gift Voucher'),('training','Permanent Makeup Training'),('salon-owners','For Salon Owners'),('mums','For Busy Mum’s'),('new-career','For A New Career'),('retraining','For Retraining'),('good-fit','Are We A Good Fit?'),('reviews','Reviews'),('letter','Personal Letter'),('awards','Awards'),('artist','International Artist'),('contact','Contact')]
N=dict(PAGES)
NEWS='https://permanentmakeuptraining.co.uk/news'
def nav(cur):
    def a(s): return f'<a href="{s}.html"{" aria-current=page" if s==cur else ""}>{E(N[s])}</a>'
    def grp(t,ss,extra=''): return f'<details><summary{" aria-current=true" if cur in ss else ""}>{t}</summary><div class="menu">{"".join(a(s) for s in ss)}{extra}</div></details>'
    return grp('Client Treatments',['treatments','paramedical','gift-voucher'])+grp('Permanent Makeup Training',['training','salon-owners','mums','new-career','retraining','good-fit'])+a('reviews')+grp('Katy Jobbins',['letter','awards','artist'],f'<a href="{NEWS}">News/Press</a><a href="https://katyjobbinsmasterclass.com/">Katy Jobbins Masterclass</a>')+a('contact')
def page(slug,title,body):
    out=f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="preload" href="assets/fonts/marcellus.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="top"><div class="wrap"><span class="addr">Unit 10 More House Business Centre, Ditchling Road, Wivelsfield, RH177RE</span><span><a href="tel:+441444300157">Phone: 01444 300157</a><a class="addr" href="mailto:{MAIL}">info@PermanentMakeupTraining.co.uk</a></span></div></div>
<header class="hdr"><div class="wrap"><a class="brand" href="index.html">{img('https://katyjobbins.com/wp-content/uploads/revslider/home/PMTA-Logo.png','Permanent Makeup Training Academy',eager=True)}<span><b>Katy Jobbins</b><small>Permanent Makeup Specialist</small></span></a>
<nav class="nav" id="nav" aria-label="Main">{nav(slug)}</nav>
<a class="btn" href="treatments.html#consultation">Request your free consultation</a>
<button class="burger" aria-label="Menu" aria-controls="nav" aria-expanded="false"><svg width="20" height="14" viewBox="0 0 20 14" aria-hidden="true"><path d="M0 1h20M0 7h20M0 13h20" stroke="currentColor" stroke-width="2"/></svg></button></div></header>
<main id="main">{body}</main>
<footer class="ftr"><div class="wrap"><div class="cols">
<div><h2>Permanent Makeup Training Academy</h2><p>More House Business Centre<br>Ditchling Road<br>Wivelsfield<br>Sussex<br>RH17 7RE</p><p style="margin-top:14px"><a href="tel:+441444300157">Tel: 01444 300157</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h2>Client Treatments</h2><ul>{"".join(f'<li><a href="{s}.html">{E(N[s])}</a></li>' for s in ['treatments','paramedical','gift-voucher'])}</ul></div>
<div><h2>Permanent Makeup Training</h2><ul>{"".join(f'<li><a href="{s}.html">{E(N[s])}</a></li>' for s in ['training','salon-owners','mums','new-career','retraining','good-fit','reviews'])}</ul></div>
<div><h2>Katy Jobbins</h2><ul>{"".join(f'<li><a href="{s}.html">{E(N[s])}</a></li>' for s in ['letter','awards','artist'])}<li><a href="{NEWS}">News/Press</a></li><li><a href="https://katyjobbinsmasterclass.com/">Katy Jobbins Masterclass</a></li><li><a href="contact.html">Contact</a></li></ul></div></div>
<div class="end"><a href="https://permanentmakeuptraining.co.uk/privacy-policy/">Privacy Policy</a><a href="https://permanentmakeuptraining.co.uk/terms-and-conditions/">Terms &amp; Conditions</a><a href="https://www.facebook.com/Permanentmakeuptrainingacademy">Facebook</a><a href="https://www.youtube.com/channel/UCdw0hfzZ6Uc3K2VKwPvPP2g">YouTube</a><a href="https://www.linkedin.com/in/katy-jobbins-0875a246/">LinkedIn</a></div>
</div></footer><script src="assets/site.js"></script></body></html>'''
    open(f'../site/{slug}.html','w').write(out)

def sec(body,c='',id='',head=''): return f'<section class="sec {c}"{f" id={id}" if id else ""}><div class="wrap">{head}{body}</div></section>'
def head(h,p=''): return f'<div class="head flow"><h2>{h}</h2>{p}</div>'
def play(v,label): return f'<a class="play" data-v="{v}" href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener" aria-label="{html.escape(label,True)}">{img(f"https://i.ytimg.com/vi/{v}/hqdefault.jpg")}</a>'
def q(name,paras,im): return f'<figure class="q"><figcaption>{img(im,"",big=False) if im else ""}<span>{E(name)}</span></figcaption><blockquote class="flow">{"".join(f"<p>{E(x)}</p>" for x in paras)}</blockquote></figure>'
VM=json.load(open('data/vid.json'))
def vid(n):
    if n['who'].startswith('Caroline, After'): n['v']='rQCFI2xuSps'
    n['v']=n['v'] or VM.get(re.sub(r'\W+','',n['lead'])[-34:])
    if not n['v']: print('no video',n['who'])
    return f'<article class="vid">{play(n["v"],n["who"]+": "+n["h"]) if n["v"] else ""}<p class="who">{E(n["who"])}</p><h3>{E(n["h"])}</h3><p class="say">{E(n["lead"])}</p>{"".join(f"<p>{E(x)}</p>" for x in n["ps"])}</article>'
def nodes(p,a=0,b=None):
    L=R[p][a:b];out=[];i=0
    while i<len(L):
        t,x=L[i]; nx=[l[0] for l in L[i:i+5]]
        if t=='IMG' and '80x80' in x and i+1<len(L) and L[i+1][0].startswith('DIV.testi'):
            im=x;i+=1;t,x=L[i]
        else: im=None
        if t.startswith('DIV.testi'):
            j=i+1;ps=[]
            while j<len(L) and L[j][0]=='P': 
                # stop if a video card begins
                if j+1<len(L) and L[j+1][0]=='H4' and len(L[j][1])<90: break
                ps.append(L[j][1]);j+=1
            out.append(dict(k='testi',who=x,ps=ps,im=im));i=j;continue
        if t=='P' and len(x)<90 and nx[1:3]==['H4','P'] and len(nx)>3 and (('ytimg' in L[i+3][1]) or L[i+3][0]=='IFRAME' or re.search('Update|Training|, ',x)):
            n=dict(k='vid',who=x,h=L[i+1][1],lead=L[i+2][1],v=None,ps=[]);j=i+3
            if 'ytimg' in L[j][1]: n['v']=re.search(r'/vi/([\w-]+)/',L[j][1])[1];j+=1
            elif L[j][0]=='IFRAME': j+=1
            while j<len(L) and L[j][0]=='P' and not(j+1<len(L) and L[j+1][0]=='H4' and len(L[j][1])<90): n['ps'].append(L[j][1]);j+=1
            out.append(n);i=j;continue
        if 'share' in t or x in('Close','.') or t=='IFRAME': i+=1;continue
        out.append(dict(k=t,x=x));i+=1
    return out
UID=[0]
def quotes(ns): return '<div class="quotes" tabindex="0" role="group" aria-label="What Our Students Say">'+''.join(q(n['who'],n['ps'],n['im']) for n in ns)+'</div>'
def vids(ns,n=6):
    UID[0]+=1;u=f'v{UID[0]}'
    return f'<div class="vids" id="{u}">{"".join(vid(x) for x in ns)}</div>'+(f'<p class="more"><button class="btn alt" hidden data-more="{u}" data-n="{n}">Read more</button></p>' if len(ns)>n else '')
def field(l,t,a): return f'<label>{l}<input name="{l.replace(" (required)","")}" type="{t}" autocomplete="{a}" required></label>'
def consult(extra=''):
    return f'''<section class="sec mint" id="consultation"><div class="wrap split top-al"><div class="flow"><h2>{T(K,0)}</h2><p class="lead">{T(K,1)}</p><h3>{T(K,2)}</h3><p>{T('kj-client-treatments-2',38)}</p>{extra}</div>
<div class="panel"><p>{T(K,4)}</p><form data-subject="Permanent Makeup Consultation">{field('Your Name (required)','text','name')}{field('Your Email (required)','email','email')}{field('Telephone (required)','tel','tel')}<button class="btn">Request your free consultation</button></form></div></div></section>'''
def download(h2,h4,p,p2,quote='',by='',c='mint',id='options',more=''):
    return f'''<section class="sec {c}" id="{id}"><div class="wrap split top-al"><div class="flow"><h2>{h2}</h2><p class="lead">{h4}</p>{f'<h3>“{quote}</h3><p>{by}</p>' if quote else ''}{more}</div>
<div class="panel"><p>{p}</p><form data-subject="Training Package Options">{field('Your Name (required)','text','name')}{field('Your Email (required)','email','email')}<label class="ck"><input type="checkbox" required><span>Please tick to consent to our GDPR compliant <a href="https://permanentmakeuptraining.co.uk/privacy-policy/">Privacy Policy</a>.</span></label><button class="btn">Training Package Options</button></form><p class="fine">{p2}</p></div></div></section>'''
def opt(slug,im,p,h,s,d,b): return f'<a class="opt" href="{slug}.html">{img(im)}<div class="b"><h3>{T(p,h)}</h3><p class="sub">{T(p,s)}</p><p>{T(p,d)}</p><span class="go">{T(p,b)}</span></div></a>'
def options():
    return '<div class="opts">'+''.join(opt(s,X(H,i),H,i+2,i+3,i+4,i+1) for s,i in [('salon-owners',256),('mums',261),('new-career',266),('retraining',271)])+'</div>'
def steps(p=H,s=414):
    return f'''<ol class="steps"><li><b>{T(p,s)}</b><h3>{T(p,s+1)}</h3><a class="btn" href="#options">Training Package Options</a></li><li><b># Step 2</b><h3>{T(p,s+6 if p==H else s+6)}</h3></li><li><b># Step 3</b><h3>{T(p,s+8)}</h3><span class="tel">{T(p,s+9)}</span><p>{T(p,s+10)}</p></li></ol>'''
def brow():
    random.seed(7);o=[];n=74
    for i in range(n):
        t=i/(n-1);x=30+t*440
        y=120-86*math.sin(min(t/.68,1)*math.pi/2)+(max(0,t-.68)/.32)**1.5*52
        th=(34*(1-t)**.55+3)*(0.35+0.65*min(1,t/.07))
        for r in range(3 if t<.75 else 2):
            yy=y+th*(r/2.2-.15)+random.uniform(-2,2)
            ang=math.radians(-78+t*62+random.uniform(-6,6) + r*9)
            L=(30-9*t)*random.uniform(.85,1.1)
            dx,dy=L*math.cos(ang),L*math.sin(ang)*.86
            if t>.68: dy=L*math.sin(math.radians(20+22*(t-.68)/.32))*.8;dx=L*.95
            cx,cy=x+dx*.35-dy*.10,yy+dy*.62
            o.append((x,f'<path pathLength="1" style="--i:{i}" stroke-width="{random.uniform(1.1,1.9):.1f}" d="M{x:.0f} {yy:.0f}Q{cx:.0f} {cy:.0f} {x+dx:.0f} {yy+dy:.0f}"/>'))
    return '<svg class="brow" viewBox="0 0 520 170" aria-hidden="true">'+''.join(s for _,s in o)+'</svg>'

HERO='https://permanentmakeuptraining.co.uk/wp-content/uploads/2026/09/PMTA-and-Katy-Website-Home-Page-Banner.jpg'
def heropic(): return f'<div class="pic">{img(HERO+"#katy","Katy Jobbins",eager=True)}</div>'
AW1='<div class="awards2"><p><b>2026 National 1st Place</b>Semi-Permanent Makeup Artist of the Year<br>GB Beauty Awards</p><p><b>2026 National 1st Place</b>Training Academy of the Year<br>GB Beauty Awards</p></div>'
STATS=lambda c='':sec('<div class="stats">'+''.join(f'<div><b>{T(K,i)}</b><span>{T(K,i+1)}</span></div>' for i in (88,90,92,94))+'</div>',c)
def techs():
    return '<div class="techs">'+''.join(f'<div class="tech">{img(X("kj-client-treatments-2",i),big=True)}<h3>{T("kj-client-treatments-2",i+1)}</h3><p>{T("kj-client-treatments-2",j)}</p></div>' for i,j in [(73,77),(79,82),(83,86),(87,90),(91,94),(95,98)])+'</div>'
def tale(h,im,body,attr='',big=False):
    if not body: return f'<div class="tale solo"{attr}><h2>{h}</h2></div>'
    if im and re.search('mentor-of-the-year-2019|montage|guarantee|who-is-katy-jobbins.png.x',im,re.I): attr+=' data-fit'
    if im: return f'<div class="tale"{attr}><div class="l">{img(im,big=big)}</div><div class="r"><h2>{h}</h2><div class="flow">{body}</div></div></div>'
    return f'<div class="tale"{attr}><div class="l"><h2>{h}</h2></div><div class="flow">{body}</div></div>'
def split(im,alt,body,c='',rev=False):
    a=f'<div>{img(im,alt,"ph")}</div>';b=f'<div class="flow">{body}</div>'
    return f'<div class="split{" rev" if rev else ""} {c}">{b+a if not rev else a+b}</div>'

# ---------- HOME
def home():
    b=f'''<section class="hero"><div class="wrap"><div class="copy"><h1>Discover What’s Possible With Permanent Makeup</h1><p class="lead">Book your free, no obligation consultation with Katy Jobbins and get expert advice tailored to you.</p><div class="btns"><a class="btn" href="#consultation">Request your free consultation</a><a class="btn alt" href="training.html">Permanent Makeup Training</a></div>{AW1}</div>{heropic()}</div></section>
<section class="strip"><div class="wrap four"><div><h3>Personalised advice</h3><p>Discuss your goals and options</p></div><div><h3>Expert guidance</h3><p>Honest, professional recommendations</p></div><div><h3>Treatments tailored to you</h3><p>Enhance your natural features with confidence</p></div><div><h3>In a private Sussex clinic</h3><p>A relaxed, friendly environment</p></div></div></section>'''
    b+=sec(split(X(K,67),'Katy Jobbins',f'<h2>{T(K,5)}</h2>{Ps(K,*rng(6,9))}<div class="btns"><a class="btn" href="letter.html">Personal Letter</a><a class="btn alt" href="awards.html">Awards</a></div>',"top-al"))
    b+=STATS('mintp')
    b+=sec(techs(),'blush','',f'<div class="split" style="margin-bottom:56px"><div class="flow"><h2>{T(K,45)}</h2><p>{T(K,46)}</p><div class="btns"><a class="btn" href="treatments.html">Client Treatments</a></div></div><div>{brow()}</div></div>')
    b+=f'<section class="band"><div class="wrap">{img(X(K,14),"Katy Jobbins")}<figure><blockquote>“{T(K,15)} {T(K,16)}</blockquote><figcaption>{T(K,17)}</figcaption></figure></div></section>'
    cards=[(20,[21]),(23,[24,25,26]),(28,[29,30]),(39,[40,41,42,43,44])]
    b+=sec('<div class="acc">'+''.join(f'<details{" open" if n==0 else ""}><summary>{T(K,h)}</summary><div class="in flow">{Ps(K,*ps)}</div></details>' for n,(h,ps) in enumerate(cards[:3]))+f'<details><summary>{T(K,32)}</summary><div class="in flow">{Ps(K,33,34,35)}<h4>{T(K,36)}</h4>{Ps(K,37)}</div></details>'+f'<details><summary>{T(K,39)}</summary><div class="in flow">{Ps(K,*rng(40,44))}</div></details>'+f'<details><summary>{T(K,55)}</summary><div class="in flow">{Ps(K,56,57)}</div></details></div>','','',head(T(K,18)))
    b+=sec(options(),'mint','training',head(T(K,168),f'<p class="lead">{T(K,169)}</p>'))
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(K,146)}</h2>{Ps(K,148)}<h3>{T(K,149)}</h3>{Ps(K,150)}{ul(T(K,i) for i in rng(151,154))}</div><div class="flow">{img(X(K,155),"Training manuals","ph")}{Ps(K,*rng(156,160))}</div></div>')
    b+=f'<section class="navy sec"><div class="wrap split"><div class="flow"><h2>{" ".join([T(K,161)]+[T(K,i) for i in rng(162,167)])}</h2><p>– Katy Jobbins</p></div><div class="flow">{Ps(K,*rng(10,13))}{play("lRWBzruJXGc","What Our Students Say")}</div></div></section>'
    ts=[n for n in nodes(K) if n['k']=='testi']
    b+=sec(quotes(ts)+'<div class="btns" style="margin-top:20px"><a class="btn alt" href="reviews.html">Reviews</a></div>','mintp','',head(T(K,122)))
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(K,139)}</h2><h3>{T(K,142)}</h3><h3>{T(K,143)}</h3><h3>{T(K,144)}</h3>{Ps(K,145)}<div class="btns"><a class="btn" href="paramedical.html">Paramedical Tattooing</a></div></div><div>{img(X(K,140),"Paramedical Tattooing","ph")}</div></div>','blush')
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(K,58)}</h2>{Ps(K,60,61,63,64)}</div><div class="flow">{img(X(K,59),"Katy as featured in industry magazines","ph")}<h3>{T(K,111)}</h3><p>{T(K,112)}</p><ul class="press">{"".join(f"<li>{T(K,i)}</li>" for i in rng(113,120))}</ul></div></div>')
    page('index','Katy Jobbins Permanent Makeup Expert',b+consult())

# ---------- TREATMENTS
def treatments():
    C='kj-client-treatments-2';P='kj-portfolio'
    b=f'<section class="hero"><div class="wrap"><div class="copy"><h1>{T("kj-client-treatments-2",0).replace(" ?","?")}</h1><p class="lead">{T(C,2)}</p><p>{T(C,3)}</p><div class="btns"><a class="btn" href="tel:+441444300157">Call Now for a FREE Consultation</a><a class="btn alt" href="#consultation">Request your free consultation</a></div></div><div class="pic">{img(X(C,1),"",eager=True)}</div></div></section>'
    CV=['d8Kjqqoupl4 b5NfDgCTe0g EIJ5duCKNpk Jcbu88DoDTQ 6sO7s02C0kY TxJr-hQgjaA'.split(),'IXsPpYH6eu4 zFRuyUavSmI 0PdOfFNpst8 qhjpsG5qV-w t5jBjVDWcHk eHNcCBrqz3o'.split(),'n_DlOoVjVsY XQAeMWMSfAM YLW-h29TaaU KrI_ijqcB_g wWgBHVVtkyA SM3oL-lI0Lc'.split()]
    tr=[(24,25,26,rng(53,58)),(27,28,29,rng(60,65)),(30,31,32,rng(67,72))]
    b+=sec(''.join(f'<div class="split{" rev" if n%2 else ""}" style="margin-top:{0 if n==0 else 72}px">'+(lambda t,i:(i+t) if n%2 else (t+i))(f'<div class="flow"><h3 style="font-size:1.9rem">{T(C,h)}</h3><p>{T(C,p)}</p></div>',f'<div>{img(X(C,im),X(C,h),"ph cover")}</div>')+f'</div><div class="quotes clips" tabindex="0" role="group" aria-label="{T(C,h)}">'+''.join(f'<div class="vid">{play(v,X(C,j))}<p class="say">{T(C,j)}</p></div>' for v,j in zip(CV[n],qs))+'</div>' for n,(h,p,im,qs) in enumerate(tr)),'','',head(T(C,23)))
    why=[(4,(6,7),5),(8,(10,11),9),(12,(14,15),13),(16,(18,19,20,21),17)]
    b+=sec(''.join(tale(T(C,h),X(C,im),Ps(C,*ps)) for h,ps,im in why),'mintp')
    b+=sec(f'<ul class="for">{"".join(f"<li>{T(P,i)}</li>" for i in rng(4,16))}</ul><div class="gets" style="margin-top:56px">{"".join(f"<div><h3>{T(P,i)}</h3></div>" for i in [93]+list(rng(100,105)))}</div>','blush','',head(T(P,3)))
    b+=sec(techs(),'mint','',head(f'{T("kj-client-treatments-2",50)}',f'<p>{T(C,51)}</p><div style="max-width:560px;margin-top:20px">{play("1LwUJGVrflk","Katy performing brows, eyes and lip treatments")}</div>'))
    b+=sec('<div class="acc">'+''.join(f'<details><summary>{T(C,h)}</summary><div class="in flow">{Ps(C,*ps)}</div></details>' for h,ps in [(45,(47,48)),(99,(101,102,103)),(104,(106,107,108)),(109,(111,112,113)),(114,(116,117,118))])+'</div>')
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(C,33)}</h2><p class="lead">{T(C,35)}</p>{play("S44adYmQR38","Katy Jobbins Portfolio")}</div><div class="flow"><h3>{T(P,22)}</h3>{Ps(P,23)}<h3>{T(P,55)}</h3>{Ps(P,56,57,58)}</div></div>','blush')
    ts=[n for n in nodes(P) if n['k']=='testi']
    b+=sec('<div class="gets">'+''.join(q(n['who'],n['ps'],n['im']) for n in ts)+'</div>'+f'<div class="tale" style="margin-top:72px"><div class="l"><h2>{T(P,60)}</h2></div><div class="flow">{Ps(P,61,62)}</div></div><div class="tale"><div class="l"><h2>{T(P,79)}</h2></div><div class="flow">{Ps(P,80,81,82,83)}</div></div>','mintp')
    page('treatments','Client Treatments - Katy Jobbins Permanent Makeup',b+consult())

def paramedical():
    C='kj-paramedical-tattooing'
    b=f'<section class="hero"><div class="wrap"><div class="copy"><h1>{T(C,0)}</h1><p class="lead">{T(C,1)}</p><p>{T(C,3)}</p><div class="btns"><a class="btn" href="mailto:paywithasmile@permanentmakeuptraining.co.uk">paywithasmile@permanentmakeuptraining.co.uk</a></div></div><div class="pic">{img(X(C,2),"",eager=True)}</div></div></section>'
    b+=sec(f'<div class="flow lead" style="max-width:46em">{Ps(C,4,5,6)}</div>')
    b+=sec(''.join(tale(T(C,h),X(C,im),body,big=True) for h,im,body in [(7,9,Ps(C,8,10)+ul(T(C,i) for i in (11,12,13))+Ps(C,14,15)),(16,18,Ps(C,17,19,20,21)),(22,24,Ps(C,23,*rng(25,29)))]),'mintp')
    vs=[n for n in nodes(C,33,45) if n['k']=='vid']
    b+=sec(vids(vs)+f'<p style="margin-top:36px;max-width:60ch">{T(C,31)}</p><p>{T(C,32)}</p>','blush','',f'<div class="split" style="margin-bottom:56px"><h2>{T(C,30)}</h2><div>{play("xHD34bMft0Q","Areola Reconstructive Tattooing")}</div></div>')
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(C,45)}</h2>{Ps(C,46,47,48)}</div><div>{img(X(C,58),"Katy with client Bobby","ph")}</div></div>')
    b+=sec(f'<h3>{T(C,49)}</h3><div class="gallery six" style="margin:22px 0 60px">{"".join(img(X(C,i)) for i in rng(50,55))}</div><div class="split top-al"><div class="flow"><h3>{T(C,57)}</h3><p>{T(C,60)}</p></div><div class="flow"><h3>{T(C,61)}</h3>{Ps(C,62,63)}{q("Debbie",[X(C,71)],X(C,69))}</div></div><div class="gallery" style="margin-top:30px">{"".join(img(X(C,i)) for i in rng(64,68))}</div>','mintp')
    b+=sec(split(X(C,73),'Paramedical training',f'<h2>{T(C,72)}</h2><h3>{T(C,74)}</h3><p>{T(C,75)}</p><form data-subject="Training In Paramedical Reconstructive Tattooing">{field('Your Name (required)','text','name')}{field('Your Email (required)','email','email')}{field('Telephone (required)','tel','tel')}<button class="btn">Contact</button></form>'),'blush')
    page('paramedical','Paramedical Tattooing - Katy Jobbins Permanent Makeup',b)

def gift():
    b=f'''<section class="hero"><div class="wrap"><div class="copy"><h1>Give the Gift of Permanent Beauty With Industry Expert Katy Jobbins …</h1><p class="lead">They’ll Love You Forever!</p><p>Treat Your Friends, Mum, Grandma, Sister, Daughter, Niece or Aunt to a Gift They Will Never Forget</p><div class="btns"><a class="btn" href="https://katyjobbins.com/gift-voucher/">Gift Voucher</a></div></div>{heropic()}</div></section>'''
    b+=sec('<div class="stats"><div><b>£50</b></div><div><b>£100</b></div><div><b>£200</b></div><div><b>£500</b></div></div>','','',head('Gift vouchers can be purchased in quantities of £50, £100, £200, or £500 and they are valid for a whole 12 months from the date purchased.'))
    page('gift-voucher','Gift Voucher - Katy Jobbins Permanent Makeup',b+consult())

# ---------- TRAINING
def training():
    b=f'''<section class="hero"><div class="wrap"><div class="copy"><h1>Learn Permanent Makeup. Build Your Own Business.</h1><p class="lead">1-to-1 Permanent Makeup Training with Katy Jobbins</p><div class="btns"><a class="btn" href="#options">Training Package Options</a><a class="btn alt" href="#students">Meet our students</a></div><div class="awards2"><p><b>2026 National 1st Place</b>Training Academy<br>GB Beauty Awards</p><p><b>2026 National 1st Place</b>Permanent Makeup Artist<br>GB Beauty Awards</p></div></div>{heropic()}</div></section>
<section class="strip"><div class="wrap four"><div><h3>15+ years</h3><p>in permanent makeup &amp; training</p></div><div><h3>Almost 1,000</h3><p>students trained</p></div><div><h3>Complete beginners &amp; existing artists</h3><p>supported</p></div><div><h3>1-to-1</h3><p>training in Sussex</p></div></div></section>'''
    b+=sec(options(),'','choose',head(T(H,253),f'<p class="lead">{T(H,254)}</p>'))
    b+=sec(quotes([n for n in nodes(H,2,17) if n['k']=='testi']),'mintp','students',head(T(H,1)))
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(H,26).replace("🏆","").strip()}</h2>{Ps(H,28,29)}</div><div>{play("ucStvAml_ho","The Moment We Were Named the UK’s No.1 Training Centre")}</div></div><div class="tale" style="margin-top:72px"><div class="l"><h2>{T(H,30)}</h2></div><div class="flow">{Ps(H,31,32,33)}</div></div>')
    b+=sec('<div class="gets two">'+''.join(f'<div><h3>{T(H,i)}</h3><p class="sub">{T(H,i+1)}</p><p>{T(H,i+2)}</p></div>' for i in (40,43,46,49))+'</div>','blush','',head(T(H,39)))
    gg=[(72,[73]),(74,[75]),(76,[77]),(78,[79]),(80,[81,82]),(83,[84]),(85,[86]),(87,[88]),(89,[90]),(91,[92]),(93,[94]),(95,[96])]
    b+=sec('<div class="gets">'+''.join(f'<div><h3>{T(H,h)}</h3><div class="flow">{Ps(H,*p)}</div></div>' for h,p in gg)+'</div>','','',head(T(H,70),f'<p class="lead">{T(H,71)}</p>'))
    b+=sec(split(X(H,103),'Katy with Mentor of the Year award 2023',f'<h2>{T(H,97)}</h2><p class="lead">{T(H,98)}</p><h3>{T(H,100)}</h3>{Ps(H,101,102,104)}','top-al'),'mint')
    b+=sec(quotes([n for n in nodes(H,52,70) if n['k']=='testi']),'mintp','',head(T(H,163)))
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(K,77)}</h2><p class="lead">{T(K,78)}</p><h3>{T(K,81)}</h3>{Ps(K,*rng(82,87))}</div><div class="flow">{img(X(K,79),"Katy Jobbins with her student Claire","ph")}<p>{T(K,80)}</p></div></div>')
    b+=STATS('blush')
    b+=sec(f'<div class="split"><div>{play("PVsoFRRuadA","If You Wonder If There Is More To Life")}</div><div class="flow"><h2>{T(H,121)} {T(H,122)}</h2></div></div>')
    b+=sec('<div class="gets">'+''.join(f'<div><h3>{T(K,h)}</h3><p>{T(K,h+1)}</p></div>' for h in (98,101,104))+f'</div><div class="split" style="margin-top:72px"><div>{play("TYrytl9NY_g","How I Got Started In Permanent Makeup")}</div><div class="flow"><h2>{T(H,149)}</h2><p class="lead">{T(H,150)}</p></div></div>','','',head(T(K,96)))
    b+=sec(f'<div class="split"><div class="flow"><h2>{T(H,36)}</h2><h3>{T(H,37)}</h3>{Ps(H,38)}</div><div>{play("NiJo9TdoEWo","Rich House, Poor House")}</div></div>','navy')
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(K,65)}</h2><p class="lead">{T(K,66)}</p>{Ps(K,68,69,70,71)}</div><div class="flow">{Ps(K,*rng(72,75))}{img(X(K,76),"ABT accredited")}</div></div>','mintp')
    b+=sec(steps(),'','next',head(T(H,412)))
    b+=download(T(H,21),T(H,22),T(H,23),T(H,25),T(H,18),T(H,19),more=f'<p>{T(H,24)}</p>')
    b+=sec(f'<div class="split"><div class="flow"><h2>{T(H,425)}</h2><p><a href="https://permanentmakeuptraining.co.uk/12-things-must-know-invest-permanent-makeup-training">{T(H,426)}</a></p></div><div><a href="https://permanentmakeuptraining.co.uk/12-things-must-know-invest-permanent-makeup-training">{img(X(H,427),"12 things you must know about permanent makeup training","ph")}</a></div></div>')
    page('training','Permanent Makeup Training Academy',b+blog())

def blog():
    U='https://permanentmakeuptraining.co.uk/'
    art=[(429,'how-you-should-greet-your-clients-as-a-permanent-makeup-artist'),(433,'do-you-want-to-know-a-little-more-about-a-new-career-as-a-permanent-makeup-or-microblading-specialist-in-2019'),(436,'full-inside-story-on-training-with-katy-jobbins-at-the-permanent-makeup-training-academy'),(439,'what-is-your-current-occupation'),(442,'2328'),(445,'50-training-locations-nationwide'),(448,'why-train-in-permanent-makeup-with-katy-jobbins'),(451,'make-96000-year-permanent-makeup-technician'),(454,'why-people-have-permanent-makeup-treatment')]
    lat=[(470,'exciting-news-katy-jobbins-shortlisted-for-three-national-industry-awards'),(473,'permanent-makeup-training-academy-latest-news'),(476,'wonderful-karen-came-back-for-an-inspirational-boost-3-years-after-i-originally-trained-her'),(479,'happy-assessment-day-to-my-wonderful-dream-student-sarah'),(482,'i-caught-up-with-the-amazing-nadine-hill-4-years-after-i-trained-her'),(485,'like-sonya-were-all-the-artists-of-our-own-life')]
    l=''.join(f'<li>{img(X(H,i))}<span><a href="{U}{s}">{T(H,i+1)}</a><time>{T(H,i+2)}</time></span></li>' for i,s in lat)
    a=''.join(f'<a class="opt" href="{U}{s}">{img(X(H,i))}<div class="b"><h3>{T(H,i+1)}</h3><p>{T(H,i+2)}</p><span class="go">Read more</span></div></a>' for i,s in art)
    return sec(f'<ul class="news">{l}</ul><div class="opts three" id="arts" style="margin-top:56px">{a}</div><div class="btns" style="margin-top:36px"><a class="btn alt" href="{NEWS}">Click to See More Blog Articles</a></div>','mintp','news',head(T(H,469)))
def audience(p,slug,h1,sub):
    ns=nodes(p); S=[dict(h=None,it=[])]
    for n in ns:
        if n['k']=='H2': S.append(dict(h=n['x'],it=[]))
        else: S[-1]['it'].append(n)
    def low(s): return (s or '').lower()
    form=next(s for s in S if low(s['h']).startswith('thinking of')); fi=form['it']
    inst=next((s['h'] for s in S if low(s['h']).startswith('instantly download')),'')
    dl=next(s for s in S if low(s['h']).startswith('instantly download'))
    qt=[n['x'] for n in dl['it'] if n['k'] in('H3','H4','P')]
    # remember the testimonials that sit with the form
    testi=[n for n in fi if n['k']=='testi']; fp=[n['x'] for n in fi if n['k'] in('H4','P')]
    im={'salon-owners':X(H,256),'mums':X(H,261),'new-career':X(H,266),'retraining':X(H,271)}[slug]
    jump='<nav class="jump" aria-label="On this page"><div class="wrap">'
    body='';buf=[];tone=[0];anchors=[]
    tones=['','mintp','','blush']
    def tn(): tone[0]+=1; return tones[tone[0]%4]
    def flush():
        nonlocal body,buf
        if buf: body+=sec(''.join(buf),tn()); buf=[]
    def render(it):
        out='';li=[];tq=[];vq=[];ims=[]
        def fl():
            nonlocal out,li,tq,vq
            if li: out+=ul(li); li=[]
        for n in it:
            if n['k']!='LI': fl()
            if n['k']=='P': out+=f'<p>{E(n["x"])}</p>'
            elif n['k']=='LI': li.append(E(n['x']))
            elif n['k'] in('H3','H4'): out+=f'<h3>{E(n["x"])}</h3>'
            elif n['k']=='IMG' and 'ytimg' in n['x']: out+=play(re.search(r'/vi/([\w-]+)/',n['x'])[1],'What Our Students Say')
            elif n['k']=='IMG': ims.append(n['x'])
            elif n['k']=='testi': tq.append(n)
            elif n['k']=='vid': vq.append(n)
        fl(); return out,ims,tq,vq
    i=0
    while i<len(S):
        s=S[i];h=low(s['h']);i+=1
        if s['h'] is None or s is form or s is dl: continue
        if s['h'].startswith(('For Salon Owners, Hair & Beauty Prof',)): continue
        if h.startswith('to get even more details') or h.startswith('download the latest'):
            _,_,tq,_=render(s['it'])
            flush()
            if h.startswith('to get even'):
                pp=[n['x'] for n in s['it'] if n['k'] in('H3','P')]
                body+=download(E(s['h']),'',E(pp[0]),E(pp[1]),id='details')
            else: body+=f'<section class="sec navy"><div class="wrap flow"><h2>{E(s["h"])}</h2><div class="btns"><a class="btn" href="#options">Training Package Options</a></div></div></section>'
            if tq: body+=sec(quotes(tq),'mintp')
            continue
        if re.match(r'#industry secret',h):
            flush();acc='';first=len(anchors)
            j=i-1
            while j<len(S) and re.match(r'#industry secret',low(S[j]['h'])):
                o,_,_,_=render(S[j]['it'][1:]); acc+=f'<details><summary><small>{E(S[j]["h"])}</small>{E(S[j]["it"][0]["x"])}</summary><div class="in flow">{o}</div></details>'; j+=1
            i=j; body+=sec(f'<div class="acc">{acc}</div>'); continue
        if re.match(r'#\d ',h):
            g='';j=i-1
            while j<len(S) and re.match(r'#\d ',low(S[j]['h'])):
                o,_,tq,_=render(S[j]['it']); g+=f'<div><h3>{E(S[j]["h"])}</h3><div class="flow">{o}</div></div>'; j+=1
            i=j; body+=sec(f'<div class="gets">{g}</div>','mintp'); continue
        if h=='# step 1':
            g=[]
            j=i-1
            while j<len(S) and (low(S[j]['h']).startswith('# step') or low(S[j]['h']).startswith('tel:')):
                if low(S[j]['h']).startswith('tel'): g[-1]+=f'<span class="tel">{E(S[j]["h"])}</span>'+''.join(f'<p>{E(n["x"])}</p>' for n in S[j]['it'] if n['k'] in('H4','P'))
                else:
                    hs=[n['x'] for n in S[j]['it'] if n['k']=='H3']; g.append(f'<b>{E(S[j]["h"])}</b><h3>{E(hs[0])}</h3>'+('<a class="btn" href="#options">Training Package Options</a>' if len(hs)>1 else ''))
                j+=1
            i=j; body+=sec('<ol class="steps">'+''.join(f'<li>{x}</li>' for x in g)+'</ol>','mintp'); continue
        if h.startswith('oops'):
            flush(); m={'FOR SALON':('salon-owners',256),'FOR BUSY':('mums',261),'A NEW':('new-career',266),'FOR RETR':('retraining',271)}
            ot=''.join(opt(sl,X(H,ix),H,ix+2,ix+3,ix+4,ix+1) for k,(sl,ix) in m.items() if sl!=slug)
            body+=sec(f'<div class="opts">{ot}</div>','mint','',head(E(s['h']))); continue
        o,ims,tq,vq=render(s['it'])
        if 'free gift' in h: o+='<div class="btns"><a class="btn" href="https://katyjobbinsmasterclass.com/freeminimasterclasstotry">Click To Get Your Free Mini Masterclass</a></div>'
        if h.startswith('here are a few of our industry'):
            flush(); body+=sec('<div class="gallery whole">'+''.join(img(x,'Industry award wins') for x in ims)+'</div>','','',head(E(s['h'])))
            if tq: body+=sec(quotes(tq),'mintp')
            continue
        lab={'who will be training':'trainer','discover the best kept':'secrets','here’s what to do next':'next','the 6 essential':'essentials','don’t just take our word':'track','click below to see some of my re-training':'track','what our students':'say'}
        aid=next((v for k,v in lab.items() if h.startswith(k)),'')
        if aid: anchors.append((aid,s['h'])); flush()
        a=f' id="{aid}"' if aid else ''
        solo=not o and not ims
        if solo or vq and not ims:
            flush(); body+=f'<section class="sec {tn()}" {a} ><div class="wrap">{head(E(s["h"]),o)}{vids(vq) if vq else ""}</div></section>'
        else:
            buf.append(tale(E(s["h"]),ims[0] if ims else None,o+"".join(img(x) for x in ims[1:]),a))
            if len(buf)>=3 or tq or vq: flush()
            if vq: body+=sec(vids(vq),tn())
        if tq: flush(); body+=sec(quotes(tq),'mintp')
    flush()
    f=download(E(form['h']),E(fp[0]),E(fp[1]),E(fp[2]),E(qt[0]),E(qt[1]))
    links='<a href="#options">Training Package Options</a>'+''.join(f'<a href="#{a}">{E(h)}</a>' for a,h in anchors if len(h)<48)+'<a href="reviews.html">Reviews</a>'
    top=f'<section class="hero"><div class="wrap"><div class="copy"><h1>{h1}</h1><p class="lead">{sub}</p><div class="btns"><a class="btn" href="#options">Training Package Options</a><a class="btn alt" href="tel:+441444300157">Tel: 01444 300157</a></div></div><div class="pic">{img(im,"",eager=True)}</div></div></section>'
    page(slug,N[slug]+' - Permanent Makeup Training Academy',top+jump+links+'</div></nav>'+f+(sec(quotes(testi),'mintp') if testi else '')+body)

def goodfit():
    F='are-we-a-good-fit';ns=R[F]
    qs=[];cur=None;
    for t,x in ns[:82]:
        if t=='H3': cur=[x,[]];qs.append(cur)
        elif t=='H2': cur=None
        elif cur and t=='P': cur[1].append(f'<p>{E(x)}</p>')
        elif cur and t=='IMG' and 'ytimg' in x: cur[1].append(play('lRWBzruJXGc','Student video montage'))
    b=f'<section class="hero plain"><div class="wrap"><div class="copy"><h1>{T(F,2)}</h1><p class="lead">{T(F,0)}</p><p>{T(F,1)}</p></div></div></section>'
    b+=sec('<div class="acc">'+''.join(f'<details{" open" if n==0 else ""}><summary>{E(h)}</summary><div class="in flow">{"".join(b_)}</div></details>' for n,(h,b_) in enumerate(qs))+'</div>')
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(F,8)}</h2><p>{T(F,9)}</p></div><div class="flow"><h3>By eMail:</h3><p>{T(F,11)}</p><h3>By Phone</h3><p>{T(F,13)}</p></div></div>','blush')
    b+=download(T(F,84),T(F,85),T(F,86),T(F,87),T(F,82),T(F,83))
    page('good-fit','Are We A Good Fit? - Permanent Makeup Training Academy',b)

def reviews():
    allv=[n for n in nodes(H,279,339) if n['k']=='vid'];seen=set();ts=[]
    for n in nodes(H):
        if n['k']=='testi' and n['who'] not in seen: seen.add(n['who']);ts.append(n)
    b=f'<section class="hero plain"><div class="wrap"><div class="copy"><h1>{T(H,276)}</h1><p class="lead">{T(H,277)}</p></div></div></section>'
    b+=sec(vids(allv,99),'','',head(T(H,278).rstrip(':')+':' ))
    b+=sec('<div class="wall" id="wall">'+''.join(q(n['who'],n['ps'],n['im']) for n in ts)+'</div><p class="more"><button class="btn" hidden data-more="wall" data-n="12">Read more</button></p>','mintp','',head(T(H,163)))
    st=[(X(H,i),X(H,i+1)) for i in range(362,396,2)]
    b+=sec('<div class="awd tall">'+''.join(f'<figure>{img(i,t)}<figcaption>{E(t)}</figcaption></figure>' for i,t in st)+'</div>','','',head(T(H,360),f'<p>{T(H,361)}</p>'))
    b+=sec(f'<div class="gallery whole">{"".join(img(X(H,i),"Handwritten student review") for i in (353,354,355))}</div><div class="split" style="margin-top:72px"><div class="flow"><h2>{T(H,357)}</h2><p>{T(H,358)}</p><p><a href="https://permanentmakeuptraining.co.uk/katy-jobbins-student-thank-you-card-messages-2">{T(H,356)}</a></p></div><div>{img(X(H,359),"Student thank you cards","ph")}</div></div>','blush','',head(T(H,351),f'<p>{T(H,352)}</p>'))
    b+=download(T(H,249),'',T(H,251),T(H,252))
    page('reviews','Reviews - Permanent Makeup Training Academy',b)

def letter():
    C='kj-personal-letter';L=R[C]
    b=f'<section class="hero"><div class="wrap"><div class="copy"><h1>{T(C,0)}</h1><p class="lead">{T(C,1)}</p></div>{heropic()}</div></section>'
    S=[[None,[]]]
    for t,x in L[2:84]:
        if t in('H2','H3'): S.append([x,[]])
        else: S[-1][1].append((t,x))
    # headings with nothing under them lead into the next section
    out='';tone=0;grp=[]
    def one(h,it):
        o='';li=[];im=[]
        for t,x in it+[('','')]:
            if t=='LI': li.append(E(x));continue
            if li: o+=ul(li);li=[]
            if t=='P': o+=f'<p>{E(x)}</p>'
            elif t=='IMG': im.append(x)
        g=''
        if len(im)>2: g='<div class="gallery">'+''.join(img(x,big=True) for x in im)+'</div>';im=[]
        return tale(E(h),im[0] if im else None,o+g+''.join(img(x) for x in im[1:]))
    S[1][0]=S[1][0]
    body=[f'<div class="flow lead" style="max-width:46em">{"".join(f"<p>{E(x)}</p>" for t,x in S[0][1])}</div>']
    items=[one(h,it) for h,it in S[1:]]
    b+=sec(body[0])
    for k in range(0,len(items),3): b+=sec(''.join(items[k:k+3]),['mintp','','blush',''][k//3%4])
    b+=f'<section class="band"><div class="wrap">{img(X(K,14),"Katy Jobbins")}<figure><blockquote>{T(C,84)}</blockquote><figcaption>{T(C,85)}</figcaption></figure></div></section>'
    page('letter','Personal Letter - Katy Jobbins Permanent Makeup',b+consult())

def awards():
    aw=[(X(H,i),X(H,i+1)) for i in range(191,249,2)]
    aw.sort(key=lambda a:-int(re.search(r'20\d\d',a[1])[0]))
    b=f'<section class="hero plain"><div class="wrap"><div class="copy"><h1>{T(H,189).rstrip(" –")}</h1><p class="lead">{T(H,190)}</p>{AW1}</div></div></section>'
    b+=sec('<div class="awd">'+''.join(f'<figure>{img(i,t)}<figcaption>{E(t)}</figcaption></figure>' for i,t in aw)+'</div>')
    pr=[('Rich House Poor House Changed My Life','rich-house-poor-house-changed-my-life'),('CH5 – Rich House Poor House','ch5-rich-house-poor-house'),('Portsmouth Observer','portsmouth-observer'),('Daily Mail','daily-mail'),('The Guardian','the-guardian'),('The SUN','the-sun'),('Channel 5','channel-5'),('BATTLE Observer','battle-observer')]
    pk=[('CHICHESTER Observer','chichester-observer'),('SPA Elemental','spa-elemental'),('SUSSEX Life','sussex-life'),('SALON Today','salon-today'),('THE Argus','the-argus'),('MID Sussex Times','mid-sussex-times')]
    b+=sec('<ul class="press">'+''.join(f'<li><a href="https://permanentmakeuptraining.co.uk/project/{s}">{E(t)}</a></li>' for t,s in pr)+''.join(f'<li><a href="https://katyjobbins.com/project/{s}/">{E(t)}</a></li>' for t,s in pk)+'</ul>','mint','press',head(T(H,152),f'<p>{T(H,153)}</p>'))
    b+=sec(f'<div class="split"><div class="flow"><h2>{T(H,36)}</h2><h3>{T(H,37)}</h3>{Ps(H,38)}</div><div>{play("NiJo9TdoEWo","Rich House, Poor House")}</div></div>')
    page('awards','Awards - Katy Jobbins Permanent Makeup',b+consult())

def artist():
    C='kj-international-artist-3'
    b=f'<section class="hero"><div class="wrap"><div class="copy"><h1>“{T(C,0)}</h1><p class="lead">{T(C,1)}</p></div><div class="pic">{img(X(C,2),"Katy Jobbins, artist",eager=True)}</div></div></section>'
    b+=sec(split(X(K,19),'Katy Jobbins the artist',f'<h2>{T(K,20)}</h2><p class="lead">{T(K,21)}</p>'))
    arts=''
    for i in range(12,82):
        if R[C][i][0]=='IMG':
            t=X(C,i+2);m=re.search(r'Copies: (\S+) (Price: £\d+(?: / Face)?) (Original.*)',t)
            nm=re.sub(r' Artwork.*','',X(C,i+1)); mm=re.search(r'\S+@\S+',m[3])[0]
            arts+=f'<figure>{img(X(C,i),nm+" by Katy Jobbins",big=False)}<figcaption><h3>{E(nm)}</h3>Copies: {m[1]} &nbsp; {E(m[2])}<br><a href="mailto:{mm}">{mm}</a></figcaption></figure>'
    b+=sec(f'<div class="art">{arts}</div>','mintp','',head('Original Commissions like this can be order by email at artcommissions@katyjobbins.com'))
    b+=sec(f'<div class="split top-al"><div class="flow"><h2>{T(C,5)}</h2><p class="lead">{T(C,6)}</p><p>{T(C,7).replace("(left/above:) ","")}</p></div><div class="gallery whole">{img(X(C,8),"Absolute Brighton cover")}{img(X(C,9),"Katy in Absolute Brighton")}</div></div>')
    ts=[n for n in nodes(C) if n['k']=='testi']
    b+=sec('<div class="gets">'+''.join(q(n['who'],n['ps'],n['im']) for n in ts)+'</div>','blush','',head(T(C,10),f'<p class="lead">{T(C,11)}</p>'))
    page('artist','International Artist - Katy Jobbins Permanent Makeup',b+consult())

def contact():
    b='''<section class="hero plain"><div class="wrap"><div class="copy"><h1>Contact</h1><div class="btns"><a class="btn" href="tel:+441444300157">Tel: 01444 300157</a><a class="btn alt" href="mailto:info@permanentmakeuptraining.co.uk">info@permanentmakeuptraining.co.uk</a></div></div></div></section>'''
    b+=sec('''<div class="gets contact"><div class="flow"><h2>Contact By Post</h2><h3>Permanent Makeup Training Academy</h3><p><b>Head Office:</b></p><address>More House Business Centre<br>Ditchling Road<br>Wivelsfield<br>Sussex<br>RH17 7RE</address><p><a href="https://www.google.com/maps/search/?api=1&amp;query=More+House+Business+Centre+Ditchling+Road+Wivelsfield+RH17+7RE">Head Office Google Map</a></p></div>
<div class="flow"><h2>Also able to train at</h2><p><b>London Harley Street Clinic:</b></p><address>10 Harley Street, London, W1G 9PF</address></div>
<div class="flow"><h2>Contact By Phone</h2><p><a href="tel:+441444300157">Tel: 01444 300157</a></p><h2>Contact By eMail</h2><p style="overflow-wrap:anywhere"><a href="mailto:info@permanentmakeuptraining.co.uk">info@permanentmakeuptraining.co.uk</a></p></div></div>''')
    b+=consult()+download(T(H,21),T(H,22),T(H,23),T(H,25),T(H,18),T(H,19),c='mintp')
    page('contact','Contact - Katy Jobbins Permanent Makeup',b)

home();treatments();paramedical();gift();training()
S='salon-owners-hair-beauty-professionals';M='mums-either-now-or-in-the-future';V='ive-never-trained-in-beauty-before';Z='help-i-trained-elsewhere'
audience(S,'salon-owners',T(S,0),T(S,1));audience(M,'mums',T(M,0),T(M,1));audience(V,'new-career',T(V,0),T(V,1));audience(Z,'retraining',T(Z,0),T(Z,1))
goodfit();reviews();letter();awards();artist();contact()
json.dump(IM,open('data/images.json','w'),indent=0)
print(len(IM),'images')
