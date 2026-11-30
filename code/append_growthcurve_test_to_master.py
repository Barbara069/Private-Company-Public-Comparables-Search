"""Append this frozen test once as standard master-CSV records, including raw text."""
from pathlib import Path
import csv,gzip,json,io,shutil
R=Path(__file__).resolve().parents[1];O=R/'outputs/growthcurve_private_pilot_20261129';M=R/'outputs/permitted_rebuild_20261115/Research_Data.csv.gz';marker=O/'master_csv_append.json'
if marker.exists():print('Already appended; no duplicate rows');raise SystemExit
cols=['dataset','company_id','company_name','entity_role','facet','source_url','source_date','text','record_json'];rows=[]
for name in ['downloaded_websites_expanded.json.gz','addon_website_downloads.json.gz']:
 for r in json.load(gzip.open(O/name,'rt')):
  rows.append({'dataset':'GrowthCurve_Website_Downloads_20261129','company_id':r['target_id'],'entity_role':'PRIVATE_TEST','source_url':r.get('url',r.get('requested_url','')),'source_date':r.get('retrieved_at',''),'text':r.get('text',''),'record_json':json.dumps(r)})
for name,dataset in [('GrowthCurve_Facet_Audit.csv','GrowthCurve_Facet_Audit_20261129'),('GrowthCurve_Public_Comps.csv','GrowthCurve_Diagnostic_Comps_20261129'),('GrowthCurve_Test_Scope.csv','GrowthCurve_Test_Scope_20261129'),('All_Public_Comp_SIC.csv','Public_Comp_SIC_20261129')]:
 for r in csv.DictReader((O/name).open()):
  rows.append({'dataset':dataset,'company_id':r.get('Target ID',''),'company_name':r.get('Company',r.get('Target','')),'entity_role':'PRIVATE_TEST' if dataset.startswith('GrowthCurve') else 'PUBLIC_COMP_RESULT','facet':r.get('Facet',''),'source_url':r.get('Source URLs',r.get('SIC source URL','')),'source_date':'2026-11-29','text':r.get('Raw pipeline text',''),'record_json':json.dumps(r)})
with gzip.open(O/'master_csv_addition.csv.gz','wt',newline='') as f:
 csv.DictWriter(f,fieldnames=cols,restval='').writerows(rows)
with M.open('ab') as dest,(O/'master_csv_addition.csv.gz').open('rb') as src:shutil.copyfileobj(src,dest)
marker.write_text(json.dumps({'rows_appended':len(rows),'master_csv':str(M),'note':'Concatenated gzip member; standard gzip readers see one CSV, one header.'},indent=2))
print(marker.read_text())
