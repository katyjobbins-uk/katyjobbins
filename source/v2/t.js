const pp=require('/home/user/site/t/node_modules/puppeteer-core'),fs=require('fs');(async()=>{
const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const fl=fs.readdirSync('/home/user/site/v2/out').filter(f=>f.endsWith('.html'));
const ids={};for(const f of fl)ids[f]=new Set([...fs.readFileSync('/home/user/site/v2/out/'+f,'utf8').matchAll(/ id="?([\w-]+)/g)].map(m=>m[1]));
await Promise.all(fl.map(async f=>{
 const p=await b.newPage();await p.setRequestInterception(true);p.on('request',r=>/^(file|data|blob)/.test(r.url())?r.continue():r.abort());
 p.on('pageerror',e=>console.log(f,'ERR',e.message));
 const ov=await p.evaluate(()=>0);for(const w of [360,768,1024,1280,1345,1440]){await p.setViewport({width:w,height:800});await p.goto('file:///home/user/site/v2/out/'+f);
  const r=await p.evaluate(()=>({o:document.documentElement.scrollWidth-innerWidth,bad:[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth+2&&!e.closest('.clips,.shelf,.nav,.hero,.foot,svg,.canvas,.choose')).slice(0,3).map(e=>e.tagName+'.'+e.className+e.textContent.slice(0,40)),br:(()=>{const n=document.querySelector('.nav').getBoundingClientRect(),c=document.querySelector('.brand').getBoundingClientRect(),t=document.querySelector('.top .btn').getBoundingClientRect();return n.width&&t.width&&(n.left<c.right||n.right>t.left)})()}));
  if(r.o>0||r.bad.length||r.br)console.log(f,w,JSON.stringify(r))}
 const l=await p.$$eval('a[href]',a=>a.map(x=>x.getAttribute('href')));
 for(const h of new Set(l)){const m=h.match(/^([\w-]+\.html)?(?:#([\w-]+))?$/);if(m){const t=m[1]||f;if(!ids[t]||(m[2]&&!ids[t].has(m[2])))console.log(f,'broken',h)}}
 }));
const p=await b.newPage();await p.bringToFront();await p.setViewport({width:1440,height:900});await p.goto('file:///tmp/preview.html');p.on('pageerror',e=>console.log('PREV',e.message));
await p.click('.nav summary');await new Promise(r=>setTimeout(r,300));await p.screenshot({path:'/tmp/menu.png'});
await p.click('.nav .menu a');await new Promise(r=>setTimeout(r,500));console.log(await p.title(),await p.evaluate(()=>[...document.images].filter(i=>i.dataset.s&&i.complete&&!i.naturalWidth).length));
await p.setViewport({width:390,height:844});await p.click('.burger');await p.click('.nav details:nth-of-type(2) summary');await new Promise(r=>setTimeout(r,300));await p.screenshot({path:'/tmp/mmenu.png'});
await b.close()})()
