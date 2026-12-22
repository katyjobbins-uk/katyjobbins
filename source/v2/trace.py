# Traces Katy Jobbins's own brush-line paintings into scalable drawings.
import cv2,numpy as np,potrace,json,sys
F='../out/assets/img/a-2014-11-katy-jobbins-artwork-faces.webp';S='../out/assets/img/a-2014-12-simple-beauty-artwork-by-katy-jobbins.webp'
f=cv2.imread(F);s=cv2.imread(S)
# panels: faces are 766x250, shown above at 2x; simple beauty is 679x667, shown at 1.5x
P={'f1':(f,2,2,244,247),'f2':(f,259,2,507,247),'f3':(f,522,2,764,247),
   's1':(s,81,41,239,533),'s2':(s,263,41,421,533),'s3':(s,445,41,603,533)}
def trace(m,turd):
    pl=potrace.Bitmap(~(m.astype(bool))).trace(turdsize=turd,alphamax=1.15,opttolerance=.6)
    d=''
    for c in pl:
        a=c.start_point;d+=f'M{a.x/K:.1f} {a.y/K:.1f}'
        for g in c.segments:
            if g.is_corner:d+=f'L{g.c.x/K:.1f} {g.c.y/K:.1f}L{g.end_point.x/K:.1f} {g.end_point.y/K:.1f}'
            else:d+=f'C{g.c1.x/K:.1f} {g.c1.y/K:.1f} {g.c2.x/K:.1f} {g.c2.y/K:.1f} {g.end_point.x/K:.1f} {g.end_point.y/K:.1f}'
        d+='Z'
    return d
K=1.5  # traced at 6x, stored at 4x
out={}
for n,(im,x0,y0,x1,y1) in P.items():
    c=im[y0:y1,x0:x1];c=cv2.resize(c,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC);c=cv2.GaussianBlur(c,(0,0),3)
    b,g,r=[c[...,i].astype(float) for i in range(3)]
    red=(r-np.maximum(g,b))
    lip=(red>(45 if n!='s3' and n!='s1' else 26))&(r>60)
    if n=='s3': lip[:int(c.shape[0]*.3)]=False
    lum=.3*r+.59*g+.11*b
    bg=cv2.GaussianBlur(cv2.morphologyEx(cv2.resize(lum.astype(np.uint8),None,fx=.2,fy=.2),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),(0,0),12)
    bg=cv2.resize(bg,(lum.shape[1],lum.shape[0])).astype(float)
    ink=(lum<bg*(.60 if n[0]=='f' else .56))
    # lips: biggest red blob only
    cnt,lab,st,_=cv2.connectedComponentsWithStats(lip.astype(np.uint8))
    i=1+np.argmax(st[1:,4]);x,y,w,h,_=st[i];L=lab==i
    L=cv2.morphologyEx(L.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0
    near=np.zeros_like(L);near[max(0,y-8):y+h+8,max(0,x-8):x+w+8]=1
    ink=ink&~(cv2.dilate(L.astype(np.uint8),np.ones((13,13) if n[0]=="f" else (47,47)))>0)
    ink=cv2.morphologyEx(ink.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15) if n[0]=='s' else (5,5)))>0
    if n=='s3': ink[:210]=False
    if n[0]=='s': ink[2780:]=False
    e=7;ink[:e]=ink[-e:]=0;ink[:,:e]=ink[:,-e:]=0
    out[n]=dict(w=round(c.shape[1]/K),h=round(c.shape[0]/K),ink=trace(ink,220 if n[0]=='f' else 120),lip=trace(L,60),lipbox=[int(v/K) for v in (x,y,w,h)])
    print(n,out[n]['w'],out[n]['h'],len(out[n]['ink']),len(out[n]['lip']),out[n]['lipbox'])
json.dump(out,open('faces.json','w'))
h='<body style="margin:0;background:#FEE4DB;display:flex;flex-wrap:wrap;gap:10px">'
for i,(n,o) in enumerate(out.items()):
    dark=i%2; h+=f'<svg style="height:{640 if n[0]=="f" else 1250}px;background:{"#162453" if dark else "#CBE1DC"}" viewBox="0 0 {o["w"]} {o["h"]}"><path fill="{"#EEFCF9" if dark else "#162453"}" fill-rule="evenodd" d="{o["ink"]}"/><path fill="#E3A0A7" fill-rule="evenodd" d="{o["lip"]}"/></svg>'
open('/tmp/faces.html','w').write(h)
