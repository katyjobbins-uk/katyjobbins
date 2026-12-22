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
