"""Attach bounded official-site revenue disclosure review without changing model inputs."""
from pathlib import Path
import csv,gzip,io,json
P=Path(__file__).resolve().parents[1];D=P/'website/data'
def attach(bundle):
 audits=json.loads((D/'growthcurve_revenue_disclosure_audit.json').read_text())
 for tid,a in audits.items():
  f=bundle['forecasts'][tid];f['revenue_disclosure_review']=a
  for r in f['target_history']:r['revenue_status']='NOT_FOUND_IN_REVIEWED_OFFICIAL_PAGES; NOT_A_NONDISCLOSURE_ASSERTION'
 return audits
if __name__=='__main__':
 p=D/'growthcurve_completed.json.gz';b=json.load(gzip.open(p,'rt'));audits=attach(b);p.write_bytes(gzip.compress(json.dumps(b,separators=(',',':')).encode(),mtime=0))
 rows=[]
 for tid,a in audits.items():
  for s in a['findings']:rows.append({'Target ID':tid,'Company':b['forecasts'][tid]['company_name'],'Revenue status':a['annual_revenue_status'],'Review date':a['checked_at'],'Review scope':a['review_scope'],'Reviewed pages':' | '.join(a['pages']),'Source text':s['text'],'Meaning / exclusion':s['interpretation'],'Source URL':s['url'],'Document date':s['document_date'],'Fact period':s['report_period'],'Retrieved at':s['retrieved_at'],'Record JSON':json.dumps(s)})
 buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows);(D/'GrowthCurve_Revenue_Disclosure_Review.csv.gz').write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
