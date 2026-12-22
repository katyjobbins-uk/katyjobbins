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
  document.querySelectorAll('[data-more]').forEach(function(btn){
    var g=document.getElementById(btn.dataset.more),n=+btn.dataset.n,k=[].slice.call(g.children).slice(n);
    if(!k.length){btn.remove();return}
    k.forEach(function(x){x.classList.add('is-hid')});btn.hidden=false;
    btn.addEventListener('click',function(){k.forEach(function(x){x.classList.remove('is-hid')});btn.parentNode.remove();var l=k[0].querySelector('a');if(l)l.focus()})});
  // Until a form service is connected, enquiries open as an email to the academy.
  document.querySelectorAll('form').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();var t=[];new FormData(f).forEach(function(v,k){if(v!=='on')t.push(k+': '+v)});
    location.href='mailto:info@permanentmakeuptraining.co.uk?subject='+encodeURIComponent(f.dataset.subject)+'&body='+encodeURIComponent(t.join('\n'))})});
  var br=document.querySelector('.brow');
  if(br&&'IntersectionObserver'in window)new IntersectionObserver(function(en,o){if(en[0].isIntersecting){br.classList.add('go');o.disconnect()}},{threshold:.4}).observe(br);
})();
