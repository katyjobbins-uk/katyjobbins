import re,base64,glob,json,os
css=open('out/assets/site.css').read()
css=re.sub(r'url\((fonts/[\w.-]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open('out/assets/'+m[1],'rb').read()).decode()+')',css)
js=open('out/assets/site.js').read()
P={};use=set()
for f in sorted(glob.glob('out/*.html')):
    s=open(f).read();t=re.search('<title>(.*?)</title>',s)[1];bd=re.search(r'<body>(.*)<script src',s,re.S)[1]
    use|=set(re.findall(r'src="(assets/img/[^"]+)"',bd)); P[os.path.basename(f)]=[t,bd.replace(' src="assets/',' data-s="assets/').replace('<a href="assets/img/','<a href="#" data-i="assets/img/')]
A={u:base64.b64encode(open('out/'+u,'rb').read()).decode() for u in use}
J=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
open('/tmp/preview.html','w').write(f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Katy Jobbins website preview</title><style>{css}</style></head><body><script>
var P={J(P)};
var A={J(A)};
var U={{}};
function url(k){{if(!U[k]){{var b=atob(A[k]),n=b.length,a=new Uint8Array(n);while(n--)a[n]=b.charCodeAt(n);U[k]=URL.createObjectURL(new Blob([a],{{type:'image/webp'}}))}}return U[k]}}
function boot(){{{js}}}
function go(p,h){{var g=P[p];document.title=g[0];document.body.innerHTML=g[1];document.querySelectorAll('[data-s]').forEach(function(i){{i.src=url(i.dataset.s)}});window.__h=h||'';boot();document.querySelectorAll('[data-i]').forEach(function(a){{a.href=url(a.dataset.i)}});jump(h)}}
function jump(h){{var e=h&&document.getElementById(h);if(e)e.scrollIntoView();else window.scrollTo(0,0)}}
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var m=a.getAttribute('href').match(/^([\\w-]+\\.html)?(?:#([\\w-]+))?$/);if(!m)return;e.preventDefault();if(m[1]){{cur=m[1];go(m[1],m[2]);try{{history.pushState([m[1],m[2]],'')}}catch(x){{}}}}else jump(m[2])}});
window.addEventListener('popstate',function(e){{var s=e.state||['index.html'];go(s[0],s[1])}});
var cur='index.html';go(cur);
</script></body></html>''')
print(os.path.getsize('/tmp/preview.html')/1e6)
