(()=>{
const video=document.querySelector('.hero-workspace'),hero=document.querySelector('.hero');
if(!video)return;
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
video.muted=true;
function sync(){
 const active=hero.classList.contains('room-current');
 const stopped=document.hidden||reduced.matches||document.body.classList.contains('paused-motion')||!active;
 if(stopped){video.pause();return;}
 if(!video.getAttribute('src')){video.src=video.dataset.src;video.load();}
 video.play().catch(()=>{});
}
new MutationObserver(sync).observe(document.body,{attributes:true,attributeFilter:['class']});
new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});
document.addEventListener('visibilitychange',sync);reduced.addEventListener('change',sync);
sync();
})();
