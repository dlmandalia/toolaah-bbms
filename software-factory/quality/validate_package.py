"""Bounded structural checks; not a database or production OpenAPI conformance test."""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
required=['README.md','00-SOURCE-AND-DECISIONS.md','01-BRD.md','02-PRD.md','03-SCREEN-SPECIFICATION.md','04-HLD.md','05-LLD.md','06-PRICING-AND-FORMULA-RULES.md','07-ARCHITECTURE-DECISIONS.md','08-IMPLEMENTATION-PLAN.md','09-ACCEPTANCE-AND-TEST-PLAN.md','10-OPEN-DECISIONS-AND-GATES.md','11-TRACEABILITY.md','12-FACTORY-START-PROMPT.md','contracts/openapi.json','contracts/schema.sql','contracts/entity-dictionary.md','screens/index.html']
errors=[]
for f in required:
 if not (root/f).is_file() or not (root/f).stat().st_size:errors.append('Missing/empty '+f)
api=json.loads((root/'contracts/openapi.json').read_text(encoding='utf-8'))
refs=[]
def walk(x):
 if isinstance(x,dict):
  if '$ref' in x:refs.append(x['$ref'])
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
walk(api)
for r in set(refs):
 if not r.startswith('#/'):errors.append('External unresolved ref '+r);continue
 try:
  n=api
  for s in r[2:].split('/'):n=n[s.replace('~1','/').replace('~0','~')]
 except (KeyError,TypeError):errors.append('Broken API ref '+r)
ops=[]
for path,item in api['paths'].items():
 for method,op in item.items():
  if method not in {'get','post','put','patch','delete','options','head','trace'}:continue
  if not op.get('responses'):errors.append('No responses '+path)
  oid=op.get('operationId');ops.append(oid)
  if not oid:errors.append('No operationId '+path)
  params={p['name'] for p in op.get('parameters',[]) if p.get('in')=='path'}
  if set(re.findall(r'{([^}]+)}',path))!=params:errors.append('Path parameters mismatch '+path)
if len(ops)!=len(set(ops)):errors.append('Duplicate operation IDs')
sql=(root/'contracts/schema.sql').read_text(encoding='utf-8')
tables=set(re.findall(r'CREATE TABLE\s+(\w+)',sql,re.I));fks=set(re.findall(r'REFERENCES\s+(\w+)',sql,re.I))
for missing in fks-tables:errors.append('Missing SQL table '+missing)
images=list((root/'references/original-mockups').glob('asset-*.png'))
if len(images)!=11:errors.append('Expected 11 source mockups')
result={'checks':'Required files, JSON parse, local schema references, unique API operation IDs, path parameter declarations, SQL referenced-table names, recovered-image count','limitations':'Not an OpenAPI standard validator, SQL parser/execution, migration test, backend test or security acceptance','apiOperations':len(ops),'apiSchemas':len(api['components']['schemas']),'sqlTables':len(tables),'originalImages':len(images),'errors':errors}
(root/'quality/package-structure-check.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
raise SystemExit(1 if errors else 0)
