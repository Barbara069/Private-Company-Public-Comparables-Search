"""Explicit economic-role review after global retrieval, before growth-data availability.
No candidate is promoted for having financials. Preserve numerical order within the
reviewed basket, and retain rejected retrievals for audit. Not holdout validation.
"""
from pathlib import Path
import json,gzip,re
R=Path(__file__).resolve().parents[1];O=R/'outputs/growthcurve_complete_20261129'
M=json.load(gzip.open(R/'outputs/permitted_rebuild_20261115/cache/growthcurve_completed_matches.json.gz'))
policies={
'GC_TAILORMED':('Medication-access / patient-engagement and adjacent healthcare workflow platforms',r'GoodRx|Adheris Health|CareCloud|Phreesia|Global Health|Waystar|NexgenRx|Gpi S.p.A'),
'GC_PLANHUB':('Construction workflow software, preconstruction / procurement platforms',r'Procore|Glodon|ServiceTitan|Renoworks|SoftTech Engineers|Nemetschek|SmartCraft|Felix Group|Bentley Systems'),
'GC_PUREFACTS':('Wealth / financial-institution software and investment-data workflow platforms',r'Morningstar|Bravura|HUB24|PROFILE SYSTEMS|Iress|Temenos'),
'GC_DUETTO':('Hotel/hospitality revenue, reservation or operating software; exclude hotel operators and generic travel agencies',r'RateGain|FNP Technologies|Sabre|Tripla|Agilysys'),
'GC_NETCHEX':('Payroll/HCM software or explicitly marked adjacent employer-services operating models',r'TriNet|Reckon|Michpal|Administer|AutoCount|Paycom|Sage Group|Insperity|Paylocity|Zalaris'),
'GC_REVECORE':('Healthcare revenue-cycle/reimbursement or explicitly adjacent claims-administration workflows',r'Waystar|CareCloud|WELL Health|Kovo|Sagility|CorVel'),
'GC_BRIGHTWAYINSURANCE':('Insurance intermediaries and distribution platforms; exclude carriers and banks',r'Goosehead|Ryan Specialty|TWFG|Baldwin Insurance|ASN Broker|Steadfast|Shouhui|Zhibao|AUB Group'),
'GC_MISTPLAY':('Rewarded/loyalty technology, mobile acquisition or adjacent adtech platforms',r'Phunware|Novus Loyalty|Capillary|PLAYSTUDIOS|Vox Valor|Zoomd|Viant|Digital Turbine')}
out={};audit=[]
for tid,rs in M.items():
 desc,pat=policies[tid];keep=[]
 for r in rs:
  ok=bool(re.search(pat,r['Candidate Name'],re.I))
  audit.append({'target_id':tid,'candidate':r['Candidate Name'],'canonical_id':r['Canonical Company ID'],'raw_rank':r['Rank'],'decision':'RETAIN_ROLE_REVIEWED' if ok else 'EXCLUDE_FROM_REVIEWED_BASKET','basis':desc,'description':r['Candidate Description'],'source_url':r['Candidate Source URL']})
  if ok:
   r['Raw Retrieval Rank']=r['Rank'];r['Review Basis']=desc;r['Status']='ROLE_REVIEWED_PROVISIONAL_FACET_SCORE';r['Final Ranking Eligible']=False;keep.append(r)
 for rank,r in enumerate(keep,1):r['Rank']=r['Candidate Order']=rank
 out[tid]=keep
(O/'reviewed_matches.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0));(O/'candidate_role_review.json').write_text(json.dumps(audit))
print({t:len(rs) for t,rs in out.items()})
