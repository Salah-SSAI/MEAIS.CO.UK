(()=>{
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const panel=document.getElementById('service-panel'),section=document.getElementById('expertise');
const lenses={
 agents:['A goal + your systems','Work within permissions','#b53a2b'],
 knowledge:['Approved knowledge','Grounded answers','#8d6416'],
 software:['A clear specification','Reviewed software','#397ba8'],
 trust:['Models + actions','Governed operations','#3f7e72'],
 strategy:['Business ambition','A focused roadmap','#397ba8']
};
function decorate(){if(panel.querySelector('.lens-route'))return;const selected=document.querySelector('[data-service].service-active');if(!selected)return;const key=selected.dataset.service,d=lenses[key];section.style.setProperty('--lens-accent',d[2]);const route=document.createElement('div');route.className='lens-route';route.setAttribute('aria-hidden','true');route.innerHTML=`<span class="lens-node">${d[0]}</span><span class="lens-brand"><img src="assets/meais-logo.svg" alt=""></span><span class="lens-node">${d[1]}</span>`;panel.prepend(route);if(!reduced.matches)route.animate([{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'translateY(0)'}],{duration:450,easing:'ease-out'})}
if(panel){decorate();new MutationObserver(decorate).observe(panel,{childList:true})}
const examples=[
 ['CUSTOMER + SERVICE','Give your service team the full picture.','Bring together the history of a customer case.','Retrieve approved records and knowledge, then draft a case summary with source references.','The service team reviews the summary and approves any case update.','SPEED + CONSISTENCY','Customer service AI workflow','#b53a2b'],
 ['SALES + REVENUE','Make account preparation more useful.','Prepare for a customer conversation.','Bring together permitted CRM context, research and proposal material into an account brief.','The account owner checks the facts, adjusts the proposal and decides what to send.','CAPACITY + PREPARATION','Sales and revenue AI workflow','#397ba8'],
 ['FINANCE + PROCUREMENT','Bring context to the exceptions.','Review an invoice against its supporting documents.','Compare available invoice, purchase order and policy information, and flag exceptions for review.','The finance team resolves discrepancies and retains approval of payment decisions.','CONTROL + CYCLE TIME','Finance and procurement AI workflow','#9d7018'],
 ['OPERATIONS','Keep document work moving.','Coordinate a document-heavy operational process.','Extract relevant information, route work and surface exceptions using permitted systems.','Process owners review exceptions and approve actions that need human judgement.','THROUGHPUT + VISIBILITY','Operations AI workflow','#397ba8'],
 ['PEOPLE + KNOWLEDGE','Put approved knowledge within reach.','Find an answer in company policies or guidance.','Retrieve relevant approved documents and prepare an answer with references, respecting access rights.','Employees can check the source; HR and policy owners resolve sensitive or ambiguous questions.','ACCESS + PRODUCTIVITY','Enterprise knowledge AI workflow','#9d7018'],
 ['IT + SECURITY','Help teams investigate with context.','Prepare the first view of a service incident.','Gather permitted incident context, relevant knowledge and runbook guidance for the support team.','IT and security staff validate the evidence and approve remediation steps.','RESOLUTION + COVERAGE','IT and security AI workflow','#b53a2b']
];
const buttons=[...document.querySelectorAll('[data-work]')],example=document.getElementById('work-example');
function choose(i){const d=examples[i];buttons.forEach((b,n)=>b.setAttribute('aria-pressed',String(n===i)));['work-domain','work-title','work-request','work-output','work-human'].forEach((id,n)=>document.getElementById(id).textContent=d[n]);document.getElementById('work-focus').textContent='FOCUS / '+d[5];document.getElementById('work-cta').href='mailto:salah@meais.co.uk?subject='+encodeURIComponent(d[6]);example.style.setProperty('--work-accent',d[7]);if(!reduced.matches)example.animate([{opacity:.35,transform:'translateY(7px)'},{opacity:1,transform:'translateY(0)'}],{duration:350,easing:'ease-out'})}

buttons.forEach((b,i)=>{b.addEventListener('click',()=>choose(i));b.addEventListener('keydown',e=>{let n;if(e.key==='ArrowDown'||e.key==='ArrowRight')n=(i+1)%buttons.length;if(e.key==='ArrowUp'||e.key==='ArrowLeft')n=(i+buttons.length-1)%buttons.length;if(e.key==='Home')n=0;if(e.key==='End')n=buttons.length-1;if(n!==undefined){e.preventDefault();choose(n);buttons[n].focus({preventScroll:true})}})});
})();
