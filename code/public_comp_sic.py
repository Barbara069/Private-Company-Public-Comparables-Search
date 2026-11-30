"""Source-reported SIC lookup; never convert TRBC or target routing to a reported SIC."""
from pathlib import Path
from collections import defaultdict
import csv,datetime,difflib,gzip,json,re,hashlib
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'outputs/permitted_rebuild_20261115/repository/website/data';O=ROOT/'outputs/growthcurve_private_pilot_20261129'
def load(p):return json.load(gzip.open(p,'rt')) if p.suffix=='.gz' else json.loads(p.read_text())
def build():
 cat=load(D/'research_catalog.json.gz');aliases=cat['aliases'];lookup={};metadata={};wanted=set()
 manifest=load(D/'comparison_rebuild_manifest.json.gz')
 for g in set(manifest['groups'].values()):
  for rs in load(D/(g+'.json.gz')).values():wanted.update(r['Canonical Company ID'] for r in rs)
 pilot=load(ROOT/'outputs/permitted_rebuild_20261115/cache/growthcurve_20261129_matches.json.gz')
 for rs in pilot.values():wanted.update(r['Canonical Company ID'] for r in rs)
 for file in (D/'classification').glob('*.gz'):
  for key,p in load(file).items():
   if key not in wanted:continue
   metadata[key]={'trbc_label':p.get('primary_industry'),'classification_observations':p.get('classification_observations',[])}
   if p.get('primary_sic'):lookup[key]={**p['primary_sic'],'status':'SOURCE_REPORTED_SIC','source_precedence':'Retained SEC SIC classification; primary issuer code, not segment code'}
 # Instructor/supplied workbook metadata is a separate, explicitly unverified source.
 csv.field_size_limit(100_000_000)
 for row in csv.DictReader(gzip.open(ROOT/'outputs/permitted_rebuild_20261115/Research_Data.csv.gz','rt')):
  if row['dataset']!='Provided_CapIQ_Key_Financials':continue
  v=json.loads(row['record_json']);key=aliases.get(v.get('IQ_COMPANY_ID'));code=str(v.get('sic4','')).strip()
  if key not in wanted or not re.fullmatch(r'\d{4}',code):continue
  obs={'system':'Supplied workbook SIC metadata','code':code,'label':v.get('primary_sic_industry',''),'scope':'Provided issuer-level primary classification; original cell lineage not independently verified','source':{'source_type':'PROVIDED_WORKBOOK_METADATA','url':'','record_locator':row['dataset']+'; IQ_COMPANY_ID='+v['IQ_COMPANY_ID']+'; sic4; source row='+str(v.get('_source_row','UNKNOWN'))},'status':'PROVIDED_SIC_NOT_INDEPENDENTLY_VERIFIED'}
  metadata.setdefault(key,{})['provided_sic_observation']=obs
  if key not in lookup:lookup[key]=obs
 cikmap=defaultdict(set);names={c['key']:c['name'] for c in cat['companies']};rics={c['key']:c.get('rics',[]) for c in cat['companies']}
 for group in sorted({cat['groups'][k] for k in wanted if k in cat['groups']}):
  for key,p in load(D/(group+'.json.gz')).items():
   if key not in wanted:continue
   for s in p.get('sources',{}).values():
    m=re.search(r'/edgar/data/(\d+)/',s.get('url',''))
    if m:cikmap[key].add(int(m[1]))
 for key,cs in cikmap.items():
  if len(cs)!=1 or key in lookup:continue
  cik=next(iter(cs));p=ROOT/f'outputs/global_comps_560/web_evidence/sec/{cik}_submissions.json'
  if not p.exists():continue
  v=load(p);code=str(v.get('sic','')).strip()
  if not re.fullmatch(r'\d{4}',code):continue
  lookup[key]={'system':'SEC SIC','code':code,'label':v.get('sicDescription',''),'scope':'Issuer-level primary SIC; not segment SIC','source':{'source_type':'SEC','url':f'https://data.sec.gov/submissions/CIK{cik:010d}.json','record_locator':'sic; sicDescription; exact CIK in candidate SEC evidence','document_date':'UNKNOWN'},'status':'SOURCE_REPORTED_SIC'}
 out={'as_of':'2026-11-29','codes':lookup,'metadata':metadata,'universe':{k:{'name':names[k],'rics':rics[k],'ciks':sorted(cikmap.get(k,[]))} for k in sorted(wanted)},'policy':'SIC is diagnostic metadata, not a target matching feature or hard eligibility filter. UNKNOWN remains UNKNOWN. LSEG TRBC is not SIC.'}
 (O/'sic_lookup.json').write_text(json.dumps(out));print({'unique_companies':len(wanted),'with_sic':len(lookup),'unknown':len(wanted)-len(lookup)})
if __name__=='__main__':build()
