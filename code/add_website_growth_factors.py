"""Add explicitly hypothetical website growth-factor alternatives; preserve peer baseline."""
from pathlib import Path
import gzip,json,csv,io
P=Path(__file__).resolve().parents[1];D=P/'website/data'
def enrich(b):
 rows=[]
 for tid,f in b['forecasts'].items():
  # These are deliberately small analyst sensitivity choices, not estimated effects.
  pp=0.5 if tid in ['GC_TAILORMED','GC_MISTPLAY'] else 0.0
  reason={
   'GC_TAILORMED':'Broader relief offering suggests an addressable-service opportunity, but launch date, adoption and incremental target revenue are unknown. +0.5pp is an optional modest opportunity scenario only.',
   'GC_MISTPLAY':'Third-party app distribution offers a potential acquisition channel. Audience reach is not paying demand or target revenue; timing and conversion are unknown. +0.5pp is an optional scenario only.',
   'GC_BRIGHTWAYINSURANCE':'The GlobalGreen acquisition is dated 2025, before the 2026 baseline. Do not count its full acquired revenue again as future organic growth. Premium and policy counts are not agency revenue. Forward adjustment remains zero.',
   'GC_REVECORE':'Record growth in 2025 is historical. Claims automation and client recoveries do not quantify future Revecore revenue. Forward adjustment remains zero.'
  }.get(tid,'Current product capability, customer benefits and pricing describe the business; no incremental dated target growth driver with a revenue bridge is established. Forward adjustment remains zero.')
  signals=f.get('website_signals',[])
  a={'status':'OPTIONAL_ANALYST_SENSITIVITY_NOT_CALIBRATED_FORECAST','suggested_initial_growth_adjustment_pp':pp,'base_forecast_adjustment_pp':0,'half_life_years':2,'rationale':reason,'source_signal_ids':[s['signal_id'] for s in signals],'known_missing':['incremental paid demand','recognition timing','baseline inclusion','target-minus-peer exposure'],'formula':'g_adjusted,h = g_peer,h + (initial_pp/100)*2^(-(h-1)/2); R_h=R_(h-1)*(1+g_adjusted,h). Percentage-point addition, not a revenue-level multiplier.'}
  idx=100.;path=[]
  for r in f.get('scenarios',{}).get('base',[]):
   y=r['year'];delta=0 if y==2026 else pp/100*2**(-(y-2027)/2)
   g=None if y==2026 else r['growth']+delta
   if g is not None:idx*=1+g
   path.append({'year':y,'peer_base_index':r['revenue_index'],'website_adjustment_pp':delta*100,'adjusted_growth':g,'illustrative_adjusted_index':idx})
  a['illustrative_path']=path;f['website_growth_factor']=a
  rows.append({'Target':f['company_name'],'Initial adjustment pp':pp,'Status':a['status'],'Reason':reason,'Source links':' | '.join(s['url'] for s in signals),'Source text':' | '.join(s['text'] for s in signals),'Derivation JSON':json.dumps(a,separators=(',',':'))})
 return rows
if __name__=='__main__':
 path=D/'growthcurve_completed.json.gz';b=json.load(gzip.open(path,'rt'));rows=enrich(b)
 path.write_bytes(gzip.compress(json.dumps(b,separators=(',',':')).encode(),mtime=0))
 s=io.StringIO();w=csv.DictWriter(s,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 (D/'GrowthCurve_Website_Growth_Factors.csv.gz').write_bytes(gzip.compress(s.getvalue().encode(),mtime=0))
