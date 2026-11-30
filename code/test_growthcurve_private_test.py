"""Check the private-test input firewall and complete, explicitly uncertain SIC export."""
from pathlib import Path
from urllib.parse import urlsplit
import csv,gzip,json,unittest
D=Path(__file__).resolve().parents[1]/'website/data'
def read(n):return json.load(gzip.open(D/n,'rt'))
class PrivateTest(unittest.TestCase):
 def test_target_inputs_are_own_website_only(self):
  data=read('growthcurve_test_extended_test_inputs.json.gz');self.assertEqual(len(data),16)
  for tid,v in data.items():
   self.assertTrue(all(z is None for z in v['available_financials'].values()))
   host=(urlsplit(v['website']).hostname or '').removeprefix('www.')
   for q in v['website_quotes']:
    qhost=(urlsplit(q['url']).hostname or '').removeprefix('www.')
    self.assertEqual(q['source_type'],'OFFICIAL_WEBSITE')
    self.assertTrue(qhost==host or qhost.endswith('.'+host),(tid,q['url']))
 def test_uncertain_text_is_not_admitted(self):
  with (D/'GrowthCurve_Facet_Audit.csv').open() as f:rows=list(csv.DictReader(f))
  self.assertEqual(sum(r['Block']=='GENERAL' for r in rows),16*32)
  for r in rows:
   if r['Review']!='SUPPORTED':self.assertFalse(r['Admitted text'])
 def test_every_result_has_sic_or_explicit_unknown(self):
  with gzip.open(D/'All_Public_Comp_SIC.csv.gz','rt') as f:rows=list(csv.DictReader(f))
  self.assertEqual(len(rows),2867)
  self.assertEqual(sum(r['Dataset']=='GrowthCurve test' for r in rows),60)
  for r in rows:
   self.assertTrue(r['SIC4']=='UNKNOWN' or (len(r['SIC4'])==4 and r['SIC4'].isdigit()))
   self.assertTrue(r['SIC source status'])
   if r['Dataset']=='GrowthCurve test':self.assertIn('DIAGNOSTIC ONLY',r['Decision'])
if __name__=='__main__':unittest.main()
