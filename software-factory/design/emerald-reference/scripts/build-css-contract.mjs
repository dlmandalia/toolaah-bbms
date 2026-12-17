import fs from 'node:fs';
import postcss from 'postcss';
const rules=[];
for(const file of ['styles.css','ledger.css','primary.css','contacts.css']){
 const root=postcss.parse(fs.readFileSync('src/'+file,'utf8'),{from:file});
 root.walkRules(rule=>{
  const contexts=[];let p=rule.parent;while(p&&p.type!=='root'){if(p.type==='atrule')contexts.unshift('@'+p.name+' '+p.params);p=p.parent;}
  rules.push({source:'source/'+file,line:rule.source.start.line,contexts,selector:rule.selector,declarations:rule.nodes.filter(x=>x.type==='decl').map(x=>({property:x.prop,value:x.value,important:x.important||false}))});
 });
}
fs.writeFileSync('handoff/css-rule-index.json',JSON.stringify({method:'Ordered source CSS declarations. Apply matching selector specificity, media context and cascade; this is not computed browser geometry.',rules},null,2));
console.log(rules.length+' exact CSS rules indexed');
