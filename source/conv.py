import os,json
from PIL import Image,ImageOps
from concurrent.futures import ProcessPoolExecutor as P
os.makedirs('../site/assets/img',exist_ok=True)
def c(n):
    try:
        im=ImageOps.exif_transpose(Image.open('raw/'+n)); im=im.convert('RGBA' if im.mode in('RGBA','P','LA') else 'RGB')
        if n.endswith('home-page-banner'):
            w,h=im.size; k=im.crop((0,0,int(w*.415),h)); k.save(f'../site/assets/img/{n}.webp',quality=86); return n,k.size,(w,h)
        o=im.size; im.thumbnail((1200,1200)); im.save(f'../site/assets/img/{n}.webp',quality=82,method=4); return n,im.size,o
    except Exception as e: return n,None,str(e)
if __name__=='__main__':
    with P() as p: r=list(p.map(c,sorted(os.listdir('raw'))))
    json.dump({f'assets/img/{n}.webp':s for n,s,_ in r if s},open('data/dim.json','w'))
    print([x for x in r if not x[1]]); print([x for x in r if 'banner' in x[0]])
