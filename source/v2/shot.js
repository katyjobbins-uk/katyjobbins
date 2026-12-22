// node shot.js width out.png page [scrollY|full]
const pp=require('/home/user/site/t/node_modules/puppeteer-core');(async()=>{const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const jobs=process.argv.slice(2).map(a=>a.split(','));
for(const [w,h,page,y,out] of jobs){const p=await b.newPage();await p.bringToFront();await p.setViewport({width:+w,height:+h});await p.setRequestInterception(true);p.on('request',r=>/^(file|data)/.test(r.url())?r.continue():r.abort());await p.goto('file:///home/user/site/v2/out/'+page+'.html');
if(y==='full'){await p.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');for(let k=0;k<document.body.scrollHeight;k+=800){scrollTo(0,k);await new Promise(r=>setTimeout(r,30))}scrollTo(0,0)})}else await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),+y);
await new Promise(r=>setTimeout(r,1700));await p.screenshot({path:out,fullPage:y==='full',type:'jpeg',quality:88});await p.close()}await b.close()})()
