// MEAIS site script (Nov 2026 update): menu, year, and hiding unfinished placeholder content.
(()=>{
 // Blocks marked data-todo hold placeholder text. They stay hidden on the live site
 // and are shown (highlighted) only when the URL has ?preview, so nothing unfinished is published.
 const preview=new URLSearchParams(location.search).has('preview');
 document.documentElement.classList.toggle('show-todo',preview);
 if(!preview)document.querySelectorAll('[data-todo]').forEach(el=>el.hidden=true);

 const menu=document.querySelector('.menu-toggle'),nav=document.getElementById('navigation');
 if(menu&&nav){
  const closeMenu=()=>{menu.setAttribute('aria-expanded','false');nav.classList.remove('open')};
  menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open)});
  nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',closeMenu));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){closeMenu();menu.focus()}});
 }
 const year=document.getElementById('year');if(year)year.textContent=new Date().getFullYear();
})();
