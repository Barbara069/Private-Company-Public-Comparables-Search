"""Assemble eight website-only profiles, reviewed peer baskets and sourced scenarios."""
from pathlib import Path
import sys,csv,gzip,json,datetime,re,hashlib,math,collections
R=Path(__file__).resolve().parents[1];P=R if (R/'website/data/research_catalog.json.gz').exists() else R/'outputs/permitted_rebuild_20261115/repository';D=P/'website/data';O=R/'outputs/growthcurve_complete_20261129'
sys.path.insert(0,str(P/'code'));import build_target_growth_forecasts as forecast
def load(p):return json.load(gzip.open(p,'rt')) if p.suffix=='.gz' else json.loads(p.read_text())
def save(p,v):p.write_bytes(gzip.compress(json.dumps(v,separators=(',',':')).encode(),mtime=0))
F=load(O/'reviewed_features.json.gz');I=load(O/'reviewed_inputs.json.gz');M=load(O/'reviewed_matches.json.gz');sec=load(O/'peer_sec_index.json');catalog=load(D/'research_catalog.json.gz');S=load(D/'public_comp_sic.json.gz')
names={c['name']:c['key'] for c in catalog['companies']};series={};profiles={};forecasts={};source_observations=[]
financial=load(D/'financial_history.json.gz')
for k,rs in financial['companies'].items():
 series[k]=[{'period':r['period'].removeprefix('FY'),'period_end':r['period_end'],'value':r['values']['revenue'],'currency':r['currency'],'source':r['source'],'source_url':r['source_url'],'source_date':r.get('retrieved_at'),'record_locator':'TR.TOTALREVENUE; '+r['period'],'raw_text':str(r['values']['revenue'])} for r in rs if r['values']['revenue']]
concepts=['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','SalesRevenueNet','RevenueFromContractWithCustomerIncludingAssessedTax']
for k,meta in sec.items():
 if meta['status']!='DOWNLOADED_PUBLIC_PEER_ONLY':continue
 facts=load(Path(meta['facts_file']))['facts'].get('us-gaap',{});choices=[]
 for priority,concept in enumerate(concepts):
  byend={}
  for currency,rs in facts.get(concept,{}).get('units',{}).items():
   if currency!='USD':continue
   for r in rs:
    if r.get('form') not in ['10-K','10-K/A','20-F','40-F'] or r.get('filed','9999')>'2026-11-29':continue
    try:days=(datetime.date.fromisoformat(r['end'])-datetime.date.fromisoformat(r['start'])).days
    except Exception:continue
    if not 300<=days<=400 or not '2022'<=r['end'][:4]<='2026' or r['val']<=0:continue
    old=byend.get(r['end'])
    if old is None or r['filed']>old['filed']:byend[r['end']]=r
  if byend:choices.append((len(byend),-priority,concept,byend))
 if choices:
  _,_,concept,rs=max(choices);series[k]=[{'period':r['end'][:4],'period_end':r['end'],'value':r['val'],'currency':'USD','source':'SEC_COMPANYFACTS','source_url':meta['facts_url'],'source_date':r['filed'],'record_locator':f"us-gaap:{concept}; annual start={r['start']}; end={r['end']}; accession={r['accn']}",'raw_text':json.dumps(r),'retrieved_at':meta['retrieved_at']} for r in sorted(rs.values(),key=lambda r:r['end'])]
 if re.fullmatch(r'\d{4}',str(meta.get('sic',''))):S['codes'][k]={'code':str(meta['sic']),'label':meta.get('sic_description',''),'status':'SOURCE_REPORTED_SIC','source':{'url':meta['submissions_url'],'source_type':'SEC','observed_at':meta['retrieved_at'],'record_locator':'sic; sicDescription; exact U.S. listing ticker plus issuer-name identity check'}}
manual=O/'manual_peer_financials.json'
if not manual.exists():manual=D/'growthcurve_peer_manual_financials.json'
for name,rec in load(manual).items():
 k=names[name];series[k]=[{**r,'period':r['period_end'][:4],'currency':rec['currency'],'source':rec['source'],'source_url':rec['source_url'],'source_date':rec['source_date'],'record_locator':rec['record_locator'],'raw_text':rec['raw_text'],'scope_note':rec['scope_note']} for r in rec['observations']]
growth={};refresh=load(D/'research_refresh_20261112.json')
for shard in set(refresh['growth_company_shards'].values()):growth.update(load(D/f'growth/group_{shard}.json.gz'))
for name,rec in load(manual).items():
 if 'disposal' in rec.get('scope_note','').lower():
  growth.setdefault(names[name],{}).setdefault('signals',[]).append({'category':'reported_growth','text':'The sale of Multifonds was completed in Q2-25.','source':{'url':rec['source_url'],'source_type':'PEER_OFFICIAL_IR','document_date':rec['source_date'],'record_locator':'Appendix I, PDF page 5; reported revenue includes Multifonds in previous quarters'}})
prototype=load(D/'private_forecast_prototype.json.gz');guidance={}
for p in prototype['config']['peers']:
 keys={c['key'] for c in catalog['companies'] if any(r.split('.')[0]==p['issuer_id'] for r in c.get('rics',[]))}
 if len(keys)==1:guidance[next(iter(keys))]=p
signal_indices={'GC_TAILORMED':[94,30],'GC_PLANHUB':[2,32],'GC_PUREFACTS':[25,35],'GC_DUETTO':[18,2],'GC_NETCHEX':[24,78],'GC_BRIGHTWAYINSURANCE':[59,43],'GC_MISTPLAY':[88,109]}
raw_path=R/'outputs/growthcurve_private_pilot_20261129/expanded_inputs.json.gz'
if not raw_path.exists():raw_path=D/'growthcurve_test_extended_test_inputs.json.gz'
rawI=load(raw_path)
signals={}
for tid,v in rawI.items():
 qs=[v['website_quotes'][j] for j in signal_indices.get(tid,[])]
 if tid=='GC_REVECORE':qs=[q for q in v['website_quotes'] if q['text'].startswith('Revecore Reports Record Growth') or q['text'].startswith("Revecore's proprietary technology")][:2]
 signals[tid]=[{**q,'signal_id':tid+'_SIGNAL_'+str(j),'classification':'GROWTH_OPPORTUNITY_NOT_QUANTIFIED' if tid in ['GC_BRIGHTWAYINSURANCE','GC_MISTPLAY','GC_TAILORMED'] else 'CONTEXT_ONLY_NO_NUMERIC_EFFECT','base_log_growth_adjustment':0,'numeric_effect_status':'No calibrated causal effect. Product capability/customer value is not target revenue growth.'} for j,q in enumerate(qs)]
forecast.website_signals=lambda target:signals[target['target_id']]
for tid,v in I.items():
 t={k:v[k] for k in ['target_name','website','available_financials','financial_provenance','website_quotes']};t['target_id']=tid
 f=forecast.build_target(t,M[tid],series,guidance,growth,None)
 f['source_snapshot']='Peer SEC facts retrieved 2026-11-29, filed by 2026-11-29; retained LSEG/IR snapshots individually dated. Not all peers have a usable financial series.'
 f['allowed_inputs']['allowed_source_types']=['OFFICIAL_WEBSITE'];f['allowed_inputs']['excluded'].append('ALL_TARGET_FINANCIALS');f['target_history']=[{'year':y,'revenue':None,'EBITDA':None,'debt':None,'status':'UNKNOWN_PRIVATE_FINANCIAL_NOT_SUPPLIED'} for y in range(2022,2027)]
 if f.get('assumptions'):f['assumptions']['target_financial_baseline']='No target financials supplied. 2026=100 is hypothetical normalization, not a dated financial observation.'
 f['actual_valuation']={'EV':None,'EBITDA':None,'EV_EBITDA':None,'reason':'Private revenue, EBITDA, debt and cash unknown; no absolute valuation inferred.'}
 for peer in f.get('peers',[]):
  peer['selection_status']='ECONOMIC_ROLE_REVIEWED; FACET_SCORE_UNCALIBRATED'
  for obs in series.get(peer['key'],[]):source_observations.append({'public_peer_id':peer['key'],'public_peer_name':peer['name'],**obs})
 forecasts[tid]=f
 p={'key':tid,'id':tid,'name':v['target_name'],'rics':[],'is_private_pilot':True,'is_original_target':False,'comparison_target_id':None,'main_facets':[],'industry_facets':[],'business_segments':[],'sources':{},'evidence':{},'industry_modules':[],'private_completed':True,'general_evidence_updated_at':'2026-11-29','route':F[tid]['routing'],'website':v['website']}
 def field(z,industry=False):
  eids=[]
  for q in z.get('evidence',[]):
   sid=hashlib.sha256(q['url'].encode()).hexdigest()[:14];eid=hashlib.sha256((q['url']+q['text']).encode()).hexdigest()[:18]
   p['sources'][sid]={**q,'document_type':'Company operating website; publication date not disclosed'};p['sources'][sid].pop('text',None);p['evidence'][eid]={'source_id':sid,'text':q['text']};eids.append(eid)
  return {'name':z['facet'],'standard_id':z.get('standard_id'),'evidence_ids':eids,'other_evidence_ids':[],'status':z['status'],'cross_validation':{'source_types':['OFFICIAL_WEBSITE'],'status':'OWN_SITE_ATTRIBUTION_REVIEW; NOT_INDEPENDENT_CORROBORATION'}}
 for q in signals[tid]:
  sid=hashlib.sha256(q['url'].encode()).hexdigest()[:14];p['sources'][sid]={k:v for k,v in q.items() if k!='text'}
 p['main_facets']=[field(z) for z in F[tid]['general'].values()]
 specs=next(m for m in load(P/'code/scoring_policy_v3.json')['industry_modules'] if m['code']==p['route']['primary_code'])['fields'];known={z['standard_id']:z for z in F[tid]['industry']};display_ind=[]
 for spec in specs:
  if spec.get('conditional_extension') and spec['id'].split('-')[-1] not in (['17'] if tid=='GC_MISTPLAY' else ['09']):continue
  z=known.get(spec['id'],{'facet':spec['name'],'standard_id':spec['id'],'text':'','evidence':[],'status':'UNKNOWN_NOT_DISCLOSED_ON_REVIEWED_WEBSITE'})
  delivery=F[tid]['general'].get('Delivery Model',{})
  if spec['id']=='I73-08' and re.search(r'cloud|SaaS|on.premise|host',delivery.get('text',''),re.I):z={**z,'text':delivery['text'],'evidence':delivery['evidence'],'status':'REVIEWED_OWN_BUSINESS_WEBSITE_CLAIM'}
  display_ind.append(z)
 F[tid]['display_industry']=display_ind;p['industry_facets']=[field(z,True) for z in display_ind];p['main_filled']=sum(bool(z['evidence_ids']) for z in p['main_facets']);p['industry_filled']=sum(bool(z['evidence_ids']) for z in p['industry_facets'])
 p['business_description']={'text':F[tid]['general']['Core Business Activity']['text'],'source_id':hashlib.sha256(F[tid]['general']['Core Business Activity']['evidence'][0]['url'].encode()).hexdigest()[:14]}
 if tid=='GC_BRIGHTWAYINSURANCE':next(z for z in p['main_facets'] if z['name']=='Company Maturity')['source_difference_notes']=['The detailed company page distinguishes founding in 2003 from franchising in 2008; another FAQ says founded in 2008. Both website wordings remain a scope/date discrepancy; no outside target source was used. Written premium is not company revenue.']
 for r in M[tid]:
  r['SIC']=S['codes'].get(r['Canonical Company ID'],{'code':'UNKNOWN','label':'Not retrieved','status':'UNKNOWN_NOT_RETRIEVED','source':{}})
  scored=[z for z in r['Facet Details'] if z['score'] is not None and z['weight']>0]
  strongest=max(scored,key=lambda z:z['score']);weakest=min(scored,key=lambda z:z['score'])
  shared=sorted(set(re.findall(r'[a-z]{5,}',strongest['target']['text'].lower())) & set(re.findall(r'[a-z]{5,}',strongest['candidate']['text'].lower()))-{'their','there','which','these','those','company','customers','business','services','products'})[:7]
  r['Strongest Match']=f"{strongest['facet']}: {strongest['score']:.1f}/100. Shared wording: {', '.join(shared) if shared else 'semantic resemblance; no exact distinctive phrase established'}."
  focus={'GC_TAILORMED':'medication access / financial navigation','GC_PLANHUB':'commercial-construction bidding marketplace','GC_PUREFACTS':'wealth/asset-manager fee, billing and compensation workflows','GC_DUETTO':'hotel revenue and pricing optimization','GC_NETCHEX':'payroll/HR workflows for hourly employers','GC_REVECORE':'hospital complex-claim and revenue recovery','GC_BRIGHTWAYINSURANCE':'insurance agency / franchise distribution','GC_MISTPLAY':'rewarded mobile-game discovery and advertiser acquisition'}[tid]
  desc=re.split(r'(?<=[.!?])\s+(?=[A-Z])',r['Candidate Description'])[0]
  r['Largest Difference']='Scope judgment: target focuses on '+focus+'; peer disclosure: '+desc[:250]
  r['Weakest Observed Facet']=f"{weakest['facet']}: {weakest['score']:.1f}/100; semantic difference is not verified contradiction."
 if tid=='GC_REVECORE':
  next(z for z in p['main_facets'] if z['name']=='Revenue Model')['source_difference_notes']=['Contingency-based wording is disclosed for the VA claims service. This does not establish the pricing or revenue mix of every Revecore service.']
 if tid=='GC_BRIGHTWAYINSURANCE':
  next(z for z in p['main_facets'] if z['name']=='Revenue Model')['source_difference_notes']=['Website evidence describes franchise fees and agency commission-sharing mechanisms; consolidated corporate revenue mix is not disclosed.']
 profiles[tid]=p
from add_website_growth_factors import enrich
from refine_revenue_disclosure import attach
bundle={'as_of':'2026-11-29','status':'EXECUTED_REVIEWED_DEVELOPMENT_PIPELINE_NOT_VALIDATED_HOLDOUT','profiles':profiles,'matches':M,'forecasts':forecasts,'peer_guidance_sources':prototype['source_observations'],'peer_financial_observations':source_observations,'policy':{'target_source':'OWN_OFFICIAL_WEBSITE_ONLY','private_financials':'UNKNOWN_NOT_FABRICATED','general_weight':60,'industry_weight':40,'ranking_formula':'Observed similarity × (0.5 + 0.5 × min(1, weighted coverage /60))','website_growth_effect':'Base adjustment zero; unquantified signals affect scenario sensitivity only','validation':'Source attribution reviewed; numerical scores and growth model are not calibrated or backtested. This eight-company set was refined after errors, so is development data, not an untouched test.'}}
enrich(bundle);attach(bundle)
save(O/'growthcurve_completed.json.gz',bundle)
save(D/'growthcurve_completed.json.gz',bundle);save(D/'public_comp_sic.json.gz',S)
def csvout(name,rows):
 with (O/name).open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
rows=[];facets=[];paths=[]
for tid,rs in M.items():
 for r in rs:rows.append({'Target':I[tid]['target_name'],'Rank':r['Rank'],'Public comp':r['Candidate Name'],'RIC':r['Candidate RIC'],'SIC':r['SIC']['code'],'SIC source':r['SIC'].get('source',{}).get('url',''),'Ranking score':r['Ranking Score'],'Observed similarity':r['Similarity Percent'],'Coverage percent':r['Evidence Coverage Percent'],'Description':r['Candidate Description'],'Description source':r['Candidate Source URL'],'Strongest match':r['Strongest Match'],'Largest difference':r['Largest Difference'],'Facet scoring JSON':json.dumps(r['Facet Details'])})
 for block,fs in [('GENERAL',list(F[tid]['general'].values())),('INDUSTRY',F[tid]['display_industry'])]:
  for z in fs:facets.append({'Target':I[tid]['target_name'],'Block':block,'Facet':z['facet'],'Text':z['text'],'Status':z['status'],'Sources':' | '.join(dict.fromkeys(q['url'] for q in z['evidence'])),'Evidence JSON':json.dumps(z['evidence'])})
 for scenario,path in forecasts[tid]['scenarios'].items():
  for r in path:paths.append({'Target':I[tid]['target_name'],'Scenario':scenario,**r,'Status':'ILLUSTRATIVE_INDEX_NOT_DOLLAR_FORECAST','Financial source':'Selected public peers only; target own website signals'})
csvout('GrowthCurve_Final_Comps.csv',rows);csvout('GrowthCurve_Final_Facets.csv',facets);csvout('GrowthCurve_Forecast_Scenarios.csv',paths);csvout('GrowthCurve_Peer_Financials.csv',source_observations)
for name in ['GrowthCurve_Final_Comps.csv','GrowthCurve_Final_Facets.csv','GrowthCurve_Forecast_Scenarios.csv','GrowthCurve_Peer_Financials.csv']:
 (D/(name+'.gz')).write_bytes(gzip.compress((O/name).read_bytes(),mtime=0))
print(json.dumps({tid:{'comps':len(M[tid]),'forecast':f['status'],'financial_peers':f['financial_peer_count'],'covered_basket':f['weighted_peer_data_coverage'],'2031_base_index':f['scenarios'].get('base',[{}])[-1].get('revenue_index')} for tid,f in forecasts.items()},indent=2))
