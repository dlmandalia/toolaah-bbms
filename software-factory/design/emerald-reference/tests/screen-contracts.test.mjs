import test from 'node:test';
import assert from 'node:assert/strict';
import {createServer} from 'vite';
import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {readFile,writeFile,mkdir} from 'node:fs/promises';

test('all 23 routes render and expose an auditable default control inventory',async()=>{
 const server=await createServer({server:{middlewareMode:true},appType:'custom'});
 try {
 const {App}=await server.ssrLoadModule('/src/App.jsx');
 const modules=await Promise.all(['Ledger','PrimaryScreens','SupportScreens','TradeForms','FulfilmentScreens'].map(n=>server.ssrLoadModule('/src/'+n+'.jsx')));
 const source=await readFile('src/App.jsx','utf8');
 const match=source.match(/const inventory=(\[.*?\]);/s);
 assert.ok(match,'screen inventory must be discoverable');
 const inventory=Function('return '+match[1])();
 assert.equal(inventory.length,23);
 assert.equal(new Set(inventory.map(x=>x[0])).size,23);
 const reports=[];
 for(const [id,title] of inventory){
  globalThis.location={search:'?screen='+id};
  const html=renderToStaticMarkup(React.createElement(App));
  assert.ok(html.includes('id="main"'),id+' main landmark');
  assert.ok(!html.includes('Supporting screen is not selected'),id+' assigned component');
  // App retains hidden sibling components. Restrict inventory to visible main subtree.
  const component=['SCR-05','SCR-06'].includes(id)?modules[0].default:['SCR-03','SCR-04','SCR-09','SCR-10','SCR-16'].includes(id)?modules[1].default:['SCR-01','SCR-02','SCR-21','SCR-22','SCR-23'].includes(id)?modules[2].SupportScreens:['SCR-07','SCR-08'].includes(id)?modules[3].LedgerScreens:modules[4].default;
  const main=renderToStaticMarkup(React.createElement(component,{screen:id,metal:id==='SCR-06'?'Silver':'Gold',go:()=>{},onNavigate:()=>{},notify:()=>{}}));
  assert.ok(main.length>100,id+' route body');
  reports.push({id,title,htmlBytes:html.length,mainHtml:main,inventoryMethod:'SSR current route component default state. CSS-hidden desktop/touch alternative controls may both be present.'});
 }
 await mkdir('reports',{recursive:true});
 await writeFile('reports/ssr-screen-inventory.json',JSON.stringify({generatedAt:new Date().toISOString(),scope:'Renderability only. No browser, visual fidelity, interaction or persistence assertions.',screens:reports},null,2));
 }finally{await server.close();delete globalThis.location;}
});

test('visual contract source contains serif titles, Phosphor icons and responsive ledger anatomy',async()=>{
 const [css,ledger,ui,app]=await Promise.all(['styles.css','ledger.css','ui.jsx','App.jsx'].map(p=>readFile('src/'+p,'utf8')));
 assert.match(css,/Georgia/);assert.match(css,/prefers-reduced-motion/);
 assert.match(css,/max-width:599px/);assert.match(css,/max-width:1099px/);
 assert.match(ui,/@phosphor-icons\/react/);assert.match(ui,/weight="regular"/);
 assert.match(ledger,/sage|--sage|#e9f0d1/);assert.match(app,/aria-label="Touch navigation"/);
 assert.match(app,/popstate/);assert.match(app,/showModal/);
});

test('designer contract gives every inherited field and action a deterministic treatment',async()=>{
 const screens=JSON.parse(await readFile('handoff/screen-contracts.json','utf8'));
 assert.equal(screens.length,23);
 assert.equal(screens.reduce((n,s)=>n+s.fieldDesignTreatments.length,0),119);
 assert.equal(screens.reduce((n,s)=>n+s.actionDesignTreatments.length,0),76);
 for(const screen of screens){
  assert.ok(screen.fixedAnatomy.sequence.length>=4,screen.id+' fixed anatomy');
  for(const field of screen.fieldDesignTreatments){
   for(const key of ['label','control','placement','visibility','helper','validation','validationPresentation'])assert.ok(field[key],screen.id+' '+field.label+' '+key);
   for(const width of ['320','390','834','1194','1440'])assert.ok(field.responsive[width],screen.id+' '+width);
  }
  for(const action of screen.actionDesignTreatments){
   for(const key of ['label','placement','style','trigger','result','validation','pending','error','success','cancel','confirmation'])assert.ok(action[key],screen.id+' '+action.label+' '+key);
  }
  for(const state of ['loading','empty','error','success','cancelled','partial','disabled'])assert.ok(screen.designedStates[state],screen.id+' '+state);
 }
});

