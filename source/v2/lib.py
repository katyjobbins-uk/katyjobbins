import json,re,html,os,shutil
from art import F,lips
ROOT='/home/user/site/';OUT=ROOT+'v2/out/'
MAIL='info@permanentmakeuptraining.co.uk';TEL='+441444300157'
S=json.load(open(ROOT+'v2/stories.json'))
for o in S['v']:
    if len(o['tags'])>2: o['tags']=['retrained']
for o in S['t']:
    if 'salon' in o['tags'] and 'retrained' in o['tags'] and 'career' not in o['tags']: o['tags'].remove('retrained')
    if len(o['tags'])>2: o['tags']=[]
dims=json.load(open(ROOT+'data/dim.json'));used=set();faces=set()
esc=lambda s:html.escape(s,False)
def E(s):
    s=esc(s)
    s=re.sub(r'(?<![\w@./>])([\w.]+@[\w.]+\w)',r'<a href="mailto:\1">\1</a>',s)
    return re.sub(r'01444 300157',f'<a class="tel" href="tel:{TEL}">01444 300157</a>',s)
def img(n,alt='',cls='',eager=False):
    used.add(n);d=dims.get('assets/img/'+n+'.webp')
    return f'<img src="assets/img/{n}.webp" alt="{html.escape(alt,True)}"'+(f' width="{d[0]}" height="{d[1]}"' if d else '')+(f' class="{cls}"' if cls else '')+('' if eager else ' loading="lazy"')+'>'
def face(n,cls='',box=None,label='',fit='xMidYMid slice'):
    faces.add(n);f=F[n];vb=box or f'0 0 {f["w"]} {f["h"]}'
    a=f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="face {cls}" viewBox="{vb}" preserveAspectRatio="{fit}" {a}><use href="#{n}" width="{f["w"]}" height="{f["h"]}"/></svg>'
def defs():
    if not faces: return ''
    o=''.join(f'<symbol id="{n}" viewBox="0 0 {F[n]["w"]} {F[n]["h"]}"><path class="ink" fill-rule="evenodd" d="{F[n]["ink"]}"/>{lips(n)}</symbol>' for n in sorted(faces))
    faces.clear();return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{o}</svg>'
def P(*a): return ''.join(f'<p>{E(x)}</p>' for x in a)
def UL(*a): return '<ul class="list">'+''.join(f'<li>{E(x)}</li>' for x in a)+'</ul>'
def btn(t,h,c=''): return f'<a class="btn {c}" href="{h}">{esc(t)}</a>'
def btns(*b): return '<div class="btns">'+''.join(b)+'</div>'
def band(body,g='',id='',cls=''): return f'<section class="band {g} {cls}"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="in">{body}</div></section>'
def two(a,b,cls=''): return f'<div class="two {cls}"><div>{a}</div><div>{b}</div></div>'
def head(h,p=''): return f'<header class="head"><h2>{E(h)}</h2>{f"<p>{E(p)}</p>" if p else ""}</header>'
def play(v,label,cls=''): return f'<a class="play {cls}" data-v="{v}" href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener" aria-label="Play video: {html.escape(label,True)}"><img src="assets/img/yt-{v}.webp" alt="" width="480" height="270" loading="lazy"><i></i></a>'
def faq(items,openfirst=True): return '<div class="faq">'+''.join(f'<details{" open" if openfirst and i==0 else ""}><summary>{E(q)}</summary><div>{a if a.startswith("<") else P(a)}</div></details>' for i,(q,a) in enumerate(items))+'</div>'
def quote(txt,who,im=''): return f'<figure class="big">{img(im,"") if im else ""}<blockquote>{esc(txt)}</blockquote><figcaption>{esc(who)}</figcaption></figure>'
def strip(o): return re.sub(r'\s*”?\s*$','',o).strip()
def story(o,vidcard):
    tags=' '.join(o['tags'])
    if vidcard:
        return f'<article class="story" data-t="{tags}">{play(o["v"],o["who"]+", "+o["h"])}<h3>{esc(o["h"])}</h3><p class="who">{esc(o["who"])}</p><details><summary>Read more</summary>{"".join(f"<p>{esc(x)}</p>" for x in o["ps"])}</details></article>'
    ps=[x for x in o['ps'] if x.strip()]
    # written reviews: one pair of quote marks around the whole review
    if ps and not ps[0].startswith('“') and not re.match(r'\d+ \w+ On:',ps[0]):
        ps[-1]=re.sub(r'[”"]\.?\s*$','',ps[-1].rstrip());ps[0]='“'+ps[0];ps[-1]+='”'
    return f'<article class="story said" data-t="{tags}"><p class="who">{img(o["im"][:-5],"") if o["im"] else ""}<span>{esc(o["who"])}</span></p>{"".join(f"<p>{esc(x)}</p>" for x in ps)}</article>'
def stories(tag,n=6,said=3):
    v=[o for o in S['v'] if tag in o['tags']][:n];t=[o for o in S['t'] if tag in o['tags']][:said]
    return '<div class="stories">'+''.join(story(o,1) for o in v)+''.join(story(o,0) for o in t)+'</div>'
def field(l,t,a): return f'<label>{l}<input name="{a}" type="{t}" autocomplete="{a}" required></label>'
# Netlify Forms: Netlify finds these forms in the published HTML and emails each enquiry on.
def form(name,subject,done):
    return f'<form name="{name}" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-done="{html.escape(done,True)}"><input type="hidden" name="form-name" value="{name}"><input type="hidden" name="subject" value="{html.escape(subject,True)}"><p class="sr" aria-hidden="true"><label>Leave this empty<input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
MSG='<p class="formmsg" role="status"></p>'
def consult(g='g-mint',f='f3'):
    return f'''<section class="band {g} ask cons" id="consultation"><div class="in"><header class="cons-head"><h2>Request your free, <span class="nw">no-obligation</span> permanent makeup consultation with Katy</h2><p class="lead">Not sure which treatment is right for you? Come and have a relaxed, no-obligation consultation with Katy at our private Sussex clinic. We can chat through the results you’d love to achieve and the options that would suit you best.</p><p class="call">Or call Sussex Permanent Makeup today on <a href="tel:+441444300157">01444 300157</a></p></header><div class="two"><div class="split3">{img('c-lip-blush-by-katy','Soft lip blush by Katy Jobbins')}</div>
{form('consultation','Permanent makeup consultation','Thank you. We’ve got your details and we’ll contact you soon to discuss possible appointment dates.')}<h3>Book a free consultation</h3><p class="fine">Please enter your name, email address and phone number and we’ll contact you soon to discuss possible appointment dates.</p>{field('Your name','text','name')}{field('Your email','email','email')}{field('Your phone number','tel','tel')}<button class="btn">Request my consultation</button>{MSG}</form></div></div></section>'''
def options(h='Download the latest training package options',g='g-blush',what='prices, training locations, who you’ll be training with and your full start-up kit'):
    return f'''<section class="band {g} ask" id="options"><div class="in two"><div><h2>{E(h)}</h2><p class="lead">Enter your name and email and we’ll send you our latest training package options. They include {what}, plus much, much more.</p><p>Alternatively, email {E(MAIL)} with your full name and address and we can pop a printed copy in the post for you to flick through at home.</p></div>
{form('training-options','Training course options','Thank you. We’ve got your details and we’ll send you the training package options. If you don’t see an email, please check your spam folder.')}<h3>Send me the training options</h3>{field('Your name','text','name')}{field('Your email','email','email')}<label class="ck"><input type="checkbox" name="privacy" value="agreed" required><span>I agree to the <a href="privacy-policy.html">privacy policy</a>.</span></label><button class="btn">Send the course options</button>{MSG}<p class="fine">If you don’t receive an email, please check your spam folder, or just give us a call on {E('01444 300157')}.</p></form></div></section>'''
ALT={'b-2019-08-katy-jobbins-multi-award':'Katy Jobbins with one of her awards','a-2020-02-katy-with-cancer-survivor-client':'Katy with one of her pay with a smile clients','c-training-in-the-clinic':'A training session in our clinic','c-katy-in-her-clinic':'Katy Jobbins in her clinic','c-katy-at-the-hba-awards':'Katy on the red carpet at an awards night','a-2014-11-katy-jobbins-artwork-femmefatale-768x765':'Femme Fatale, a painting by Katy Jobbins','c-katy-jobbins-selfie':'Katy Jobbins'}
def hero(g,h1,lead,cta,f,pos='center',extra='',cls='',label='',fit=''):
    cls+=' panel'
    pic=img(f,label or ALT.get(f,''),'photo',True).replace('<img ',f'<img style="object-position:{pos}" ',1)
    return f'<section class="hero {g} {cls}"><div class="art">{pic}</div><div class="in"><div class="copy"><h1>{h1}</h1><p class="lead">{E(lead)}</p>{btns(*cta)}{extra}</div></div></section>'
NEWS='news.html';MC='https://katyjobbinsmasterclass.com/'
NAV=[('Treatments',[('treatments','Brows, eyes and lips'),('paramedical','Paramedical tattooing'),('gift-voucher','Gift vouchers')]),
('Training',[('training','How the training works'),('salon-owners','For salon owners'),('mums','For busy mums'),('new-career','For a new career'),('retraining','For retraining'),('good-fit','Are we a good fit?')]),
('reviews','Stories'),('About us',[('letter','Our story'),('awards','Awards and press'),('artist','Her paintings')]),('contact','Contact')]
def nav(cur):
    a=lambda s,t:f'<a href="{s}.html"{" aria-current=page" if s==cur else ""}>{t}</a>';o=''
    for x,y in NAV:
        if isinstance(y,str): o+=a(x,y)
        else:
            ex=f'<a href="{NEWS}">News</a><a href="{MC}">Online masterclass</a>' if x=='About us' else ''
            o+=f'<details><summary{" aria-current=true" if cur in [s for s,_ in y] else ""}>{x}</summary><div class="menu">{"".join(a(*z) for z in y)}{ex}</div></details>'
    return o
def page(slug,title,desc,body,g):
    col=lambda t,l:f'<div><h2>{t}</h2>{"".join(f"<a href={chr(34)}{s}{chr(34)}>{n}</a>" for s,n in l)}</div>'
    h=lambda i:[(s+'.html',n) for s,n in NAV[i][1]]
    foot=''
    train=slug in('training','salon-owners','mums','new-career','retraining','good-fit','reviews') or ('id="options"' in body and 'id="consultation"' not in body)
    out=f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{html.escape(desc,True)}">
<link rel="preload" href="assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="assets/site.css"></head><body>
{defs()}<a class="skip" href="#main">Skip to content</a>
<header class="top {g}"><div class="in"><a class="brand" href="index.html"><img class="logo-navy" src="assets/img/pmta-logo-cocoa.webp" alt="" width="161" height="145"><img class="logo-lilac" src="assets/img/pmta-logo-lilac.webp" alt="" width="161" height="145"><span><b>Permanent Makeup Training Academy</b><small>by Katy Jobbins</small></span></a><nav class="nav" id="nav" aria-label="Main">{nav(slug)}</nav><a class="btn sm" href="{'#options' if train else '#consultation' if slug!='contact' else f'tel:{TEL}'}">{'Get course options' if train else 'Free consultation' if slug!='contact' else 'Call the clinic'}</a><button class="burger" aria-label="Menu" aria-controls="nav" aria-expanded="false"><svg width="26" height="16" viewBox="0 0 26 16" aria-hidden="true"><path d="M0 1.5h26M5 8h21M0 14.5h26" stroke="currentColor" stroke-width="2.4"/></svg></button></div></header>
<main id="main">{body}</main>
<footer class="foot g-navy">{foot}<div class="in"><p class="sign">When people feel beautiful, they do beautiful things.</p><div class="cols"><div><h2>Visit</h2><p>Permanent Makeup Training Academy<br>Unit 10, More House Business Centre<br>Ditchling Road, Wivelsfield<br>Sussex RH17 7RE</p><p><a href="tel:{TEL}">01444 300157</a><a href="mailto:{MAIL}">{MAIL}</a></p></div>{col('Treatments',h(0))}{col('Training',h(1)+[('reviews.html','Student stories'),('prospectus.html','Training prospectus')])}{col('About us',h(3)+[(NEWS,'News'),('women-in-business.html','Women in business'),(MC,'Online masterclass'),('contact.html','Contact')])}</div>
<p class="legal"><a href="privacy-policy.html">Privacy</a><a href="terms-and-conditions.html">Terms</a><a href="https://www.facebook.com/Permanentmakeuptrainingacademy">Facebook</a><a href="https://www.youtube.com/channel/UCdw0hfzZ6Uc3K2VKwPvPP2g">YouTube</a><a href="https://www.linkedin.com/in/katy-jobbins-0875a246/">LinkedIn</a></p></div></footer><script src="assets/site.js"></script></body></html>'''
    # face symbols used in the footer or body must be defined on the page
    if faces:
        out=out.replace('<a class="skip"',defs()+'<a class="skip"',1)
    open(OUT+slug+'.html','w').write(out)
