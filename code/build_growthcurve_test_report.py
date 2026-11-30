"""Publish frozen website-only private test results and explicit SIC coverage."""
from pathlib import Path
import csv,gzip,json,html,collections
R=Path(__file__).resolve().parents[1]
O=R/'outputs/growthcurve_private_pilot_20261129'
P=R/'outputs/permitted_rebuild_20261115/repository'
def load(p):return json.load(gzip.open(p,'rt')) if p.suffix=='.gz' else json.loads(p.read_text())
def writecsv(name,rows):
 with (O/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
F=load(R/'outputs/permitted_rebuild_20261115/cache/growthcurve_20261129_target_matching_facets.json.gz')
M=load(R/'outputs/permitted_rebuild_20261115/cache/growthcurve_20261129_matches.json.gz')
S=load(O/'sic_lookup.json')
INPUTS=load(O/'extended_test_inputs.json.gz')
# Explicit human semantic review of the actual frozen text; partial values are not approved.
review={
'GC_TAILORMED':('73',{'Primary Services':'SUPPORTED','Core Business Activity':'SUPPORTED','Geography Served':'REJECT: staff geography is not customer geography'}),
'GC_PLANHUB':('73',{'Primary Products':'SUPPORTED','Business Model':'SUPPORTED','Value Chain Position':'REJECT: FAQ questions do not establish position','Supply Chain Complexity':'REJECT: subscription pricing is not supply-chain complexity'}),
'GC_PUREFACTS':('73',{'Customer Type':'REJECT: customer-of-customer attribution','Revenue Model':'REJECT: client billing is not supplier revenue','Geography Served':'REJECT: market benchmark is not served geography'}),
'GC_DUETTO':('73',{'Business Model':'REJECT: executive biography','Geography Served':'REJECT: executive career geography','Delivery Model':'REJECT: executive career history'}),
'GC_NETCHEX':('73',{'Primary Products':'SUPPORTED','Primary Services':'REJECT: Transamerica partner business','Customer Segment':'REJECT: implementation duration is not a buyer segment','Value Chain Position':'REJECT: testimonial does not establish value chain'}),
'GC_REVECORE':('73',{'Product Specialization':'SUPPORTED','Product Differentiation':'SUPPORTED'}),
'GC_BRIGHTWAYINSURANCE':('64',{'Customer Type':'REJECT: testimonial and carrier rules','Geography Served':'REJECT: FAQ about another entity','Company Maturity':'UNRESOLVED: 2003/2008 scope/date discrepancy'}),
'GC_MISTPLAY':('73',{'Primary Products':'REJECT: Freecash competitor mixed with target','Company Maturity':'SUPPORTED'})}
review.update({k:('73',{}) for k in ['GC_HOTSTATS','GC_FLYRHOSPITALITY','GC_MYCHIPS','GC_MICERATE','GC_CONNECTEDREWARDS','GC_KEMBERTON','GC_CURA']})
review['GC_GLOBALGREEN']=('64',{})
review['GC_HOTSTATS']=('73',{'Geography Served':'SUPPORTED','Product Specialization':'SUPPORTED','Business Model':'REJECT: buyer list is not an operating or revenue model'})
review['GC_FLYRHOSPITALITY']=('73',{'Primary Products':'REJECT: customer testimonial about portfolio expansion does not identify products'})
audit=[]
for tid,v in F.items():
 for block,fields in [('GENERAL',list(v['general'].values())),('INDUSTRY',v['industry'])]:
  for z in fields:
   text=z.get('text','');status='UNKNOWN' if not text else review[tid][1].get(z['facet'],'PARTIAL: relevant source text; attribution or facet scope needs refinement')
   if block=='INDUSTRY' and text:status='REJECT: wrong industry module; customer vertical/partner confused with target activity'
   audit.append({'Target ID':tid,'Company':INPUTS[tid]['target_name'],'Block':block,'Facet':z['facet'],'Raw pipeline text':text,'Review':status,'Admitted text':text if status=='SUPPORTED' else '', 'Source URLs':' | '.join(dict.fromkeys(e.get('url','') for e in z.get('evidence',[]))),'Evidence JSON':json.dumps(z.get('evidence',[])), 'Private input policy':'Target official website only; no private financials or PE business descriptions','Target SIC2 hypothesis':review[tid][0],'SIC hypothesis status':'Analyst inference; not source-reported SIC'})
writecsv('GrowthCurve_Facet_Audit.csv',audit)
writecsv('GrowthCurve_Test_Scope.csv',[{'Target ID':k,'Company':v['target_name'],'Type':v['target_kind'],'Parent platform':v.get('parent_platform',''),'Own website':v['website'],'Downloaded passages':len(v['website_quotes']),'Membership evidence only':'https://www.growthcurvecapital.com/portfolio' if k not in review or v['target_kind']=='ACTUAL_PRIVATE_PORTFOLIO_COMPANY' else 'https://www.growthcurvecapital.com/news','Target evidence policy':'Official own-domain website only; parent text not substituted'} for k,v in INPUTS.items()])
def pair(tid,r,i,kind):
 s=S['codes'].get(r['Canonical Company ID'],{});code=s.get('code','UNKNOWN');src=s.get('source',{});hyp=review[tid][0] if tid in review else str(r.get('Target Industry Code Hypothesis') or 'UNKNOWN')
 return {'Dataset':kind,'Target ID':tid,'Target':r.get('Target Name',tid),'Rank':r.get('Rank',i),'Candidate':r['Candidate Name'],'RIC':r['Candidate RIC'],'Canonical Company ID':r['Canonical Company ID'],'SIC4':code,'SIC2':code[:2] if code!='UNKNOWN' else 'UNKNOWN','SIC description':s.get('label',''),'SIC source status':s.get('status','UNKNOWN_NOT_RETRIEVED'),'SIC source URL':src.get('url',''),'SIC source locator':src.get('record_locator',''),'Target SIC2 hypothesis':hyp,'SIC comparison':'UNKNOWN' if code=='UNKNOWN' or hyp=='UNKNOWN' else ('SAME SIC2' if code[:2]==hyp else 'DIFFERENT SIC2'),'Rank score':r.get('Ranking Score'),'Similarity index':r.get('Similarity Percent'),'Coverage percent':r.get('Evidence Coverage Percent'),'Candidate description':r.get('Candidate Description',''),'Candidate source URL':r.get('Candidate Source URL',''),'Decision':'DIAGNOSTIC ONLY: target extraction requires correction' if kind=='GrowthCurve test' else 'PROVISIONAL: SIC metadata does not validate economic fit'}
pilot=[pair(t,r,i,'GrowthCurve test') for t,rs in M.items() for i,r in enumerate(rs,1)]
prod=[];manifest=load(P/'website/data/comparison_rebuild_manifest.json.gz')
for group in sorted(set(manifest['groups'].values())):
 for t,rs in load(P/'website/data'/(group+'.json.gz')).items():prod.extend(pair(t,r,i,'Existing pseudo-private results') for i,r in enumerate(rs,1))
writecsv('GrowthCurve_Public_Comps.csv',pilot);writecsv('All_Public_Comp_SIC.csv',prod+pilot)
counts=collections.Counter(a['Review'].split(':')[0] for a in audit)
summary={'test_date_local':'2026-11-29','portfolio_url':'https://www.growthcurvecapital.com/portfolio','portfolio_scope':'8 platform names plus 8 separately identified acquired-business test cases; not 16 independent current companies','targets':len(F),'platform_targets':8,'addon_or_acquired_business_cases':8,'candidate_pairs':len(pilot),'targets_with_candidates':sum(bool(x) for x in M.values()),'audit_counts':dict(counts),'all_pair_rows':len(prod)+len(pilot),'unique_public_candidates':len(S['universe']),'unique_candidates_with_sic':len(S['codes']),'unknown_sic':len(S['universe'])-len(S['codes']),'financial_inputs':'NONE','verdict':'Pipeline executes but fails unattended semantic extraction and routing; candidate rankings are diagnostic, not approved.'}
(O/'test_summary.json').write_text(json.dumps(summary,indent=2))
esc=lambda x:html.escape(str(x))
def table(rows,cols):return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+esc(c)+'</th>' for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(r.get(c,''))+'</td>' for c in cols)+'</tr>' for r in rows)+'</tbody></table></div>'
body='''<h1>GrowthCurve · Website-only private-company test</h1><p><a href="index.html">Barbara069 / Private Company Comparables Research</a> · Test: 29 November 2026</p><p>Independent test set. Target inputs are exclusively each company’s own website. No target financials, filings, vendor profiles, PE descriptions or hidden SIC are admitted. Public candidates may use permitted public evidence. Portfolio membership is confirmed separately on <a href="https://www.growthcurvecapital.com/portfolio">GrowthCurve’s portfolio page</a>.</p><p class="notice">The live portfolio page enumerates eight platforms. The expanded test also tracks eight acquired businesses: HotStats, FLYR Hospitality, GlobalGreen, MyChips, Kemberton, Cura, MiceRate/OpenSpace and Connected Rewards. They are not counted as eight additional independent current companies. Cases without retrievable own-website evidence abstain; parent or news descriptions are not substituted. Execution succeeded, but semantic attribution and industry routing failed. These are not approved comparable recommendations.</p><h2>How different-SIC comps are handled</h2><p>SIC is a diagnostic, not an eligibility gate or similarity score. Target SIC is a website-based hypothesis, never a hidden target database input. Compare product, paying customer, revenue model, value-chain role and segment activity. Keep a different-SIC candidate only when these economic dimensions align; explain the mismatch. A software vendor serving hospitals is not a hospital; a broker is not an insurer. Never convert TRBC labels into purported SIC.</p><p>Example: Netchex’s inferred software activity (73) can reasonably be compared with Insperity (reported 7363, personnel services), but PEO employment responsibilities differ from software/payroll delivery. Brightway’s inferred agency activity (64) differs materially from Safety Insurance (6331, underwriting); broad insurance vocabulary is insufficient.</p>'''
body+='<h2>Downloads · all rows, including UNKNOWN</h2><p>'+ ' · '.join('<a href="data/'+n+'">'+n+'</a>' for n in ['GrowthCurve_Public_Comps.csv','GrowthCurve_Facet_Audit.csv','All_Public_Comp_SIC.csv.gz'])+'</p><p>'+esc(json.dumps(summary))+'</p>'
for tid,rs in M.items():
 body+='<h2>'+esc(rs[0]['Target Name'] if rs else INPUTS[tid]['target_name'])+'</h2>'
 body+=table([r for r in pilot if r['Target ID']==tid],['Rank','Candidate','RIC','SIC4','SIC description','SIC source status','SIC source URL','SIC comparison','Rank score','Decision']) if rs else '<p>Abstained: insufficient admitted evidence.</p>'
 body+=table([a for a in audit if a['Target ID']==tid and a['Raw pipeline text']],['Block','Facet','Raw pipeline text','Review','Source URLs'])
page='<!doctype html><meta charset="utf-8"><title>GrowthCurve private-company test</title><style>body{font:15px/1.6 Arial;margin:32px;color:#173c42}table{border-collapse:collapse;font-size:13px}td,th{border:1px solid #ccd9dc;padding:9px;min-width:100px;max-width:460px;vertical-align:top;overflow-wrap:anywhere}th{background:#e3eff0}.scroll{overflow:auto}.notice{padding:16px;background:#fff1d5}a{color:#006d80}</style>'+body
for dest in [P/'website',R/'outputs/public_research_website']:
 (dest/'data').mkdir(parents=True,exist_ok=True);(dest/'growthcurve-pilot.html').write_text(page)
 for name in ['GrowthCurve_Public_Comps.csv','GrowthCurve_Facet_Audit.csv','GrowthCurve_Test_Scope.csv']:(dest/'data'/name).write_bytes((O/name).read_bytes())
 (dest/'data/All_Public_Comp_SIC.csv.gz').write_bytes(gzip.compress((O/'All_Public_Comp_SIC.csv').read_bytes(),mtime=0))
 with gzip.open(dest/'data/public_comp_sic.json.gz','wt') as f:json.dump({'codes':S['codes'],'as_of':'2026-11-29'},f)
report='# GrowthCurve website-only private-company test\n\n'+json.dumps(summary,indent=2)+'\n\n## Cross-SIC policy\n\nSIC is diagnostic metadata, never a hard eligibility gate. Use only website-derived target industry hypotheses. Compare products, paying customer, revenue model, value chain and segment activities. Report candidate SIC and source, leave unavailable codes UNKNOWN. Different codes do not automatically imply a bad comp; the same code does not prove fit. Software serving finance or healthcare must not be classified as the customer industry.\n\n## Semantic audit\n\nAll extracted general and industry fields were reviewed. SUPPORTED means the website supports the attributed claim, not independent verification. PARTIAL, REJECT and UNRESOLVED are not approved matching inputs. Raw automatic scores are retained for diagnosis only; no repaired ranking is claimed. Netchex inherited Transamerica text; Duetto inherited executive career text; Brightway routed to underwriting. These failures require entity attribution and routing fixes before production use.\n\n## Files\n\n- website/growthcurve-pilot.html: all target results and populated-facet audits.\n- website/data/GrowthCurve_Facet_Audit.csv: every general facet including unknowns and extracted industry fields.\n- website/data/GrowthCurve_Public_Comps.csv: all 60 diagnostic candidates.\n- website/data/All_Public_Comp_SIC.csv.gz: all existing result pairs plus pilot; source status and UNKNOWN are explicit.\n\nSEC refresh was HTTP-blocked and local LSEG proxy unavailable; retained SEC/workbook metadata coverage is incomplete. Workbook SIC is separately marked unverified. No TRBC-to-SIC fabrication.\n'
(P/'code/GrowthCurve_Private_Company_Test.md').write_text(report)
print(json.dumps(summary,indent=2))
