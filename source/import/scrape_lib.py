import sys,re,json,glob,os,html
from html.parser import HTMLParser
OK={'h2','h3','h4','p','blockquote','ul','ol','li','strong','b','em','i','br','a','img'}
VOID={'br','img'}
class S(HTMLParser):
    def __init__(s):super().__init__(convert_charrefs=True);s.o=[];s.stack=[];s.yts=[];s.imgs=[];s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if s.skip: 
            if t not in VOID:s.skip+=1
            return
        if t in('script','style','svg','iframe','noscript','form','button') and not (t=='button' and a.get('data-yt')):
            m=re.search(r'youtube(?:-nocookie)?\.com/embed/([\w-]{11})',a.get('src','') or a.get('data-src',''))
            if m:s.o.append(f'{{{{yt:{m.group(1)}}}}}');s.yts.append(m.group(1))
            if t not in VOID:s.skip=1
            return
        if t=='button' and a.get('data-yt'):
            v=a['data-yt'];s.o.append(f'{{{{yt:{v}}}}}');s.yts.append(v);s.skip=1;return
        if t not in OK:s.stack.append(None);return
        if t=='img':
            src=a.get('data-src') or a.get('src','')
            if src.startswith('data:'):src=a.get('data-lazy-src','')
            if 'Quote-Mark' in src or not src:return
            s.imgs.append(src);s.o.append(f'{{{{img:{src}|{html.escape(a.get("alt",""),True)}}}}}');return
        if t=='br':s.o.append('<br>');return
        if t=='a':
            h=a.get('href','')
            m=re.search(r'youtu(?:\.be/|be\.com/watch\?v=)([\w-]{11})',h)
            s.o.append(f'<a href="{html.escape(h,True)}">');s.stack.append('a');return
        t={'b':'strong','i':'em','h4':'h3'}.get(t,t)
        s.o.append(f'<{t}>');s.stack.append(t)
    def handle_endtag(s,t):
        if s.skip:
            s.skip-=1;return
        if t in VOID:return
        if s.stack:
            x=s.stack.pop()
            if x:s.o.append(f'</{x}>')
    def handle_data(s,d):
        if not s.skip:s.o.append(html.escape(d,False))
def clean(h):
    h=re.sub(r'\s+',' ',h)
    for _ in range(3):
        h=re.sub(r'<(strong|em|p|h2|h3|li|blockquote|a[^>]*)>\s*</\w+>','',h)
    h=re.sub(r'(<br>\s*)+</','</',h);h=re.sub(r'<p>\s*(<br>\s*)+','<p>',h)
    h=h.replace('<p> ','<p>').replace(' </p>','</p>')
    return h.strip()
def meta(s,p):
    m=re.search(r'<meta[^>]+property="'+p+r'"[^>]+content="([^"]*)"',s);return html.unescape(m.group(1)) if m else ''
def body(s,start,end_pats):
    i=s.find(start)
    if i<0:return ''
    i=s.find('>',i)+1;j=len(s)
    for e in end_pats:
        k=s.find(e,i)
        if 0<k<j:j=k
    return s[i:j]
