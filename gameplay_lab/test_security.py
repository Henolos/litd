import unittest,tempfile,os,json
from pathlib import Path
from campaign import execute,sha,runtime,campaign_lock
class Security(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.r=Path(self.t.name);(self.r/'legacy').mkdir();self.p=self.r/'legacy'/'a.py';self.p.write_text('import os,json\njson.dump({"secret":os.getenv("LAB_SECRET"),"n":1},open("out.json","w"))');self.m={'a.py':sha(self.p)};self.s={'id':'test','script':'a.py','dependencies':[],'output':'out.json','timeout':5,'schema':{'type':'object','required':['secret','n'],'properties':{'secret':{'type':'null'},'n':{'type':'integer'}}}}
 def tearDown(self):self.t.cleanup()
 def runone(self):return execute(self.r,[self.s],self.m)[0]
 def test_env(self):
  os.environ['LAB_SECRET']='test-only';self.assertEqual(self.runone()['status'],'completed');os.environ.pop('LAB_SECRET')
 def test_path(self):
  self.s['output']='../out.json';self.assertRaises(ValueError,self.runone)
 def test_runtime(self):self.assertTrue(runtime()[3]);self.assertEqual(len(runtime()[2]),64)
 def test_reports(self):self.runone();self.assertEqual(self.runone()['status'],'reused');self.assertEqual(len(list((self.r/'reports').glob('*.json'))),2)
 def test_lock(self):
  with campaign_lock(self.r):self.assertRaises(FileExistsError,self.runone)
  self.assertEqual(self.runone()['status'],'completed')
 def test_schema(self):self.s['schema']['properties']['n']['type']='string';self.assertEqual(self.runone()['status'],'failed')
 def test_modified(self):self.p.write_text('pass');self.assertEqual(self.runone()['status'],'failed')
if __name__=='__main__':unittest.main()
