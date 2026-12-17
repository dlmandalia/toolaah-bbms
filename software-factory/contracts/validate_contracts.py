"""Final-Q60 reference-contract regression checks; no SQL/backend execution."""
from pathlib import Path
import json,re
from decimal import Decimal, ROUND_FLOOR
root=Path(__file__).resolve().parent
api=json.loads((root/'openapi.json').read_text(encoding='utf-8'))
sql=(root/'schema.sql').read_text(encoding='utf-8')
schemas=api['components']['schemas']
def walk(v):
    if isinstance(v,dict):
        if '$ref' in v:
            assert v['$ref'].startswith('#/components/schemas/')
            assert v['$ref'].split('/')[-1] in schemas,v['$ref']
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
walk(api)
operations=[op for methods in api['paths'].values() for op in methods.values()]
assert len(operations)==len({op['operationId'] for op in operations})
for path,methods in api['paths'].items():
    for op in methods.values():
        assert set(re.findall(r'\{([^}]+)\}',path))=={p['name'] for p in op['parameters'] if p['in']=='path'}
        if op.get('security') and any('apiKey' in a for a in op['security']):
            assert op['x-api-key-business-access']=='ALL_BUSINESS'
            assert 'x-api-key-scope-rules' not in op
        if op.get('x-operator-admin-required'):
            assert op['security']==[{'operatorSession':[]}]
tables=set(re.findall(r'CREATE TABLE (\w+)',sql))
assert set(re.findall(r'REFERENCES (\w+)\(',sql))<=tables
# References must already be declared: catches a scaffold that could not execute in sequence.
seen=set()
for name,body in re.findall(r'CREATE TABLE (\w+) \((.*?)\n\);',sql,re.S):
    assert set(re.findall(r'REFERENCES (\w+)\(',body)) <= seen|{name},name
    seen.add(name)
assert {'own_company','document_sequence','trade_offset','opening_stock','weight_application','application_setting'}<=tables
assert 'release_approval' not in tables and 'recovery_token' not in tables
assert 'singleton' not in sql and 'password_hash text NOT NULL' in sql
assert "account_kind IN ('ADMIN','DEALER')" in sql
for path in ['/deliveries/{id}/release-approvals','/receipts/{id}/corrections','/weight-applications/{id}/postings','/auth/recovery-requests','/auth/password-resets']:
    assert path not in api['paths'],path
assert 'ReleaseApproval' not in schemas and 'WeightApplication' not in schemas
for path in ['/dealers','/dealers/{id}/password-resets','/settings','/api-keys','/own-companies']:
    for method,op in api['paths'][path].items():
        if path=='/own-companies' and method=='get':continue
        assert op['x-operator-admin-required'],(path,method)
assert api['paths']['/auth/password-changes']['post']['x-operator-admin-required'] is False
assert 'scopes' not in schemas['ApiKeyRequest']['properties']
assert schemas['ApiKey']['properties']['businessAccess']['enum']==['ALL_BUSINESS']
for name in ['BookingInput','Booking','DeliveryInput','DocumentRequest','Document','TradeOffsetInput','OpeningStockInput']:
    assert 'ownCompanyId' in schemas[name]['required'],name
assert 'UNIQUE (own_company_id, kind, financial_year)' in sql
assert 'UNIQUE (own_company_id, document_number)' in sql
assert 'document_number text NOT NULL UNIQUE' not in sql
for field in ['cancelledAt','replacesDocumentId','financialYear','sequenceNumber']:
    assert field in schemas['Document']['properties']
assert 'ETag' in api['paths']['/documents/{id}']['get']['responses']['200']['headers']
phone=schemas['CompanyInput']['properties']['tradeConfirmationPhone']['pattern']
assert 'tradeConfirmationPhone' in schemas['CompanyInput']['required']
assert re.fullmatch(phone,'<INTERNATIONAL_PHONE>') and re.fullmatch(phone,'+1234567')
assert not re.fullmatch(phone,'919876543210') and not re.fullmatch(phone,'+123')
assert 'trade_confirmation_phone text NOT NULL' in sql and 'trade_confirmation_phone text NOT NULL UNIQUE' not in sql
assert schemas['PartyGroupInput']['properties']['customerAllowanceInr']['default']=='100000'
assert schemas['ReleaseReadiness']['properties']['paymentControls']['enum']==['ADVISORY_ONLY']
assert 'approvalId' not in schemas['ReleaseReadiness']['properties']
assert schemas['SettlementInput']['properties']['treatment']['enum']==['NOT_CHOSEN','PRICE_ALL','CARRY_ALL','EXCESS_AUTO']
assert 'pricedKg' not in schemas['SettlementInput']['properties']
assert 'creditUsedKg' in schemas['Settlement']['properties']
assert 'creditEffectSignedKg' in schemas['Settlement']['properties']
assert schemas['Settlement']['properties']['taxHandling']['enum']==['EXTERNAL_TALLY']
assert 'formulaProfileId' not in schemas['CarryPricingInput']['properties']
assert 'taxAmount' not in schemas['CarryPricing']['properties']
assert '/settlements/{id}/pricing-resolutions' in api['paths']
assert 'source_movement_id uuid NOT NULL REFERENCES weight_movement(id)' in sql
assert 'UNIQUE (settlement_id, source_movement_id)' in sql
assert 'evidence_key text NOT NULL UNIQUE' in sql
for name in ['ReceiptRequest','NominalReceiptInput']:
    assert {'confirmationReference','evidenceScopeReference'}<=set(schemas[name]['required'])
assert 'settlementVersions' not in schemas['ReceiptRequest']['required']
assert 'selectionScopes' in schemas['NominalReceiptInput']['properties']
assert 'receipt_item_selection' in tables
assert 'physical_bar(logistics_company_id,metal,received_at,id)' in sql
assert 'allocation_one_active_bar' in sql and 'allocation_one_active_selection' in sql
assert 'OPENING' in schemas['WeightMovement']['properties']['movementType']['enum']
assert schemas['FormulaProfile']['properties']['roundingMode']['enum']==['NEAREST_INR_TIES_TOWARD_ZERO']
assert schemas['Calculation']['properties']['baseRate']['pattern']==r'^-?\d+(\.\d+)?$'
assert 'rawResult' in schemas['Calculation']['required']
assert schemas['Calculation']['properties']['displayPrecisionDigits']['minimum']==90
assert schemas['Settings']['properties']['backupRetentionDays']['const']==7
assert schemas['BackupStatus']['properties']['recoveryCoverage']['enum']==['RECOVERABLE_SAME_SERVER_FAILURE_ONLY']
# Independent reference fixtures specify agreed math, not a claim of production calculation tests.
def nearest_rupee(value):
    x=Decimal(value); magnitude=abs(x); base=magnitude.to_integral_value(rounding=ROUND_FLOOR)
    rounded=base+(1 if magnitude-base>Decimal('0.5') else 0)
    return -rounded if x<0 else rounded
for source,expected in [('1000.49','1000'),('1000.50','1000'),('1000.51','1001'),('-1000.50','-1000'),('-1000.51','-1001')]:
    assert nearest_rupee(source)==Decimal(expected)
for credit,excess,usage,priced,left in [('1','0.5','0.5','0','0.5'),('1','1.5','1','0.5','0')]:
    c,e=Decimal(credit),Decimal(excess);u=min(c,e)
    assert (u,e-u,c-u)==tuple(map(Decimal,[usage,priced,left]))
assert Decimal('80000')-Decimal('30000')+Decimal('0')==Decimal('50000')
print(json.dumps({'tables':len(tables),'schemas':len(schemas),'operations':len(operations),'status':'Final Q1-60 structural and reference-fixture checks passed','limitations':'No SQL execution, backend implementation, browser deployment or recovery drill'},indent=2))
