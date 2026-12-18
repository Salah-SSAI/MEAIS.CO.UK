import vm from 'node:vm';
import fs from 'node:fs';
import assert from 'node:assert/strict';
const source = fs.readFileSync('assets/measurement.js','utf8');

async function run(config, savedChoice) {
  const storage = new Map(savedChoice ? [['meais-analytics-choice',savedChoice]] : []);
  const scripts=[], banners=[], listeners={};
  const hero={textContent:'Find your first workflow'};
  const document={
    title:'MEAIS', referrer:'https://www.google.com/search?q=private-query',
    head:{appendChild:node=>scripts.push(node)}, body:{appendChild:node=>banners.push(node)},
    addEventListener:(name,fn)=>{listeners[name]=fn;},
    querySelector:sel=>sel==='[data-hero-cta]'?hero:null,
    createElement:tag=>({tagName:tag,attrs:{},listeners:{},children:[],setAttribute(k,v){this.attrs[k]=v;},addEventListener(k,v){this.listeners[k]=v;},append(...x){this.children.push(...x);},remove(){this.removed=true;}})
  };
  const window={location:{origin:'https://www.meais.co.uk',pathname:'/',hostname:'www.meais.co.uk',search:'?utm_source=linkedin&utm_medium=organic_social&utm_campaign=opensource_ai_setup&email=private@example.com',reload(){}},crypto:{getRandomValues:x=>{x[0]=1;}}};
  const context=vm.createContext({document,window,localStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)},fetch:async()=>({ok:true,json:async()=>config}),Uint32Array,Date,URL,encodeURIComponent});
  vm.runInContext(source,context);
  for(let i=0;i<10;i++)await Promise.resolve();
  return {window,scripts,banners,storage,listeners,hero};
}
const config={provider:'ga4',measurement_id:'G-TEST123',experiment:{enabled:true,id:'homepage-cta-v1',control:'Find your first workflow',variant:'Find where AI can save time'}};
let result=await run({...config,measurement_id:''},null);
assert.equal(result.scripts.length,0);assert.equal(result.banners.length,0);
result=await run(config,'declined');
assert.equal(result.scripts.length,0);assert.equal(result.storage.has('meais-ab-homepage-cta-v1'),false);
result=await run(config,null);
assert.equal(result.scripts.length,0);assert.equal(result.banners.length,1);
result.banners[0].children[2].listeners.click();
assert.equal(result.scripts.length,0);assert.equal(result.storage.get('meais-analytics-choice'),'declined');
result=await run(config,'accepted');
assert.equal(result.scripts.length,1);assert.equal(result.hero.textContent,'Find where AI can save time');
assert.equal(result.storage.get('meais-ab-homepage-cta-v1'),'variant');
result.window.meaisTrack('email_draft_prepared',{location:'contact',name:'Sensitive name',email:'private@example.com',workflow:'confidential'});
const sent=result.window.dataLayer.map(x=>Array.from(x));
assert.ok(sent.some(x=>x[0]==='event' && x[1]==='page_view'));
const event=sent.at(-1);
assert.equal(event[1],'email_draft_prepared');
assert.equal(event[2].variant,'variant');
assert.ok(!JSON.stringify(sent).includes('Sensitive name'));
assert.ok(!JSON.stringify(sent).includes('private@example.com'));
assert.ok(!JSON.stringify(sent).includes('confidential'));
assert.ok(!JSON.stringify(sent).includes('private-query'));
assert.ok(sent.some(x=>x[1]==='page_view' && x[2].page_referrer==='https://www.google.com'));
assert.ok(sent.some(x=>x[1]==='page_view' && x[2].page_location.includes('utm_source=linkedin')));
const length=sent.length;result.window.meaisTrack('arbitrary_event');
assert.equal(result.window.dataLayer.length,length);
console.log('PASS: no collection when unconfigured or declined; opt-in gate, stable allocation and event parameter allowlist.');
