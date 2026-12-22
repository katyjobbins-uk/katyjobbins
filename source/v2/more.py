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
    # text outside any block gets its own paragraph
    return h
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
    page(p['slug'],p['title']+' | Permanent Makeup Training Academy',desc,body+options(g='g-mint'),'g-navy')

# ---------- news index
fl=[('all','Everything'),('students','Student stories'),('clients','Client treatments'),('advice','Advice'),('press','In the press'),('newsletters','Newsletters')]
card=lambda p:f'<article class="story news" data-t="{p["t"]}"><a href="{p["slug"]}.html">{nimg(p["img"],"",p["iw"],p["ih"]) if p["img"] else ""}<h3>{esc(p["title"])}</h3><p class="who">{nice(p["date"])}</p></a></article>'
b=opener('News','Student success stories, client treatments, advice and press from the Permanent Makeup Training Academy since 2013.')
b+=band('<h2 class="sr">All news</h2><div class="filter" role="group" aria-label="Filter news">'+''.join(f'<button data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{n}</button>' for k,n in fl)+'</div><p class="count" aria-live="polite"></p><div class="stories" id="wall" data-unit="post">'+''.join(card(p) for p in POSTS)+'</div><p class="morewrap"><button class="btn line" id="more" hidden>Show more news</button></p>','','stories')
page('news','News | Permanent Makeup Training Academy','Student success stories, client treatments, advice and press from the Permanent Makeup Training Academy.',b+options(g='g-mint'),'g-navy')

# ---------- extra pages, word for word
EXTRA=[('prospectus','Permanent Makeup Training Prospectus','Everything you need to know about getting started in the permanent makeup industry.',True),
 ('women-in-business','Women in Business 2 Day Mastermind Live Event','A live 2 day women (and couples) in business mastermind event with Paul Bate and Katy Jobbins.',False),
 ('student-written-reviews','Student Written Reviews – Why did you train with us','Handwritten reviews from students on why they chose the Permanent Makeup Training Academy.',True),
 ('thank-you-cards','Katy Jobbins Student Thank You Card Messages','Thank you cards from Katy Jobbins’s students.',True),
 ('thank-you-cards-2','Katy Jobbins Student Thank You Card Messages','More thank you cards from Katy Jobbins’s students.',True),
 ('privacy-policy','Privacy Policy','Privacy policy for The Permanent Makeup Training Academy Ltd.',False),
 ('terms-and-conditions','Terms and Conditions','Terms and conditions for the Permanent Makeup Training Academy website.',False)]
for slug,t,desc,opt in EXTRA:
    h=N['pages'][slug]['html']
    h=re.sub(r'^\s*(PRIVACY POLICY|Terms and Conditions \(“Terms”\))\s*','',h)
    h=re.sub(r'^<h3>(.*?)</h3>',r'<p><strong></strong></p>',h)
    page(slug,t+' | Permanent Makeup Training Academy',desc,opener(t)+band(prose(h,t),'')+(options(g='g-mint') if opt else ''),'g-navy')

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
