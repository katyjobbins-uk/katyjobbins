import json,subprocess,urllib.parse,os,concurrent.futures as cf
IM=json.load(open('data/images.json'))
os.makedirs('raw',exist_ok=True)
def g(kv):
    u,n=kv; f='raw/'+n
    if os.path.exists(f) and os.path.getsize(f)>500: return
    u=u.split('#')[0]; u=urllib.parse.quote(u,safe=':/%')
    r=subprocess.run(['curl','-sSfL','-m','60','--retry','2','-o',f,u],capture_output=True,text=True)
    if r.returncode: return n,u,r.stderr.strip()[-90:]
with cf.ThreadPoolExecutor(4) as ex: bad=[x for x in ex.map(g,IM.items()) if x]
print(len(bad),'failed');[print(b) for b in bad]
