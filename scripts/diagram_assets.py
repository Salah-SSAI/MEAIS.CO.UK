"""Custom MEAIS diagrams: inline SVG, accessible exploration and standalone assets."""
from html import escape
import json

E=lambda value:escape(str(value),quote=True)
GOLD='#cfae78'

STORIES={
 'system':{
  'eyebrow':'The anatomy of a useful AI service',
  'title':'Knowledge becomes action.',
  'summary':'A defined request moves through approved context, a scoped task and human review before anything changes.',
  'steps':[
   ('Approved sources','Start with information the task is allowed to use.','Documents, system records and business rules need owners and access boundaries.'),
   ('Useful context','Bring the right evidence into the work.','The knowledge layer retrieves relevant information. A source reference helps people check the result.'),
   ('A defined task','Give the agent a job and appropriate tools.','Separate the permission to prepare a result from the permission to change a business record.'),
   ('Human review','Put judgement at the point that matters.','A person checks the draft, handles exceptions and approves consequential actions.'),
   ('Controlled action','Complete the agreed next step.','An authorised action reaches the business system, with a named owner for ongoing operation.')],
  'default':1},
 'knowledge':{
  'eyebrow':'Inside the Company Brain',
  'title':'Connected knowledge. Clear boundaries.',
  'summary':'Source ownership and access come before retrieval. A useful answer carries evidence people can inspect.',
  'steps':[
   ('The sources','Begin with material the business trusts.','Policies, operating guides, records and team knowledge need a clear owner and update process.'),
   ('Access rules','Retrieve only what this user may use.','The source being connected does not mean every employee or agent should be able to read it.'),
   ('Relevant context','Find the evidence for the question.','Retrieval supplies selected material to the model. Missing or conflicting evidence needs an appropriate fallback.'),
   ('Referenced answer','Make the result easier to check.','Return a useful answer with source references, and make uncertainty visible when the evidence is insufficient.')],
  'default':1},
 'stack':{
  'eyebrow':'A deployment, considered in layers',
  'title':'A working setup has a foundation.',
  'summary':'The model is one part of the installation. Each layer needs to fit the task and have an operating owner.',
  'steps':[
   ('Environment','Start with a suitable place to run.','Assess hardware, memory, storage, operating-system compatibility and the expected workload.'),
   ('Runtime + model','Choose and configure compatible components.','Review the selected runtime and model licences, resource needs, versions and performance.'),
   ('Interface + access','Give the team an appropriate way in.','Configure the supported interface, authentication, permissions and integrations for the intended users.'),
   ('Ongoing support','Make operation part of the plan.','Agree testing, handover, updates, recovery and the route for help. Coverage depends on the support scope.')],
  'default':1}
}

def palette(dark):
 return {'ink':'#edf4f8' if dark else '#15334b','muted':'#a8bfce' if dark else '#526e7d','line':'#496578' if dark else '#a9c0ca','card':'#102b40' if dark else '#ffffff','soft':'#193c52' if dark else '#edf4f6','blue':'#82a4ed' if dark else '#3566bd','teal':'#6bdbc3' if dark else '#217d6a'}

def opening(kind,title,description,dark=False,height=690):
 p=palette(dark)
 return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" class="architectural-map {kind}-map" role="img" aria-labelledby="{kind}-svg-title {kind}-svg-desc">
<title id="{kind}-svg-title">{E(title)}</title><desc id="{kind}-svg-desc">{E(description)}</desc>
<defs><linearGradient id="{kind}-metal" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{p['soft']}"/><stop offset="1" stop-color="{p['card']}"/></linearGradient><linearGradient id="{kind}-line" x1="0" x2="1"><stop stop-color="{p['teal']}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient></defs>
<style>.{kind}-map text{{font-family:'DM Sans',DejaVu Sans,sans-serif;fill:{p['ink']}}}.{kind}-map .svg-label{{font-size:26px;font-weight:600}}.{kind}-map .svg-note{{font-size:21px;fill:{p['muted']}}}.{kind}-map .svg-overline{{font-size:19px;letter-spacing:2px;fill:{p['muted']}}}.{kind}-map .svg-core{{font-size:32px;font-weight:650;letter-spacing:2px}}.{kind}-map .route{{fill:none;stroke:{p['line']};stroke-width:2}}.{kind}-map .route-running{{fill:none;stroke:url(#{kind}-line);stroke-width:2.6;stroke-dasharray:5 13;stroke-linecap:round}}.{kind}-map .node-frame{{stroke:{p['line']};stroke-width:1.3}}.{kind}-map .fine-rule{{stroke:{p['line']};stroke-width:1;opacity:.5}}</style>'''

def text(x,y,value,style='svg-label',anchor='start'):
 return f'<text x="{x}" y="{y}" class="{style}" text-anchor="{anchor}">{E(value)}</text>'

def route(kind,path,stage):
 return f'<path class="route" d="{path}"/><path class="route-running" data-route-stage="{stage}" d="{path}"/>'

def node(x,y,w,h,label,note,index,p,kind='system'):
 return f'<g class="diagram-node" data-node="{index}"><rect class="node-frame" x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{p["card"]}"/>'+text(x+22,y+39,label)+text(x+22,y+70,note,'svg-note')+'</g>'

def system_svg(dark=False):
 p=palette(dark)
 svg=opening('system','From approved knowledge to a controlled action','Approved documents, system records and business rules feed the MEAIS context layer. An agent prepares a defined task. Human review precedes an authorised update to business systems.',dark,690)
 svg+=text(36,52,'THE REQUEST','svg-overline')+text(36,98,'Prepare this customer’s case.','svg-label')
 svg+='<path class="fine-rule" d="M36 124H864"/>'
 for path,stage in [('M238 214C310 214 295 315 352 315',0),('M238 329H352',0),('M238 444C310 444 295 343 352 343',0),('M558 329H648',2),('M758 385V506',3),('M648 559H526',4)]:svg+=route('system',path,stage)
 svg+=node(36,168,202,92,'Documents','Owned sources',0,p)+node(36,283,202,92,'Records','Case history',0,p)+node(36,398,202,92,'Rules','Business scope',0,p)
 svg+=f'<g class="diagram-node core-node" data-node="1"><rect class="node-frame" x="352" y="225" width="206" height="208" rx="52" fill="url(#system-metal)"/><path d="M376 254L455 235L534 254M376 403L455 423L534 403" fill="none" stroke="{GOLD}" stroke-width="1.2" opacity=".7"/>'+text(455,314,'MEAIS','svg-core','middle')+text(455,351,'Relevant context','svg-note','middle')+f'<path d="M399 369H511" stroke="{p["teal"]}" stroke-width="1.5"/></g>'
 svg+=node(648,281,220,104,'AI agent','A defined task',2,p)+node(648,506,220,104,'Review','Human approval',3,p)+node(306,506,220,104,'Action','Approved update',4,p)
 svg+=f'<circle cx="758" cy="449" r="17" fill="{p["card"]}" stroke="{GOLD}" stroke-width="1.3"/><path d="M751 449L756 454L765 443" fill="none" stroke="{GOLD}" stroke-width="2"/>'
 svg+=text(36,651,'An illustrative workflow. Permissions and review are part of the design.','svg-note')+'</svg>'
 return svg

def knowledge_svg(dark=False):
 p=palette(dark);svg=opening('knowledge','A knowledge layer with access before retrieval','Approved policies, guides, records and team knowledge connect through access rules. Relevant evidence then supports an answer with references. The diagram illustrates a design approach, not live access enforcement.',dark,640)
 for i,(label,note) in enumerate([('Policies','Guidance'),('Guides','Operating steps'),('Records','Context'),('Knowledge','Team-owned')]):
  x=24+i*220
  svg+=node(x,58,194,102,label,note,0,p,'knowledge')
  svg+=route('knowledge',f'M{x+97} 160V192Q{x+97} 224 450 244',1)
 svg+=f'<g class="diagram-node" data-node="1"><rect class="node-frame" x="203" y="244" width="494" height="104" rx="22" fill="url(#knowledge-metal)"/><path d="M236 273V298Q236 317 253 325Q270 317 270 298V273L253 266Z" fill="none" stroke="{GOLD}" stroke-width="1.8"/>'+text(295,285,'Identity + access rules')+text(295,318,'Permissions before retrieval','svg-note')+'</g>'
 svg+=route('knowledge','M450 348V395Q450 417 302 417V450',2)
 svg+=route('knowledge','M428 500H478',3)
 svg+=node(174,450,254,104,'Evidence','Task evidence',2,p,'knowledge')
 svg+=node(478,450,254,104,'Answer','Source references',3,p,'knowledge')
 svg+=text(450,611,'Source ownership · Update rules · Human verification','svg-note','middle')+'</svg>'
 return svg

def stack_svg(dark=False):
 p=palette(dark);svg=opening('stack','The layers of a supported AI installation','From bottom to top: suitable environment, runtime and model, interface and access, and an ongoing support plan. Each layer needs configuration, testing and ownership.',dark,630)
 layers=[(0,456,'#e5edf0','#c3d1d8','Host','Environment','Hardware fit','Operating needs'),(1,336,'#b8cceb','#7c9bc8','Model','Model runtime','Version + licence fit','Task performance'),(2,216,'#b7dfd3','#7db6a4','Access','Interface','Users and access','Supported controls'),(3,96,'#e6d2b0','#bda178','Support','Support plan','Updates + recovery','A route for help')]
 for index,y,top,side,label,title,note,note2 in layers:
  svg+=f'<g class="diagram-node stack-layer" data-node="{index}" style="animation-delay:-{index*1.4}s"><polygon points="74,{y+32} 335,{y-25} 598,{y+37} 337,{y+99}" fill="{top}" stroke="{p["line"]}" stroke-width="1.2"/><path d="M74 {y+32}V{y+51}L337 {y+118}L598 {y+56}V{y+37}L337 {y+99}Z" fill="{side}" stroke="{p["line"]}" stroke-width="1.2"/><path class="node-frame" d="M74 {y+32}L335 {y-25}L598 {y+37}L337 {y+99}Z" fill="none"/>'+f'<text x="335" y="{y+51}" text-anchor="middle" style="font-size:29px;font-weight:650;fill:#15334b">{label}</text>'
  svg+=f'<path class="fine-rule" d="M601 {y+38}H637"/>'+text(658,y+18,title)+text(658,y+52,note,'svg-note')+text(658,y+80,note2,'svg-note')+'</g>'
 svg+=text(450,612,'Installation is one part of an operating plan.','svg-note','middle')+'</svg>'
 return svg

def method_svg():
 p=palette(False);svg=opening('method','A delivery loop with decisions between phases','Assess the constraint, test a focused prototype, integrate with control and operate. Evidence and review determine the next step, with a feedback loop for improvement.',False,340)
 for i in range(3):
  x=90+i*240;svg+=route('method',f'M{x+36} 94H{x+204}',i)
  mid=x+120;svg+=f'<path d="M{mid} 85L{mid+9} 94L{mid} 103L{mid-9} 94Z" fill="#ffffff" stroke="{GOLD}" stroke-width="1.6"/>'
 for i,(label,note) in enumerate([('Assess','Clear purpose'),('Test','Tested value'),('Integrate','Approved scope'),('Operate','Named owner')]):
  x=90+i*240
  svg+=f'<circle data-diagram-step="" class="node-frame" cx="{x}" cy="94" r="34" fill="'+('#58e6c5' if i==0 else '#e2ebef')+f'"/><circle cx="{x}" cy="94" r="6" fill="#15334b"/>'
  svg+=text(x,168,label,'svg-label','middle')+text(x,201,note,'svg-note','middle')
 svg+=route('method','M810 234V260Q810 289 780 289H361Q330 289 330 259V237',3)
 svg+=text(570,272,'Measure · review · refine','svg-note','middle')+'</svg>'
 return svg

def render_diagram(kind,dark=False,svg=None):
 story=STORIES[kind];identifier='meais-'+kind;stage=story['default']
 if svg is None: svg={'system':system_svg,'knowledge':knowledge_svg,'stack':stack_svg}[kind](dark)
 controls=''.join(f'<button type="button" class="diagram-step" data-diagram-select="{i}" aria-pressed="{str(i==stage).lower()}" aria-controls="{identifier}-caption">{E(step[0])}</button>' for i,step in enumerate(story['steps']))
 mobile='<ol class="diagram-mobile" aria-label="Diagram stages">'+''.join(f'<li data-node="{i}"><span class="mobile-node-mark" aria-hidden="true"></span><strong>{E(step[0])}</strong><span>{E(step[1])}</span></li>' for i,step in enumerate(story['steps']))+'</ol>'
 return f'''<section class="bespoke-diagram {'diagram-dark' if dark else 'diagram-light'}" data-diagram="{kind}" data-stage="{stage}" aria-label="{E(story['title'])}"><div class="diagram-heading"><p class="diagram-kicker">{E(story['eyebrow'])}</p><h2>{E(story['title'])}</h2></div><div class="diagram-controls" role="group" aria-label="Explore diagram stages">{controls}</div><div class="diagram-canvas">{svg}</div>{mobile}<div class="diagram-caption" id="{identifier}-caption"><p class="caption-label" data-diagram-label>{E(story['steps'][stage][0])}</p><h3 data-diagram-title>{E(story['steps'][stage][1])}</h3><p data-diagram-copy>{E(story['steps'][stage][2])}</p></div><div class="diagram-toolbar"><span>Illustrative service design</span><button type="button" class="diagram-pause" aria-pressed="false">Pause motion</button></div><script type="application/json" class="diagram-story">{json.dumps(story).replace('<',chr(92)+'u003c')}</script></section>'''

def render_methodology():
 return '<div class="method-visual"><div class="diagram-canvas">'+method_svg()+'</div><p class="method-mobile-note">Assess · Test · Integrate · Operate<br>Each transition has a decision. Evaluation feeds the next improvement.</p><div class="diagram-toolbar"><span>A cycle of evidence and decisions</span><button type="button" class="diagram-pause" aria-pressed="false">Pause motion</button></div></div>'

def exports():
 return {'operating-system.svg':system_svg(True),'knowledge-architecture.svg':knowledge_svg(),'ai-stack.svg':stack_svg(),'methodology.svg':method_svg()}
