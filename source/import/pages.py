import sys,re,json,glob,os,html
sys.path.insert(0,os.path.dirname(__file__))
import importlib.util
spec=importlib.util.spec_from_file_location('sc',os.path.join(os.path.dirname(__file__),'scrape_lib.py'));sc=importlib.util.module_from_spec(spec);spec.loader.exec_module(sc)
D=sys.argv[1];out={}
for f in sorted(glob.glob(D+'/p/*.html')):
    s=open(f,encoding='utf8',errors='replace').read();slug=os.path.basename(f)[:-5]
    i=s.find('id="content"');j=s.find('<!-- #content -->',i)
    if i<0:continue
    p=sc.S();p.feed(s[s.find('>',i)+1:j]);h=sc.clean(''.join(p.o))
    out[slug]=dict(title=sc.meta(s,'og:title').replace(' - Permanent Makeup Training Academy',''),html=h,yts=p.yts,imgs=p.imgs,words=len(re.sub(r'<[^>]+>|\{\{[^}]*\}\}',' ',h).split()))
json.dump(out,open(D+'/pages.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
for k,v in out.items():print(f"{k:55} {v['words']:6} imgs {len(v['imgs']):3} yt {len(v['yts'])}  {v['title'][:50]}")
