# Pulls every student and client story, word for word, from the text of the live sites.
import json,re,html,os,sys
os.chdir('/home/user/site')
src=open('build.py').read().split('\ndef quotes(ns)')[0]
sys.argv=['x'];ns={};exec(src,ns)
R=ns['R'];nodes=ns['nodes'];vid=ns['vid'];img=ns['img']
print(list(R))
V={};T={}
tagof=lambda k:'salon' if 'salon' in k else 'mums' if 'mum' in k else 'career' if 'career' in k or 'never' in k else 'retrained' if ('train' in k and ('re' in k or 'else' in k)) else ''
for k in R:
    if k in('are-we-a-good-fit',): continue
    t='clients' if k in('kj-paramedical-tattooing','kj-portfolio','kj-client-treatments-2') else tagof(k)
    c=[0,0]
    for n in nodes(k):
        if n['k']=='vid':
            vid(n);
            if not n['v']: continue
            c[0]+=1;key=n['v'];o=V.setdefault(key,dict(v=n['v'],who=n['who'],h=n['h'],ps=[n['lead']]+n['ps'],tags=[]))
            if t and t not in o['tags']:o['tags'].append(t)
        elif n['k']=='testi' and n['ps']:
            c[1]+=1;key=re.sub(r'\W','',n['ps'][0])[:40];im=re.search(r'img/([^"]+)',img(n['im']))[1] if n['im'] else ''
            o=T.setdefault(key,dict(who=n['who'],ps=n['ps'],im=im,tags=[]))
            if t and t not in o['tags']:o['tags'].append(t)
    print(k,t,c)
json.dump(dict(v=list(V.values()),t=list(T.values())),open('v2/stories.json','w'),ensure_ascii=False,indent=1)
print(len(V),len(T))
for o in V.values():print(o['v'],o['tags'],o['who'],'|',o['h'][:50])
for o in T.values():print(o['tags'],o['who'][:60],'|',o['ps'][0][:40],o['im'][:40])
