import json,re,os,shutil,html,sys
R=sys.argv[1]  # repo root
D='pmt'
sc=json.load(open(D+'/scraped.json',encoding='utf8'));pg=json.load(open(D+'/pages.json',encoding='utf8'));nmap=json.load(open(D+'/nmap.json'))
fname=lambda u:re.sub(r'[/?=&]','-',re.sub(r'.*/uploads/','',u))
stories=json.load(open(R+'/source/v2/stories.json',encoding='utf8'))
PAGES={'are-we-a-good-fit':'good-fit','help-i-trained-elsewhere':'retraining','ive-never-trained-in-beauty-before':'new-career','mums-either-now-or-in-the-future':'mums','salon-owners-hair-beauty-professionals':'salon-owners','home':'training',
 'permanent-makeup-training-prospectus':'prospectus','women-in-business-2-day-mastermind-live-event':'women-in-business','student-written-reviews-why-did-you-train-with-us':'student-written-reviews','katy-jobbins-student-thank-you-card-messages':'thank-you-cards','katy-jobbins-student-thank-you-card-messages-2':'thank-you-cards-2','privacy-policy-2':'privacy-policy','terms-and-conditions-2':'terms-and-conditions'}
LINK={**PAGES,'privacy-policy':'privacy-policy','privacy-policy-3':'privacy-policy','terms-and-conditions':'terms-and-conditions','news':'news','contact':'contact','contact-2':'contact','courses':'training','courses/complete-startup-training-course':'training','download-training-package-options':'training','':'index'}
POSTS={p['slug'] for p in sc['posts']}
taken={'artist','awards','contact','gift-voucher','good-fit','index','letter','mums','new-career','paramedical','retraining','reviews','salon-owners','training','treatments','news'}
assert not (POSTS & (taken|set(PAGES.values()))),POSTS & taken
# Katy's own prices: removed, everything else is kept word for word
CUTS=[
 r'You simply pay the first payment of £1,997 \+ VAT then spread the rest of the course balance over 6 or 10 months\.\s*',
 r'Monthly payments plans start from £300 \+ VAT\.\s*',r'\s*\(normally £1,997 \+ VAT= £2,396\.40\)',r', that she charges up to £1297 per treatment for',
 r'She charges up to £1,300 per treatment and as a result of training with her, your prices will reflect that of who you have trained with\.\s*',
 r' of £1,997 \+ Vat \(= £2,396\.40\)',r'\s*Worth £197\.00',r'She paid Katy £2000\.\s*',
r'At the Permanent Makeup Academy, you will be trained 1 on 1 by Katy Jobbins who currently charges up to £1000\.00 per treatment\.\s*',
 r'\s*charging between £500 (&amp;|&) £1,000 per treatment',
 r'Prices normally vary between £595\.00 and £1295\.00 per treatment[^.<]*\.?\s*',
 r'However, student rates are from\s*(<[^>]+>)*\s*just £95 per treatment, per area, per visit\s*(<[^>]+>)*\s*\.\s*',
 r'\s*\(worth £4764 \+ VAT\)',r'Did you know that Katy charges £397 \+ VAT per month[^.<]*\.\s*']
FORMJUNK=[r'Instantly Download the Latest[^<]*',r'Please Enter Your Name (&amp;|&) Email Address Below[^<]*',r'Please tick to consent[^<]*',r'If you have any problems downloading it[^<]*',r'\(If you don.t receive an email[^<]*',r'Enter your detail[^<]*',r'Share on Facebook[^<]*']
used=set();yts=set();prices=[]
def fix(h,where):
    h=re.sub(r'\[/?(column|message_box|button|space|list|divider|dropcap|sc_embed_player|quote|magicactionbox)[^\]]*\]','',h)
    for c in CUTS:h=re.sub(c,'',h)
    for c in FORMJUNK:h=re.sub(c,'',h)
    def im(m):
        u,alt=m.group(1),m.group(2);n=nmap.get(fname(u))
        if not n:return ''
        used.add(n[0]);return f'{{{{img:{n[0]}|{alt}|{n[1]}|{n[2]}}}}}'
    h=re.sub(r'\{\{img:([^|}]+)\|([^}]*)\}\}',im,h)
    for v in re.findall(r'\{\{yt:([\w-]{11})\}\}',h):yts.add(v)
    def ln(m):
        path=m.group(1).strip('/').split('#')[0]
        if path in POSTS:return f'href="{path}.html"'
        if path in LINK:return f'href="{LINK[path]}.html"'
        for pre,to in (('project','awards'),('press','awards'),('treatments','treatments'),('celebrating-student-success-stories','reviews'),('category','news'),('dt_testimonials','reviews'),('local','training'),('contact','contact')):
            if path==pre or path.startswith(pre+'/'):return f'href="{to}.html"'
        return m.group(0)
    h=re.sub(r'href="https?://(?:www\.)?permanentmakeuptraining\.co\.uk/?([^"]*)"',ln,h)
    h=re.sub(r'<a href="(//pinterest[^"]*|/What-Is[^"]*)">(.*?)</a>',r'',h)
    for _ in range(3):h=re.sub(r'<(strong|em|p|h2|h3|li|blockquote|ul|ol)>\s*</\1>','',h)
    for s in re.findall(r'[^.>]*£\s?[\d,]+[^.<]*(?:VAT|deposit|instal|per month to)[^.<]*',h):prices.append((where,s.strip()[:160]))
    return h.strip()
out=dict(posts=[],tes=[],pages={})
for p in sorted(sc['posts'],key=lambda p:p['date'],reverse=True):
    n=nmap.get(fname(p['img'])) if p['img'] else None
    if n:used.add(n[0])
    out['posts'].append(dict(slug=p['slug'],title=p['title'],date=p['date'],cats=[c for c in p['cats'] if not c.isdigit()],img=n[0] if n else '',iw=n[1] if n else 0,ih=n[2] if n else 0,html=fix(p['html'],p['slug'])))
norm=lambda t:re.sub(r'[^a-z0-9]','',html.unescape(re.sub('<[^>]+>','',t)).lower())
have=[norm(' '.join(o['ps']))[:80] for o in stories['t']]+[norm(' '.join(o['ps']))[:80] for o in stories['v']]
dup=0
for t in sc['tes']:
    k=norm(t['html'])
    if any(k[:60] in h or h[:60] in k for h in have if h):dup+=1;continue
    out['tes'].append(dict(who=t['who'],html=fix(t['html'],'t:'+t['who'])))
for k,v in PAGES.items():
    out['pages'][v]=dict(src=k,title=pg[k]['title'],html=fix(pg[k]['html'],k))
json.dump(out,open(R+'/source/data/news.json','w',encoding='utf8'),ensure_ascii=False)
os.makedirs(R+'/site/assets/news',exist_ok=True)
for n in used:shutil.copy(D+'/nwebp/'+n+'.webp',R+'/site/assets/news/')
open(D+'/yts.txt','w').write('\n'.join(sorted(yts)))
print('posts',len(out['posts']),'new testimonials',len(out['tes']),'dups',dup,'imgs',len(used),'yts',len(yts))
for w,s in prices:print('PRICE?',w,'|',s)
