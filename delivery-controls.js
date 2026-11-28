(()=>{
const buttons=[...document.querySelectorAll('[data-delivery]')];
if(!buttons.length)return;
const stages=[
 ['Specify the outcome','Agree requirements, architecture and acceptance criteria, then break the work into small, testable tasks. Sign-off: the client approves the scope.'],
 ['Build with AI agents','Engineers and AI coding agents implement the agreed tasks in a secured repository with limited permissions. Every change is traceable.'],
 ['Engineering oversight','Engineers review architecture, security and code quality, supported by automated security and licence checks. Sign-off: no merge without engineer approval.'],
 ['Test against requirements','Automated and human testing confirm behaviour, integrations and security against the acceptance criteria. Sign-off: quality thresholds are met.'],
 ['Release with control','Reviewed changes go live through an agreed release process, with monitoring and a tested rollback plan. Sign-off: a named person approves each production release.'],
 ['Improve with evidence','Lead time, defect rates and release reliability are reported against the agreed baseline, and feedback sets the next priorities.']
];
function select(index,focus=false){const item=stages[index];buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));document.getElementById('delivery-title').textContent=item[0];document.getElementById('delivery-copy').textContent=item[1];if(focus)buttons[index].focus({preventScroll:true})}
buttons.forEach((b,i)=>{
 b.addEventListener('click',()=>select(i));
 b.addEventListener('keydown',e=>{let next;const count=buttons.length;if(e.key==='ArrowRight')next=(i+1)%count;if(e.key==='ArrowLeft')next=(i+count-1)%count;if(e.key==='ArrowDown')next=(i+3)%count;if(e.key==='ArrowUp')next=(i+count-3)%count;if(e.key==='Home')next=0;if(e.key==='End')next=count-1;if(next!==undefined){e.preventDefault();select(next,true)}});
});
})();
