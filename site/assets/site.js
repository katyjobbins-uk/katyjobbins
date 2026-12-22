(function(){
  var nav=document.querySelector('.nav'),b=document.querySelector('.burger');
  b.addEventListener('click',function(){var o=nav.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  var menus=[].slice.call(nav.querySelectorAll('details'));
  menus.forEach(function(d){d.addEventListener('toggle',function(){if(d.open)menus.forEach(function(x){if(x!==d)x.open=false})})});
  document.addEventListener('click',function(e){if(!nav.contains(e.target))menus.forEach(function(d){d.open=false})});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')menus.forEach(function(d){if(d.open){d.open=false;d.querySelector('summary').focus()}})});
  // Videos play in the page on a live site; opened as a local file they go to YouTube.
  document.querySelectorAll('.play').forEach(function(a){a.addEventListener('click',function(e){
    if(!/^http/.test(location.protocol))return;
    e.preventDefault();var f=document.createElement('iframe');
    f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.v+'?autoplay=1&rel=0';
    f.title=a.getAttribute('aria-label');f.allow='autoplay; encrypted-media; fullscreen';f.allowFullscreen=true;a.appendChild(f)})});
  // Lip tint picker on the home page.
  document.querySelectorAll('.tints input').forEach(function(r){r.addEventListener('change',function(){document.querySelector('.hero').style.setProperty('--lip',r.value)})});
  // Story filters.
  var wall=document.getElementById('wall');
  if(wall){
    var all=[].slice.call(wall.children),fb=[].slice.call(document.querySelectorAll('[data-f]')),more=document.getElementById('more'),cur='all',lim=18;
    var show=function(){var m=all.filter(function(x){return cur==='all'||x.dataset.t.split(' ').indexOf(cur)>-1});
      all.forEach(function(x){x.hidden=true});m.slice(0,lim).forEach(function(x){x.hidden=false});more.hidden=m.length<=lim;
      var u=wall.dataset.unit||'story';document.querySelector('.count').textContent=m.length+' '+(m.length===1?u:(u==='story'?'stories':u+'s'))};
    var pick=function(f){cur=f;lim=18;fb.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f)});show()};
    fb.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.f)})});more.addEventListener('click',function(){lim+=18;show()});
    var h=(window.__h||location.hash.slice(1));if(fb.some(function(b){return b.dataset.f===h})){pick(h);wall.parentNode.scrollIntoView()}else pick('all');
  }
  // Enquiry forms go to Netlify Forms; the visitor stays on the page and sees the result.
  document.querySelectorAll('form[data-netlify]').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();var btn=f.querySelector('button'),msg=f.querySelector('.formmsg'),label=btn.textContent;
    btn.disabled=true;btn.textContent='Sending…';msg.className='formmsg';msg.textContent='';
    fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()})
    .then(function(r){if(!r.ok)throw r;f.reset();msg.className='formmsg ok';msg.textContent=f.dataset.done;btn.textContent='Sent'})
    .catch(function(){btn.disabled=false;btn.textContent=label;msg.className='formmsg err';
      msg.innerHTML='Sorry, that didn’t send. Please try again, or email <a href="mailto:info@permanentmakeuptraining.co.uk">info@permanentmakeuptraining.co.uk</a> or call <a href="tel:+441444300157">01444 300157</a>.'})})});
})();
document.querySelectorAll('.mq-pause').forEach(b=>b.addEventListener('click',()=>{const m=b.closest('.marquee'),p=m.classList.toggle('paused');b.setAttribute('aria-pressed',p);b.textContent=p?'Play':'Pause'}));
document.querySelectorAll('.carousel').forEach(c=>{const t=c.querySelector('.car-track'),s=[...t.children],n=c.querySelector('.car-count'),b=c.querySelectorAll('.car-btn');
const at=()=>Math.round(t.scrollLeft/(s[0].offsetWidth+parseFloat(getComputedStyle(t).columnGap||24)));
const upd=()=>{const i=Math.min(s.length-1,at());n.textContent=(i+1)+' / '+s.length;b[0].disabled=i<=0;b[1].disabled=t.scrollLeft+t.clientWidth>=t.scrollWidth-4};
const go=d=>{const i=Math.max(0,Math.min(s.length-1,at()+d));t.scrollTo({left:s[i].offsetLeft-s[0].offsetLeft,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};
b.forEach(x=>x.addEventListener('click',()=>go(+x.dataset.dir)));
t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();go(1)}if(e.key==='ArrowLeft'){e.preventDefault();go(-1)}});
let r;t.addEventListener('scroll',()=>{cancelAnimationFrame(r);r=requestAnimationFrame(upd)},{passive:true});upd()});
(()=>{const z=[...document.querySelectorAll('.carousel a.zoom')];if(!z.length)return;
const d=document.createElement('dialog');d.className='lightbox';d.setAttribute('aria-label','Thank you card');
d.innerHTML='<button class="lb-btn lb-prev" type="button" aria-label="Previous card">&#8592;</button><img alt=""><button class="lb-btn lb-next" type="button" aria-label="Next card">&#8594;</button><button class="lb-btn lb-close" type="button" aria-label="Close">&#10005;</button><p class="lb-count" aria-live="polite"></p>';
document.body.append(d);const im=d.querySelector('img'),ct=d.querySelector('.lb-count');let i=0,from;
const show=k=>{i=(k+z.length)%z.length;im.src=z[i].href;im.alt=z[i].querySelector('img').alt;ct.textContent=(i+1)+' / '+z.length};
z.forEach((a,k)=>a.addEventListener('click',e=>{e.preventDefault();from=a;show(k);d.showModal();d.querySelector('.lb-close').focus()}));
d.querySelector('.lb-prev').onclick=()=>show(i-1);d.querySelector('.lb-next').onclick=()=>show(i+1);d.querySelector('.lb-close').onclick=()=>d.close();
d.addEventListener('click',e=>{if(e.target===d)d.close()});
d.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1)});
d.addEventListener('close',()=>{const s=z[i].closest('.car-slide'),t=s&&s.parentElement;if(t)t.scrollTo({left:s.offsetLeft-t.firstElementChild.offsetLeft});(z[i]||from).focus({preventScroll:true})});
let x0;d.addEventListener('touchstart',e=>{x0=e.touches[0].clientX},{passive:true});d.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)show(i+(dx<0?1:-1))});})();
