(()=>{
const nav=document.getElementById('navigation'),menu=document.querySelector('.menu-toggle');
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
function closeMenu(){menu.setAttribute('aria-expanded','false');nav.classList.remove('open')}
function reveal(target){
 // Native mobile reading never forces a jump after an inline selection.
 if(matchMedia('(max-width:760px)').matches||!target||target.hidden)return;
 const room=target.closest('.spatial-room');if(!room)return;
 const top=target.getBoundingClientRect().top-room.getBoundingClientRect().top+room.scrollTop-108;
 room.scrollTo({top:Math.max(0,top),behavior:reduced.matches?'auto':'smooth'});
}
document.addEventListener('click',e=>{
 if(nav.classList.contains('open')&&!e.target.closest('header'))closeMenu();
 if(e.target.closest('[data-service]'))requestAnimationFrame(()=>reveal(document.querySelector('[data-service].service-active')));
 if(e.target.closest('.kinetic-words [data-phase]'))requestAnimationFrame(()=>reveal(document.querySelector('.agent-theatre')));
});
document.addEventListener('keydown',e=>{
 if(e.key!=='Tab'||!nav.classList.contains('open'))return;
 const items=[menu,...nav.querySelectorAll('a')],first=items[0],last=items[items.length-1];
 if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
 else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
});
matchMedia('(min-width:761px)').addEventListener('change',e=>{if(e.matches)closeMenu()});
})();
