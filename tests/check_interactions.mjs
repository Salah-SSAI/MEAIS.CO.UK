import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

// Execute the actual enhancement script against a minimal DOM adapter.
// This checks event logic and output handling, not browser layout or accessibility.
class Element {
  constructor() { this.listeners = {}; this.attributes = {}; this.hidden = true; this.textContent = ''; this.value = ''; this.dataset = {}; }
  addEventListener(name, callback) { this.listeners[name] = callback; }
  setAttribute(name, value) { this.attributes[name] = value; }
  focus() { this.focused = true; }
  select() { this.selected = true; }
  querySelector(selector) { return this.children[selector]; }
}
const ids = {};
for (const id of ['workflow-data','workflow-panel','method-data','method-panel','enquiry-form','interest','email-output','email-draft','email-link','copy-email','enquiry-status']) ids[id] = new Element();
const workflows = JSON.parse(fs.readFileSync('content/solutions.json', 'utf8'));
ids['workflow-data'].textContent = JSON.stringify(workflows);
ids['workflow-panel'].children = Object.fromEntries(['name','problem','summary','request','evidence','draft','approval','detail'].map(k => [`[data-${k}]`, new Element()]));
const workflowButtons = workflows.map(w => { const b = new Element(); b.dataset.workflow = w.slug; return b; });
const methods = [{name:'Assess',description:'Find the task',output:'A baseline',gate:'Is it worthwhile?'},{name:'Build',description:'Prove the change',output:'A prototype',gate:'Is it useful?'}];
ids['method-data'].textContent = JSON.stringify(methods);
ids['method-panel'].children = Object.fromEntries(['title','description','output','gate'].map(k => [`[data-method-${k}]`, new Element()]));
const methodButtons = methods.map((_,i) => { const b = new Element(); b.dataset.method = String(i); return b; });
const diagramNodes = methods.map(() => new Element());
let fields = new Map([['name','A visitor'],['workflow','<script>alert(1)</script>'],['systems','CRM'],['outcome','Less correction effort'],['interest','Build a Company Brain']]);
ids['enquiry-form'].reportValidity = () => true;
const document = { getElementById: id => ids[id], querySelectorAll: selector => ({'[data-workflow]':workflowButtons,'[data-method]':methodButtons,'[data-diagram-step]':diagramNodes}[selector] || []) };
const context = vm.createContext({ document, window:{location:{search:'?service=open-source-ai'}}, FormData: class { get(k) {return fields.get(k);} }, navigator: {clipboard:{writeText:async () => {throw new Error('Unavailable');}}}, encodeURIComponent });
vm.runInContext(fs.readFileSync('assets/native.js','utf8'), context);
assert.equal(ids.interest.value,'Open-source AI setup and support');

workflowButtons[2].listeners.click();
assert.equal(ids['workflow-panel'].children['[data-request]'].textContent, workflows[2].request);
assert.equal(ids['workflow-panel'].children['[data-detail]'].href, '/solutions/document-operations/');
assert.equal(workflowButtons[2].attributes['aria-pressed'], 'true');
assert.equal(workflowButtons[0].attributes['aria-pressed'], 'false');
methodButtons[1].listeners.click();
assert.equal(ids['method-panel'].children['[data-method-gate]'].textContent, methods[1].gate);
assert.equal(diagramNodes[1].attributes.fill, '#58e6c5');
let prevented = false;
ids['enquiry-form'].listeners.submit({preventDefault(){prevented=true;}});
assert.ok(prevented);
assert.equal(ids['email-output'].hidden, false);
assert.ok(ids['email-draft'].value.includes('<script>alert(1)</script>'));
assert.ok(ids['email-link'].href.includes('%3Cscript%3E'));
assert.ok(ids['enquiry-status'].textContent.includes('Nothing has been sent'));
await ids['copy-email'].listeners.click();
assert.equal(ids['email-draft'].selected, true);
console.log('PASS: workflow selection, method diagram update, local email draft, encoded input and clipboard fallback. Browser QA remains separate.');
