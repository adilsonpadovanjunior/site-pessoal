const search=document.querySelector('#search');if(search){search.addEventListener('input',()=>{const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();let n=0;document.querySelectorAll('[data-search]').forEach(c=>{c.hidden=!norm(c.dataset.search).includes(norm(search.value));if(!c.hidden)n++});document.querySelector('#empty').hidden=n>0})}
const carousel=document.querySelector('.carousel');
if(carousel){
 const slides=[...carousel.querySelectorAll('.hero')],dots=[...carousel.querySelectorAll('.dots button')];
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
 let current=0,timer=null;
 function show(i){current=i;slides.forEach((s,j)=>s.hidden=i!==j);dots.forEach((d,j)=>d.setAttribute('aria-pressed',String(i===j)));}
 function stop(){clearInterval(timer);timer=null;}
 function start(){stop();if(slides.length>1&&!reduced.matches&&!document.hidden&&!carousel.matches(':hover')&&!carousel.contains(document.activeElement))timer=setInterval(()=>show((current+1)%slides.length),7000);}
 dots.forEach((b,i)=>b.addEventListener('click',()=>{show(i);start();}));
 carousel.addEventListener('mouseenter',stop);carousel.addEventListener('mouseleave',start);
 carousel.addEventListener('focusin',stop);carousel.addEventListener('focusout',()=>setTimeout(start,0));
 document.addEventListener('visibilitychange',start);reduced.addEventListener('change',start);start();
}
document.querySelectorAll('.nav a').forEach(a=>{if(new URL(a.href).pathname===location.pathname&&!a.hash){a.classList.add('active');a.setAttribute('aria-current','page')}});
