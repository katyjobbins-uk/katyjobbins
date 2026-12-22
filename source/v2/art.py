import json,math
F=json.load(open('/home/user/site/v2/faces.json'))
# lips redrawn cleanly over the traced position: centre x,y, width, height, rotation
L={'f1':(511,606,104,66,-42),'f2':(545,608,92,62,-68),'f3':(517,588,106,62,-36),'s1':(278,968,104,64,4),'s2':(308,728,112,78,0),'s3':(309,831,96,62,-8)}
def lips(n):
    x,y,w,h,r=L[n]
    up='M-50 2C-38 -8 -26 -26 -14 -27C-7 -27 -4 -21 0 -20C4 -21 7 -27 14 -27C26 -26 38 -8 50 2C32 -1 14 -3 0 0C-14 -3 -32 -1 -50 2Z'
    lo='M-47 6C-30 5 -12 3 0 6C12 3 30 5 47 6C36 24 18 34 0 34C-18 34 -36 24 -47 6Z'
    return f'<g class="lip" transform="translate({x} {y}) rotate({r}) scale({w/100:.2f} {h/62:.2f})"><path d="{up}{lo}"/></g>'
def svg(n,cls='',box=None,label=''):
    f=F[n];vb=box or f'0 0 {f["w"]} {f["h"]}'
    a=f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="face {cls}" viewBox="{vb}" preserveAspectRatio="xMidYMid slice" {a}><path class="ink" fill-rule="evenodd" d="{f["ink"]}"/>{lips(n)}</svg>'
if __name__=='__main__':
    h='<style>body{margin:0;background:#FEE4DB;display:flex;flex-wrap:wrap;gap:10px}.ink{fill:#162453}.lip{fill:#E3A0A7}.d{background:#162453}.d .ink{fill:#EEFCF9}svg{background:#CBE1DC}</style>'
    for i,n in enumerate(F):h+=f'<div style="height:{620 if n[0]=="f" else 940}px;display:flex" class="{"d" if i%2 else ""}">'+svg(n).replace('<svg','<svg style="height:100%;background:none"')+'</div>'
    open('/tmp/faces.html','w').write(h)
