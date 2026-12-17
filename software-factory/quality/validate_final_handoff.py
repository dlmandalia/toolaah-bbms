"""Validate handoff completeness and exact synthetic formula evidence, not production code."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext
import json, re, hashlib, zipfile
r=Path(__file__).resolve().parents[1]
errors=[]
def require(ok,message):
    if not ok:errors.append(message)
def rupee(x):
    sign=-1 if x<0 else 1
    x=abs(x);whole=x.numerator//x.denominator
    return F(sign*(whole+(1 if x-whole>F(1,2) else 0)))
fixtures=json.loads((r/'references/pricing-golden-fixtures.json').read_text(encoding='utf-8'))
require(len(fixtures['cases'])==12,'Expected all12 pricing method/metal/direction fixtures')
for case in fixtures['cases']:
    i=case['inputs'];m=i['pricingMethod'];v={};f=lambda k:F(i[k])
    v['rateUnits']=f('nominalKg')*(100 if i['metal']=='GOLD' else 1)
    if m=='SPOT':
        v['netSpotUsdPerTroyOz']=f('spotUsdPerTroyOz')+f('premiumUsdPerTroyOz')
        v['convertedBaseRateInrPerPricingUnit']=v['netSpotUsdPerTroyOz']*f('workbookFactor')*f('usdInr')/f('workbookDivisor')
        rate=v['convertedBaseRateInrPerPricingUnit']+f('dutyInrPerPricingUnit')
    elif m=='REFERENCE':rate=f('referenceRateInrPerPricingUnit')+f('premiumInrPerPricingUnit')
    elif m=='OUTRIGHT':rate=f('inclusiveRateInrPerPricingUnit')/(1+f('gstFraction'))
    else:raise AssertionError(m)
    v['baseRateInrPerPricingUnit']=rate
    v['baseValueInr']=rate*v['rateUnits']
    v['gstInr']=v['baseValueInr']*f('gstFraction')
    v['tdsInr']=v['baseValueInr']*f('tdsFraction') if i['tdsApplicable'] else F(0)
    v['rawPayableInr']=v['baseValueInr']+v['gstInr']-v['tdsInr']
    v['finalPayableInr']=rupee(v['rawPayableInr'])
    v['roundOffInr']=v['finalPayableInr']-v['rawPayableInr']
    for k,x in v.items():
        require(x==F(case['exactRational'][k]),case['id']+' exact '+k)
        with localcontext() as ctx:
            ctx.prec=120
            raw=Decimal(x.numerator)/Decimal(x.denominator)
            require(abs(raw-Decimal(case['expected'][k]))<=Decimal('1e-70'),case['id']+' decimal '+k)
    require(F(case['expected']['finalPayableInr'])==v['finalPayableInr'],case['id']+' exact final')
for x,y in [('1000.49','1000'),('1000.5','1000'),('1000.51','1001'),('-1000.49','-1000'),('-1000.5','-1000'),('-1000.51','-1001'),('0.5','0'),('-0.5','0')]:
    require(rupee(F(x))==F(y),'Rounding '+x)
attext=(r/'09-ACCEPTANCE-AND-TEST-PLAN.md').read_text(encoding='utf-8')
at=re.findall(r'^\| (AT\d+) \|',attext,re.M)
require(len(at)==61 and len(set(at))==61,'Expected61 unique acceptance case definitions')
screens=re.findall(r'^\| (SCR-\d+) \|',(r/'03-SCREEN-SPECIFICATION.md').read_text(encoding='utf-8'),re.M)
require(len(screens)==23 and len(set(screens))==23,'Expected23 screen contracts')
qa=json.loads((r/'references/handoff-qa-decisions.json').read_text(encoding='utf-8'))
require({x['question'] for x in qa['decisions']}==set(range(1,61)),'Missing Q&A answer record')
required=['START-HERE.md','AGENTS.md','deployment/WINDOWS-SERVER-HANDOFF.md','deployment/configuration.example.json','design/emerald-reference/BUSINESS-PRECEDENCE.md','design/emerald-reference/package-lock.json','design/emerald-reference/handoff/index.html','design/emerald-reference/handoff/BBDM-Emerald-Design-Handoff.pdf','design/emerald-reference/handoff/BBDM-Emerald-Responsive-Screen-Atlas.pdf']
for name in required:require((r/name).is_file(),'Missing '+name)
# Verify packaged native screenshot evidence without claiming a new visual/browser audit.
visual=r/'design/emerald-reference'
manifest=json.loads((visual/'reports/PACKAGED-SCREENSHOT-MANIFEST.json').read_text(encoding='utf-8'))
require(len(manifest['images'])==69,'Expected69 historical device captures')
for entry in manifest['images']:
    p=visual/entry['path'].replace('\\','/')
    require(p.is_file(),'Missing capture '+str(p))
    if p.is_file():require(hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256'],'Capture hash '+str(p))
# Portable Markdown links in active requirements must resolve within the deliverable.
for p in [r/'README.md',r/'START-HERE.md']+list(r.glob('[0-9][0-9]-*.md')):
    t=p.read_text(encoding='utf-8')
    require(not re.search(r'^(<<<<<<<|=======|>>>>>>>)',t,re.M),'Merge marker '+p.name)
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',t):
        target=target.strip('<>').split('#')[0]
        if not target or '://' in target or target.startswith('mailto:'):continue
        require((p.parent/target).exists(),'Broken active link '+p.name+': '+target)
result={'status':'PASS' if not errors else 'FAIL','pricingFixtures':12,'roundingCases':8,'plannedAcceptanceCases':len(at),'screens':len(screens),'historicalDeviceCaptures':len(manifest['images']),'qaRecords':len(qa['decisions']),'errors':errors,'limitations':'Specification/formula evidence/file completeness only; no SQL, production API, new visual audit, live deployment or restore drill.'}
(r/'quality/final-handoff-check.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
raise SystemExit(1 if errors else 0)
