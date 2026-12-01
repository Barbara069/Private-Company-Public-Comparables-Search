from pathlib import Path
from urllib.parse import urlsplit
import gzip,json,math,unittest
D=Path(__file__).resolve().parents[1]/'website/data'
class CompletedPrivatePipeline(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.b=json.load(gzip.open(D/'growthcurve_completed.json.gz','rt'))
 def test_eight_real_private_profiles_and_source_firewall(self):
  self.assertEqual(len(self.b['profiles']),8)
  for tid,p in self.b['profiles'].items():
   self.assertTrue(p['private_completed']);self.assertEqual(len(p['main_facets']),32)
   base=urlsplit(p['website']).hostname.removeprefix('www.')
   for s in p['sources'].values():
    h=urlsplit(s['url']).hostname.removeprefix('www.')
    self.assertTrue(h==base or h.endswith('.'+base));self.assertEqual(s['source_type'],'OFFICIAL_WEBSITE')
   for e in p['evidence'].values():self.assertIn(e['source_id'],p['sources'])
   f=self.b['forecasts'][tid];self.assertTrue(all(x is None for x in f['allowed_inputs']['available_financials'].values()))
 def test_baskets_sorted_and_sic_explicit(self):
  for tid,rs in self.b['matches'].items():
   self.assertGreaterEqual(len(rs),5);self.assertLessEqual(len(rs),10)
   self.assertEqual([r['Rank'] for r in rs],list(range(1,len(rs)+1)))
   self.assertEqual([r['Ranking Score'] for r in rs],sorted((r['Ranking Score'] for r in rs),reverse=True))
   self.assertEqual(len({r['Canonical Company ID'] for r in rs}),len(rs))
   for r in rs:
    self.assertTrue(r['SIC']['code']=='UNKNOWN' or len(r['SIC']['code'])==4)
    self.assertAlmostEqual(sum(z['weight'] for z in r['Facet Details']),100,places=4)
    self.assertTrue(r['Strongest Match']);self.assertTrue(r['Largest Difference'])
 def test_forecasts_are_company_bound_and_arithmetically_valid(self):
  for tid,f in self.b['forecasts'].items():
   self.assertEqual(tid,f['target_id']);self.assertEqual(f['company_name'],self.b['profiles'][tid]['name'])
   self.assertGreaterEqual(f['financial_peer_count'],2);self.assertGreaterEqual(f['weighted_peer_data_coverage'],.2)
   self.assertAlmostEqual(sum(p['weight'] for p in f['peers']),1)
   selected={r['Canonical Company ID'] for r in self.b['matches'][tid]}
   self.assertTrue(all(p['key'] in selected for p in f['peers']))
   self.assertTrue(all(r['revenue'] is None and r['EBITDA'] is None for r in f['target_history']))
   for path in f['scenarios'].values():
    self.assertEqual([r['year'] for r in path],list(range(2026,2032)));self.assertEqual(path[0]['revenue_index'],100)
    for a,b in zip(path,path[1:]):self.assertAlmostEqual(a['revenue_index']*(1+b['growth']),b['revenue_index'])
   self.assertTrue(all(v is None for k,v in f['actual_valuation'].items() if k!='reason'))
 def test_disclosure_review_is_bounded_and_not_a_financial_input(self):
  for f in self.b['forecasts'].values():
   a=f['revenue_disclosure_review']
   self.assertEqual(a['annual_revenue_status'],'NOT_FOUND_IN_REVIEWED_OFFICIAL_PAGES')
   self.assertIsNone(a['annual_revenue']);self.assertTrue(a['pages'])
   self.assertTrue(all(s['url'] in a['pages'] for s in a['findings']))
   self.assertTrue(all(x is None for x in f['allowed_inputs']['available_financials'].values()))
 def test_known_contamination_does_not_return(self):
  for p in self.b['profiles'].values():
   text=' '.join(e['text'] for e in p['evidence'].values())
   self.assertNotIn('Freecash',text);self.assertNotIn('Transamerica',text);self.assertNotIn('Kartik joined',text)
  self.assertEqual(self.b['profiles']['GC_BRIGHTWAYINSURANCE']['route']['primary_code'],'64')
if __name__=='__main__':unittest.main()
