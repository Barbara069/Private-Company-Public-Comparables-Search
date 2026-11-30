"""Build a reviewed, website-only development set for the eight platform companies.
Explicit passage selections replace failed subject-attribution heuristics. Unknown
commercial facts stay unknown. This is development/review, not an untouched holdout.
"""
from pathlib import Path
import sys,gzip,json,importlib.util
R=Path(__file__).resolve().parents[1];P=R if (R/'website/data/research_catalog.json.gz').exists() else R/'outputs/permitted_rebuild_20261115/repository';O=R/'outputs/growthcurve_complete_20261129';O.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(P/'code'))
import rebuild_permitted_comparables as engine
source_inputs=R/'outputs/growthcurve_private_pilot_20261129/expanded_inputs.json.gz'
if not source_inputs.exists():source_inputs=P/'website/data/growthcurve_test_extended_test_inputs.json.gz'
inputs=json.load(gzip.open(source_inputs,'rt'))
# Quote indices are frozen against the saved official-website snapshot.
maps={
'GC_TAILORMED':{'Primary Products':[7,8,10],'Primary Services':[9,117],'Core Business Activity':[1,13],'Customer Type':[17,20,26],'Customer Segment':[17,20,23],'End Markets':[17,20,26],'Business Model':[7,9,13],'Value Chain Position':[4,27],'Product Specialization':[30,31,33]},
'GC_PLANHUB':{'Primary Products':[30,36],'Primary Services':[2,47],'Core Business Activity':[30],'Customer Type':[2],'Customer Segment':[2,47],'End Markets':[30],'Business Model':[2,32],'Revenue Model':[32,44],'Value Chain Position':[47],'Product Specialization':[36],'Delivery Model':[36]},
'GC_PUREFACTS':{'Primary Products':[25,27,35],'Primary Services':[33],'Core Business Activity':[12,25],'Customer Type':[1,12],'Customer Segment':[1],'End Markets':[1],'Business Model':[25,35],'Value Chain Position':[27],'Product Specialization':[25,35]},
'GC_DUETTO':{'Primary Products':[2,18,38,62],'Core Business Activity':[2,40],'Customer Type':[20],'Customer Segment':[20],'Customer Size':[20],'End Markets':[20],'Business Model':[2,17],'Delivery Model':[47],'Product Specialization':[38,61],'Value Chain Position':[17]},
'GC_NETCHEX':{'Primary Products':[24,31,62],'Primary Services':[39,113],'Core Business Activity':[77,79],'Customer Type':[77],'Customer Segment':[77,78],'Business Model':[62,77],'Product Specialization':[24,31,44],'Delivery Model':[27,32],'Value Chain Position':[113]},
'GC_REVECORE':{'Primary Products':[9,19],'Core Business Activity':[],'Business Model':[],'Customer Type':[],'Customer Segment':[],'End Markets':[],'Primary Services':[],'Revenue Model':[]},
'GC_BRIGHTWAYINSURANCE':{'Primary Services':[21,28],'Core Business Activity':[28],'Customer Type':[28,43],'Customer Segment':[28,45],'End Markets':[28],'Business Model':[43,75],'Revenue Model':[74,81],'Value Chain Position':[28],'Distribution Channels':[43],'Geography Served':[59],'Product Specialization':[28],'Company Maturity':[43]},
'GC_MISTPLAY':{'Primary Products':[146,151],'Primary Services':[96,98,109],'Core Business Activity':[146],'Customer Type':[146],'Customer Segment':[146],'End Markets':[146],'Business Model':[88,100,146],'Value Chain Position':[109,146],'Geography Served':[115],'Product Specialization':[100],'Delivery Model':[151],'Company Maturity':[89]}}
inputs={k:v for k,v in inputs.items() if k in maps}
# Revecore own-business paragraphs identified by exact prefix; exclude partner roles.
for facet,prefixes in {'Core Business Activity':['Expert-led. Technology and AI-enabled.'],'Business Model':["Revecore\'s dedicated VA teams"],'Revenue Model':["Revecore\'s dedicated VA teams"],'Customer Type':['Expert-led. Technology and AI-enabled.'],'Customer Segment':['Expert-led. Technology and AI-enabled.'],'End Markets':['Expert-led. Technology and AI-enabled.'],'Primary Services':['ReClaim is Revecore']}.items():
 maps['GC_REVECORE'][facet]=[i for i,q in enumerate(inputs['GC_REVECORE']['website_quotes']) if any(q['text'].startswith(p) for p in prefixes)][:2]
filters={
'GC_TAILORMED':r'(?:patient|health|medication|pharma).{0,160}(?:software|platform|technology|access|support)|(?:software|platform).{0,160}(?:patient|medication|pharma)',
'GC_PLANHUB':r'(?:construction|contractor|building).{0,180}(?:software|platform|technology|marketplace)|(?:software|platform).{0,180}(?:construction|contractor)',
'GC_PUREFACTS':r'(?:wealth|asset management|investment management|financial services).{0,180}(?:software|technology|platform|solutions)|(?:software|platform).{0,180}(?:wealth|asset management|investment management)',
'GC_DUETTO':r'(?:hotel|hospitality|travel).{0,180}(?:software|technology|platform|solutions)|(?:software|technology|platform).{0,180}(?:hotel|hospitality)',
'GC_NETCHEX':r'(?:payroll|human capital|human resources|workforce management).{0,100}(?:software|platform|solutions|services)|(?:software|platform|solutions).{0,100}(?:payroll|human capital|human resources|workforce management)',
'GC_REVECORE':r'revenue cycle|medical billing|claims management|claims processing|revenue recovery|healthcare.{0,100}(?:payments|reimbursement)',
'GC_BRIGHTWAYINSURANCE':r'insurance.{0,100}(?:broker|agency|agencies|intermediar|distribution)|(?:broker|agency|agencies|intermediar).{0,100}insurance',
'GC_MISTPLAY':r'rewarded|loyalty|(?:mobile|gaming|game).{0,100}(?:advertising|adtech|user acquisition)|(?:advertising|adtech).{0,100}(?:mobile|gaming|game)'}
out={};clean_inputs={}
for tid,p in inputs.items():
 fs={f['name']:{'facet':f['name'],'text':'','categories':[],'evidence':[],'status':'UNKNOWN_NOT_DISCLOSED_ON_REVIEWED_WEBSITE','fact_verified':False} for f in engine.GENERAL}
 for name,indices in maps[tid].items():
  qs=[p['website_quotes'][i] for i in indices];text=' '.join(q['text'] for q in qs)
  if not qs:continue
  fs[name]={'facet':name,'text':text,'categories':engine.categories(name,text),'evidence':qs,'status':'REVIEWED_OWN_BUSINESS_WEBSITE_CLAIM','fact_verified':False}
 # Remove category false positives: served manufacturer/insurer is not target model.
 if tid in ['GC_TAILORMED','GC_REVECORE']:fs['Business Model']['categories']=[]
 code='64' if tid=='GC_BRIGHTWAYINSURANCE' else '73'
 links={'01':'Product Specialization','02':'Business Model','03':'Charging Unit','04':'Contract Duration','05':'Recurring Revenue Profile','06':'Implementation Complexity','07':'Customer Retention','08':'Delivery Model','09':'Primary Products','17':'Revenue Model'}
 if code=='64':links={'01':'Core Business Activity','02':'Primary Services','03':'Revenue Model','04':'Recurring Revenue Profile','05':'Value Chain Position','06':'Customer Retention'}
 inds=[]
 for spec in engine.INDUSTRY[code]['fields']:
  if not spec.get('importance_points') or spec.get('diagnostic_only'):continue
  suffix=spec['id'].split('-')[-1]
  if code=='73' and spec.get('conditional_extension') and suffix not in (['17'] if tid=='GC_MISTPLAY' else ['09']):continue
  z=fs.get(links.get(suffix,''),{});inds.append({**spec,'standard_id':spec['id'],'module_code':code,'facet':spec['name'],'text':z.get('text',''),'categories':[],'evidence':z.get('evidence',[]),'fact_verified':False,'status':'REVIEWED_OWN_BUSINESS_WEBSITE_CLAIM' if z.get('text') else 'UNKNOWN_NOT_DISCLOSED_ON_REVIEWED_WEBSITE'})
 qs=list({(q['url'],q['text']):q for f in fs.values() for q in f['evidence']}.values())
 clean_inputs[tid]={**p,'website_quotes':qs}
 out[tid]={'general':fs,'industry':inds,'routing':{'primary_code':code,'additional_activity_hypotheses':[],'basis':'Reviewed seller activity from own website; SIC2 hypothesis, not reported target SIC. Customer end-market is separate.'},'candidate_business_filter':filters[tid],'candidate_required_terms':{'GC_PLANHUB':['construction|contractor|building','software|cloud|digital|technology platform'],'GC_PUREFACTS':['wealth|asset management|investment management|financial services|fund administration','software|technology|platform|financial data'],'GC_DUETTO':['hotel|hospitality','software|technology|platform|solutions'],'GC_NETCHEX':['payroll|human capital|human resources|workforce management','software|platform|solutions|services'],'GC_REVECORE':['revenue cycle|medical billing|healthcare payments|revenue recovery|claims management','health|hospital|medical|reimbursement'],'GC_BRIGHTWAYINSURANCE':['insurance','broker|agency|agencies|intermediar|distribution'],'GC_MISTPLAY':['loyalty|rewarded|user.acquisition|mobile|gaming','advertis|marketing|loyalty|rewarded|user.acquisition'],'GC_TAILORMED':['patient|medication|pharmacy|pharmaceutical|healthcare','platform|software|technology|support|access']}.get(tid,[]),'review_note':'Manual passage attribution and fixed economic-role retrieval gate; development set, no holdout accuracy claimed.'}
for name,v in [('reviewed_features.json.gz',out),('reviewed_inputs.json.gz',clean_inputs)]:
 (O/name).write_bytes(gzip.compress(json.dumps(v,separators=(',',':')).encode(),mtime=0))
print(json.dumps({k:{'general_filled':sum(bool(x['text']) for x in v['general'].values()),'industry_filled':sum(bool(x['text']) for x in v['industry']),'route':v['routing']['primary_code']} for k,v in out.items()},indent=2))
