import json,re,html,glob
N=lambda s:re.sub(r'\W+','',re.sub(r'in\*\*@\*+co\.uk','info@permanentmakeuptraining.co.uk',s)).lower()
A=''.join(N(html.unescape(re.sub(r'<[^>]+>','',open(f).read()))) for f in glob.glob('../site/*.html'))
R=json.load(open('data/content.json'))
for p in R:
    miss=[(i,t,x[:75].replace('\n',' ')) for i,(t,x) in enumerate(R[p]) if t not in('IMG','VID','IFRAME','TIME') and 'share' not in t and N(x) not in A]
    print('==',p,len(miss),'of',len(R[p]))
    for m in miss: print('  ',*m)
