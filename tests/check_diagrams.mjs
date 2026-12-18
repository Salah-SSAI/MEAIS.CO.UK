import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';

const html=fs.readFileSync('index.html','utf8');
const story=JSON.parse(html.match(/<script type="application\/json" class="diagram-story">(.*?)<\/script>/s)[1]);
class Element{
 constructor(){this.dataset={};this.attributes={};this.listeners={};this.textContent='';this.disabled=false;this.classes=new Set();this.classList={add:k=>this.classes.add(k),toggle:(k,on)=>on?this.classes.add(k):this.classes.delete(k)};}
 addEventListener(k,f){this.listeners[k]=f;}
 setAttribute(k,v){this.attributes[k]=v;}
 querySelector(k){return this.children?.[k]??null;}
 querySelectorAll(k){return this.collections?.[k]??[];}
}
const root=new Element(),method=new Element();
const caption=new Element();caption.children=Object.fromEntries(['label','title','copy'].map(k=>[`[data-diagram-${k}]`,new Element()]));
const buttons=story.steps.map((_,i)=>{const b=new Element();b.dataset.diagramSelect=String(i);return b;});
const storyNode=new Element();storyNode.textContent=JSON.stringify(story);
root.children={'.diagram-pause':new Element(),'.diagram-story':storyNode,'.diagram-caption':caption};root.collections={'[data-diagram-select]':buttons};
method.children={'.diagram-pause':new Element()};
const reduced={matches:false,handlers:[],addEventListener(k,f){if(k==='change')this.handlers.push(f);}};
const listeners={};
const document={hidden:false,querySelectorAll:()=>[root,method],addEventListener:(k,f)=>listeners[k]=f};
let observer;
class Observer{constructor(callback){this.callback=callback;this.observed=[];observer=this;}observe(node){this.observed.push(node);}}
const context=vm.createContext({document,window:{matchMedia:()=>reduced},IntersectionObserver:Observer});
vm.runInContext(fs.readFileSync('assets/diagrams.js','utf8'),context);
assert.equal(observer.observed.length,2);
observer.callback([{target:root,isIntersecting:true},{target:method,isIntersecting:false}]);
assert.ok(root.classes.has('is-inview'));assert.ok(!method.classes.has('is-inview'));
buttons[3].listeners.click();
assert.equal(root.dataset.stage,'3');assert.equal(buttons[3].attributes['aria-pressed'],'true');
assert.equal(buttons[0].attributes['aria-pressed'],'false');
assert.equal(caption.children['[data-diagram-title]'].textContent,story.steps[3][1]);
assert.equal(caption.attributes['aria-live'],'polite');
root.children['.diagram-pause'].listeners.click();
assert.equal(root.dataset.paused,'true');assert.equal(root.children['.diagram-pause'].textContent,'Play motion');
root.children['.diagram-pause'].listeners.click();assert.equal(root.dataset.paused,'false');
reduced.matches=true;reduced.handlers.forEach(fn=>fn({matches:true}));
assert.equal(root.dataset.paused,'true');assert.equal(method.dataset.paused,'true');
assert.equal(root.children['.diagram-pause'].disabled,true);assert.equal(root.children['.diagram-pause'].textContent,'Reduced motion');
document.hidden=true;listeners.visibilitychange();assert.ok(root.classes.has('document-hidden'));
document.hidden=false;listeners.visibilitychange();assert.ok(!root.classes.has('document-hidden'));
console.log('PASS: diagram selection, readable captions, viewport gating, pause/play, reduced motion and hidden-document state.');
