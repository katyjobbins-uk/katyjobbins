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
      document.querySelector('.count').textContent=m.length+(m.length===1?' story':' stories')};
    var pick=function(f){cur=f;lim=18;fb.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f)});show()};
    fb.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.f)})});more.addEventListener('click',function(){lim+=18;show()});
    var h=(window.__h||location.hash.slice(1));if(fb.some(function(b){return b.dataset.f===h})){pick(h);wall.parentNode.scrollIntoView()}else pick('all');
  }
  // Until a form service is connected, enquiries open as an email to the academy.
  document.querySelectorAll('form').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();var t=[];new FormData(f).forEach(function(v,k){if(v!=='on')t.push(k+': '+v)});
    location.href='mailto:info@permanentmakeuptraining.co.uk?subject='+encodeURIComponent(f.dataset.subject)+'&body='+encodeURIComponent(t.join('\n'))})});
})();
