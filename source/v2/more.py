# Content brought across word for word from permanentmakeuptraining.co.uk:
# news posts, extra testimonials, extra pages and the full original letters.
# Katy's own prices were removed when the data was prepared (source/data/news.json).
# Run from build.py, so it shares lib.py's helpers (page, band, play, options...).
import datetime
N=json.load(open(ROOT+'data/news.json',encoding='utf8'))
MONTHS='January February March April May June July August September October November December'.split()
def nice(d):
    try: y,m,dd=map(int,d.split('-')); return f'{dd} {MONTHS[m-1]} {y}'
    except Exception: return ''
def nimg(n,alt,w,h,cls=''):
    return f'<img src="assets/news/{n}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>'
def render(h,label):
    h=re.sub(r'\{\{img:([^|}]+)\|([^|}]*)\|(\d+)\|(\d+)\}\}',lambda m:nimg(m.group(1),m.group(2),m.group(3),m.group(4),'wide' if int(m.group(3))>=500 else ''),h)
    h=re.sub(r'\{\{yt:([\w-]{11})\}\}',lambda m:play(m.group(1),label),h)
    h=re.sub(r'\{\{[^}]*\}\}','',h)
    # a heading that only held a video becomes a plain block
    h=re.sub(r'<h([23])>\s*(<a class="play[^>]*>.*?</a>)\s*</h\1>',r'\2',h)
    return tidy(h)

# old-site leftovers: share bar, empty links, links to files on the old server
OLD=r'https?://(?:www\.)?permanentmakeuptraining\.co\.uk/wp-content/uploads/[^"]*/'
LOCAL=set(os.listdir(OUT+'assets/files')) if os.path.isdir(OUT+'assets/files') else set()
def vid(m):
    b=m.group(1).rsplit('.',1)[0]
    if b+'.mp4' not in LOCAL: return ''
    poster=f' poster="assets/files/{b}.webp"' if b+'.webp' in LOCAL else ''
    label=esc(re.sub(r'[-_]+',' ',b))
    return f'<video class="clip" controls preload="none" playsinline{poster} aria-label="Video: {label}" src="assets/files/{b}.mp4"></video>'
def tidy(h):
    h=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',h)
    h=re.sub(r'\s*Share this page','',h)
    h=re.sub(r'<a [^>]*(?:facebook\.com/sharer|twitter\.com/share|linkedin\.com/shareArticle)[^>]*>.*?</a>\s*','',h,flags=re.S)
    # card galleries open each card full size
    h=re.sub(r'(<div class="cards">.*?</div>)',lambda m:re.sub(r'<p>(<img src="([^"]+)"[^>]*>)</p>',lambda n:f'<p><a href="{n.group(2)}" target="_blank" rel="noopener">{n.group(1)}</a></p>',m.group(1)),h,flags=re.S)
    h=re.sub(r'<a [^>]*href="'+OLD+r'[^"]*\.(?:jpe?g|png|gif)"[^>]*>\s*(<img[^>]*>)\s*</a>',r'\1',h)
    h=re.sub(r'<a [^>]*href="'+OLD+r'([^"/]+\.mp4)"[^>]*>[^<]*</a>',vid,h)
    h=re.sub(r'href="'+OLD+r'([^"/]+\.(?:pdf|gif))"',lambda m:f'href="assets/files/{m.group(1)}"' if m.group(1) in LOCAL else m.group(0),h)
    h=re.sub(r'<a [^>]*href="'+OLD+r'[^"]*"[^>]*>\s*</a>','',h)
    # files that no longer exist on the old server: keep the words, drop the dead link
    h=re.sub(r'<a [^>]*href="'+OLD+r'[^"]*"[^>]*>(.*?)</a>',r'\1',h,flags=re.S)
    # a download link that is only a picture gets a name
    h=re.sub(r'<a href="assets/files/([^"]+)\.pdf">(\s*<img[^>]*alt=""[^>]*>\s*)</a>',lambda m:f'<a href="assets/files/{m.group(1)}.pdf" aria-label="Download {esc(re.sub(r"[-_]+"," ",m.group(1)))} (PDF)">{m.group(2)}</a>',h)
    h=re.sub(r'<a\b[^>]*>\s*</a>','',h)
    h=re.sub(r'<p>\s*</p>','',h)
    # headings start at h2 under the page title, without skipping a level
    lv=[int(x) for x in re.findall(r'<h([2-6])\b',h)]
    if lv and min(lv)>2:
        d=min(lv)-2;h=re.sub(r'<(/?)h([3-6])\b',lambda m:f'<{m.group(1)}h{int(m.group(2))-d}',h)
    elif lv and lv[0]>2:
        i=h.find('<h2');h=re.sub(r'<(/?)h3\b',r'<\1h2',h[:i])+h[i:]
    # vague link text keeps its words but gets a name that says where it goes
    def name(m):
        href,txt=m.group(1),m.group(2)
        t=TITLES.get(href[:-5]) if href.endswith('.html') else re.sub(r'[-_]+',' ',href.rsplit('/',1)[-1].rsplit('.',1)[0])
        return f'<a href="{href}" aria-label="{esc(txt.capitalize())}: {esc(t)}">{txt}</a>' if t else m.group(0)
    h=re.sub(r'<a href="([^"]+)">(click here|read more|here)</a>',name,h,flags=re.I)
    return h
TITLES={p['slug']:p['title'] for p in N['posts']}
def prose(h,label): return f'<div class="prose">{render(h,label)}</div>'
def opener(t,sub='',crumb=''):
    return f'<section class="band g-navy pagehead"><div class="in">{crumb}<h1>{esc(t)}</h1>{f"<p class={chr(34)}date{chr(34)}>{sub}</p>" if sub else ""}</div></section>'

# ---------- news posts
CAT={'student-case-studies':'students','student-testimonial':'students','permanent-makeup-advice':'advice','12-things-to-ask-other-trainers':'advice','in-the-press':'press','newsletters':'newsletters','eyebrow-clients':'clients','eyeliner-clients':'clients','lip-clients':'clients','live-demonstrations':'clients'}
POSTS=N['posts']
for p in POSTS:
    p['t']=' '.join(sorted({CAT[c] for c in p['cats'] if c in CAT}))
    crumb='<p class="crumb"><a href="news.html">News</a></p>'
    fig=f'<p class="lead-img">{nimg(p["img"],"",p["iw"],p["ih"])}</p>' if p['img'] and p['img'] not in p['html'] and '{{yt:' not in p['html'] else ''
    body=opener(p['title'],nice(p['date']),crumb)+band(f'<article class="post">{fig}{prose(p["html"],p["title"])}<p class="back"><a class="btn line" href="news.html">More news</a></p></article>','')
    desc=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>|\{\{[^}]*\}\}',' ',p['html']))).strip()[:155]
    page(p['slug'],p['title']+' | Permanent Makeup Training Academy',desc,body+(consult('g-mint') if p['t'] in ('clients','press','') else options(g='g-mint')),'g-navy')

# ---------- news index
fl=[('all','Everything'),('students','Student stories'),('clients','Client treatments'),('advice','Advice'),('press','In the press'),('newsletters','Newsletters')]
card=lambda p:f'<article class="story news" data-t="{p["t"]}"><a href="{p["slug"]}.html">{nimg(p["img"],"",p["iw"],p["ih"]) if p["img"] else ""}<h3>{esc(p["title"])}</h3><p class="who">{nice(p["date"])}</p></a></article>'
b=opener('News','Student success stories, client treatments, advice and press from the Permanent Makeup Training Academy since 2013.')
b+=band('<h2 class="sr">All news</h2><div class="filter" role="group" aria-label="Filter news">'+''.join(f'<button data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{n}</button>' for k,n in fl)+'</div><p class="count" aria-live="polite"></p><div class="stories" id="wall" data-unit="post">'+''.join(card(p) for p in POSTS)+'</div><p class="morewrap"><button class="btn line" id="more" hidden>Show more news</button></p>','','stories')
page('news','News | Permanent Makeup Training Academy','Student success stories, client treatments, advice and press from the Permanent Makeup Training Academy.',b+consult('g-mint'),'g-navy')

# ---------- extra pages, word for word
EXTRA=[('prospectus','Permanent Makeup Training Prospectus','Everything you need to know about getting started in the permanent makeup industry.',True),
 ('women-in-business','Women in Business 2 Day Mastermind Live Event','A live 2 day women (and couples) in business mastermind event with Paul Bate and Katy Jobbins.',False),
 ('student-written-reviews','Student Written Reviews – Why did you train with us','Handwritten reviews from students on why they chose the Permanent Makeup Training Academy.',True),
 ('thank-you-cards','Katy Jobbins Student Thank You Card Messages','Thank you cards from Katy Jobbins’s students.',True),
 ('thank-you-cards-2','Katy Jobbins Student Thank You Card Messages','More thank you cards from Katy Jobbins’s students.',True),
 ('privacy-policy','Privacy Policy','Privacy policy for The Permanent Makeup Training Academy Ltd.',False),
 ('terms-and-conditions','Terms and Conditions','Terms and conditions for the Permanent Makeup Training Academy website.',False)]
# every thank you card, students' then clients', as one carousel
CARDS=[m for s in('thank-you-cards','thank-you-cards-2') for m in re.findall(r'\{\{img:(tyc-[^|}]+)\|([^|}]*)\|(\d+)\|(\d+)\}\}',N['pages'][s]['html'])]
def carousel(items,label):
    n=len(items)
    slides=''.join(f'<figure class="car-slide" role="group" aria-roledescription="slide" aria-label="{i+1} of {n}"><a href="assets/news/{nm}.webp" class="zoom" aria-label="Open card {i+1} of {n} full size">{nimg(nm,alt,w,hh)}</a></figure>' for i,(nm,alt,w,hh) in enumerate(items))
    return f'<div class="carousel" role="region" aria-roledescription="carousel" aria-label="{esc(label)}"><div class="car-track" tabindex="0">{slides}</div><div class="car-nav"><button class="car-btn" data-dir="-1" type="button" aria-label="Previous card">&#8592;</button><span class="car-count" aria-live="polite">1 / {n}</span><button class="car-btn" data-dir="1" type="button" aria-label="Next card">&#8594;</button></div></div>'
for slug,t,desc,opt in EXTRA:
    h=N['pages'][slug]['html']
    if slug.startswith('thank-you-cards'):
        h=re.sub(r'<div class="cards">.*?</div>',lambda m:'</div>'+carousel(CARDS,'Thank you cards from students and clients')+'<div class="prose">',h,flags=re.S)
    h=re.sub(r'^\s*(PRIVACY POLICY|Terms and Conditions \(“Terms”\))\s*','',h)
    h=re.sub(r'^<h3>(.*?)</h3>',r'<p><strong>\1</strong></p>',h)
    h=re.sub(r'^\s*<h[23]>\s*'+re.escape(t)+r'\s*</h[23]>\s*','',h,flags=re.I)
    page(slug,t+' | Permanent Makeup Training Academy',desc,opener(t)+band(prose(h,t),'')+(options(g='g-mint') if opt else consult('g-mint')),'g-navy')

# ---------- the original full letters, added to the matching pages
LETTER={'good-fit':'Read all of our answers','retraining':'Read Katy’s full letter for anyone who trained elsewhere','new-career':'Read Katy’s full letter for anyone new to beauty','mums':'Read Katy’s full letter for mums','salon-owners':'Read Katy’s full letter for salon owners and beauty professionals','training':'Read more about training with us'}
for slug,label in LETTER.items():
    f=OUT+slug+'.html';s=open(f,encoding='utf8').read()
    sec=band(f'<details class="letter"><summary><span>{esc(label)}</span></summary>{prose(N["pages"][slug]["html"],label)}</details>','','full')
    i=s.rfind('<section',0,s.find('id="options"')) if 'id="options"' in s else s.find('</main>')
    open(f,'w',encoding='utf8').write(s[:i]+sec+s[i:])

# ---------- testimonials not already on the reviews wall
f=OUT+'reviews.html';s=open(f,encoding='utf8').read()
extra=''.join(f'<article class="story said" data-t=""><p class="who"><span>{esc(t["who"])}</span></p>{render(t["html"] if t["html"].startswith("<") else "<p>"+t["html"]+"</p>",t["who"])}</article>' for t in N['tes'])
k='</div><p class="morewrap">';assert k in s
open(f,'w',encoding='utf8').write(s.replace(k,extra+k,1))
print(len(POSTS),'posts,',len(N['tes']),'testimonials,',len(EXTRA),'extra pages')
