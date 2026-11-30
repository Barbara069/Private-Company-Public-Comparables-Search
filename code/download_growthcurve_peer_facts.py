"""Download public-peer SEC facts only; private target identities never reach SEC."""
from pathlib import Path
import json,gzip,requests,concurrent.futures,time,re,datetime
R=Path(__file__).resolve().parents[1];O=R/'outputs/growthcurve_complete_20261129';D=O/'sec_peer_facts';D.mkdir(exist_ok=True)
UA={'User-Agent':'CompanyComparablesResearch/1.0 (public financial research)'}
def get(url,path):
 if path.exists():return json.loads(path.read_text())
 r=requests.get(url,headers=UA,timeout=45);r.raise_for_status();path.write_text(r.text);time.sleep(.4);return r.json()
tick=get('https://www.sec.gov/files/company_tickers.json',D/'company_tickers.json');symbols={r['ticker']:r for r in tick.values()}
matches=json.load(gzip.open(O/'reviewed_matches.json.gz'))
peers={r['Canonical Company ID']:r for rs in matches.values() for r in rs};jobs=[];result={}
for key,r in peers.items():
 found={int(symbols[s]['cik_str']) for ric in r['Candidate RIC Aliases'] if re.fullmatch(r'[A-Z0-9/-]+(?:\.(?:O|K|N))?',ric) for s in [ric.split('.')[0].replace('/','-')] if s in symbols}
 if len(found)==1:jobs.append((key,r,next(iter(found))))
def fetch(job):
 key,r,cik=job
 try:
  sub=get(f'https://data.sec.gov/submissions/CIK{cik:010d}.json',D/f'{cik}_submissions.json')
  a=set(re.findall(r'[a-z0-9]+',r['Candidate Name'].lower()))-{'inc','corp','company','holdings','group','limited','ltd','plc','corporation','the','co'}
  b=set(re.findall(r'[a-z0-9]+',sub['name'].lower()))-{'inc','corp','company','holdings','group','limited','ltd','plc','corporation','the','co'}
  if not a.intersection(b):raise ValueError('SEC issuer name does not overlap candidate identity')
  facts=get(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json',D/f'{cik}_companyfacts.json')
  # Exact ticker binding plus issuer name is retained for identity review.
  return key,{'cik':cik,'name':sub['name'],'tickers':sub.get('tickers',[]),'candidate_name':r['Candidate Name'],'sic':sub.get('sic'),'sic_description':sub.get('sicDescription'),'facts_file':str(D/f'{cik}_companyfacts.json'),'facts_url':f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json','submissions_url':f'https://data.sec.gov/submissions/CIK{cik:010d}.json','status':'DOWNLOADED_PUBLIC_PEER_ONLY','retrieved_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 except Exception as e:return key,{'status':'UNAVAILABLE','reason':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for key,v in ex.map(fetch,jobs):result[key]=v;print(v.get('candidate_name',key),v['status'],flush=True)
(O/'peer_sec_index.json').write_text(json.dumps(result,indent=2));print('Public peers downloaded',len(result))
