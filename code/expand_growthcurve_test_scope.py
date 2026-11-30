"""Separate add-ons from platforms; never substitute parent text for a target."""
from pathlib import Path
import gzip,json,concurrent.futures
R=Path(__file__).resolve().parents[1];O=R/'outputs/growthcurve_private_pilot_20261129'
collector=R/'code/private_company_pilot/collect_websites.py';scope={'__file__':str(collector)}
exec(collector.read_text().split('records=[];inputs={}')[0],scope)
x=json.load(gzip.open(O/'expanded_inputs.json.gz','rt'))
extra=[('GC_HOTSTATS','HotStats','https://www.hotstats.com/','Duetto'),('GC_FLYRHOSPITALITY','FLYR Hospitality','https://www.flyrhospitality.com/','Duetto'),('GC_GLOBALGREEN','GlobalGreen Insurance','https://www.ggiausa.com/','Brightway Insurance'),('GC_MYCHIPS','MyChips','https://mychips.io/','Mistplay'),('GC_KEMBERTON','Kemberton','https://www.kemberton.net/','Revecore'),('GC_CURA','Cura Revenue Cycle Management','','Revecore'),('GC_MICERATE','MiceRate / OpenSpace','','Duetto'),('GC_CONNECTEDREWARDS','Connected Rewards (acquired business)','','Mistplay')]
records=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for rec in ex.map(lambda j:scope['fetch'](j[0],j[2],j[2]),[z for z in extra if z[2]]):records.append(rec)
for tid,name,url,parent in extra:
 rec=next((z for z in records if z['target_id']==tid),{})
 x[tid]={'target_name':name,'website':url,'website_quotes':rec.get('quotes',[]),'available_financials':{'revenue':None,'ebitda':None,'debt':None},'financial_provenance':{'units':'UNKNOWN','period':'UNKNOWN'},'target_kind':'ACQUIRED_BUSINESS_TEST_CASE','parent_platform':parent,'portfolio_evidence_used_for_matching':False,'scope_warning':'Acquired business, not necessarily independent current company. No parent website text substituted; no independent target website means abstention.'}
for n,v in [('extended_test_inputs.json.gz',x),('addon_website_downloads.json.gz',records)]:
 (O/n).write_bytes(gzip.compress(json.dumps(v).encode(),mtime=0))
print(json.dumps({'test_cases':len(x),'extra_downloads':[(r['target_id'],r['status'],len(r.get('quotes',[]))) for r in records]},indent=2))
