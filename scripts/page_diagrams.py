"""Page-specific explanatory journeys; no simulated client results."""
from diagram_assets import STORIES, render_diagram, opening, route, node, text, palette

# Title, four concise visual stages, and the decisions behind them.
JOURNEYS = {
'services': ('One service house. Connected delivery.', ['Understand','Connect','Deliver','Operate'], ['Find the constraint before choosing technology.','Bring knowledge, systems and permissions together.','Combine the right engineering, design, data and content work.','Agree ownership, review and support around the result.']),
'fractional-ai-operator': ('Someone owns the next decision.', ['Priorities','Backlog','Delivery','Review'], ['Identify where AI could relieve recurring work.','Rank opportunities by value, feasibility and risk.','Coordinate agreed changes across people and systems.','Review quality, running cost and the next priority.']),
'software-factory': ('From business task to useful software.', ['Task','Prototype','Test','Release'], ['Describe the job and the people doing it.','Build a focused interface around the workflow.','Check realistic cases, permissions and failure paths.','Release agreed scope with handover and operating responsibilities.']),
'design-factory': ('Make the next step feel obvious.', ['Observe','Map','Design','Validate'], ['Understand user goals and points of friction.','Map the decisions and information a person needs.','Create an experience with clear hierarchy and accessible controls.','Review usability before investing in a wider build.']),
'data-factory': ('Turn scattered records into usable evidence.', ['Sources','Prepare','Validate','Use'], ['Identify approved records and their owners.','Structure and normalise the information needed for the task.','Flag missing, conflicting and unreliable fields.','Deliver a reviewable dataset or connected workflow.']),
'content-factory': ('Expertise becomes content with a purpose.', ['Expertise','Draft','Review','Publish'], ['Start with real knowledge and a clear audience.','Shape useful answers around the questions buyers ask.','Check facts, voice and commercial claims with an owner.','Publish approved material and evaluate its usefulness.']),
'ai-strategy': ('Choose a first move you can evaluate.', ['Constraint','Options','Baseline','Decision'], ['Name the recurring business problem.','Compare AI, process changes and existing tools.','Record current effort, quality and cost.','Agree a bounded test and conditions to proceed.']),
'systems-integration': ('Connect the work without losing control.', ['Systems','Contract','Test','Monitor'], ['Identify source and destination systems.','Define fields, permissions and exception handling.','Check normal cases, retries and failed updates.','Agree who investigates issues and maintains connections.']),
'agent-security': ('Boundaries belong inside the design.', ['Identity','Scope','Approval','Review'], ['Establish who or what is making the request.','Limit source access, tools and execution permissions.','Place human checks before consequential actions.','Agree logging, incident handling and change review.']),
'private-ai': ('Privacy starts with the deployment choices.', ['Needs','Location','Access','Operation'], ['Describe information sensitivity and handling requirements.','Assess hosting and model options against those requirements.','Define users, source permissions and credential handling.','Plan retention, updates, recovery and responsibilities.']),
'solutions': ('Start where the work slows down.', ['Find friction','Pick a task','Prove value','Expand'], ['Look for repeated preparation, searching or handoffs.','Choose one workflow with an owner and usable evidence.','Measure the completed work, including human review.','Extend only when the first change earns its place.']),
'insights': ('Better questions. Better AI decisions.', ['Understand','Choose','Evaluate','Apply'], ['Learn what an AI-native service actually involves.','Select a workflow with clear boundaries.','Compare quality, effort and total operating cost.','Use the evidence to decide the next step.']),
'what-is-an-ai-native-service': ('AI does the preparation. People own the result.', ['Business work','AI assistance','Human judgement','Useful result'], ['Begin with an outcome the business needs.','Use models to support suitable parts of delivery.','Keep accountable people at the decisions that matter.','Judge the service by completed work, quality and cost.']),
'choosing-your-first-ai-workflow': ('A small test should answer a big question.', ['Recurring task','Clear owner','Baseline','Pilot decision'], ['Choose work that repeats often enough to assess.','Find someone able to judge whether the result is useful.','Measure current effort, errors and review time.','Compare a bounded test and decide to improve, integrate or stop.']),
'open-source-ai-deployment-checklist': ('Check the fit before the installation.', ['Workload','Licence','Resources','Support'], ['Define users, task quality and expected demand.','Review model and software licence conditions.','Check memory, hardware, storage and access needs.','Agree maintenance, recovery and a route for help.']),
'about': ('A connected team around your business work.', ['Your workflow','Our disciplines','Shared decisions','Accountability'], ['Bring the recurring problem and intended outcome.','Combine knowledge, agents and delivery work as needed.','Agree scope, review points and responsibilities.','Keep a named owner for quality and ongoing operation.']),
'contact': ('A clear next step, without a technical brief.', ['Your task','Your context','Your goal','Discuss scope'], ['Describe one task that keeps coming back.','Tell us which systems and people it touches.','Explain what a useful improvement would look like.','Send your email draft so we can discuss an appropriate engagement.']),
'ai-native-service-film': ('From busywork to a better way through.', ['The friction','The connection','The controls','The next step'], ['See where repeated preparation takes time from the team.','Understand how knowledge and AI-assisted tasks connect.','Keep review, access and operating ownership visible.','Bring one recurring task to a conversation with MEAIS.']),
'privacy': ('You choose when your enquiry leaves the browser.', ['Local draft','Your review','Email app','You send'], ['The helper prepares text in the page without a website submission.','Check the draft and remove confidential or sensitive details.','Choose to open your email app or copy the message.','Your provider and MEAIS receive the message only when you send it.']),
}


def journey_svg(kind, story, dark=False):
 p=palette(dark)
 svg=opening(kind,story['title'],' '.join(step[2] for step in story['steps']),dark,560)
 # A folded, spacious route makes the handoff and return for review explicit.
 for d,i in [('M408 140H490',0),('M679 194V350',1),('M490 404H408',2)]: svg+=route(kind,d,i)
 for i,(x,y) in enumerate([(30,86),(490,86),(490,350),(30,350)]):
  svg+=node(x,y,378,108,story['steps'][i][0],['Define the starting point','Make the connection','Check the result','Agree the next step'][i],i,p,kind)
 svg+=f'<path class="fine-rule" fill="none" d="M219 350V276H679"/>'+text(450,264,'Evidence informs the next decision','svg-note','middle')
 return svg+'</svg>'


def page_diagram(path, solutions):
 key=path.strip('/').split('/')[-1]
 if path.startswith('/solutions/') and key!='solutions':
  solution=next(s for s in solutions if s['slug']==key)
  labels={'customer-operations':['Case history','Case summary','Team review','Approved update'],'sales-operations':['CRM context','Follow-up draft','Owner review','Approved message'],'document-operations':['Source document','Structured fields','Exception review','Approved record'],'internal-knowledge':['Approved sources','Access check','Cited answer','Owner escalation']}[key]
  title='A clearer route through '+solution['name'].lower()+'.'
  descriptions=['Use only the sources authorised for this task: '+', '.join(solution['sources'])+'.',solution['draft'],solution['approval'],solution['boundary']]
 else:
  title,labels,descriptions=JOURNEYS[key]
 story={'eyebrow':'Explore the idea','title':title,'summary':descriptions[0],'default':0,'steps':[(label,['Establish the starting point.','Connect the right work.','Make the result reviewable.','Decide what happens next.'][i],description) for i,(label,description) in enumerate(zip(labels,descriptions))]}
 kind='journey-'+key
 STORIES[kind]=story
 return render_diagram(kind, svg=journey_svg(kind,story))
