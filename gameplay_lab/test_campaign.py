import unittest,tempfile,json
from pathlib import Path
from campaign import execute,sha
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.r=Path(self.tmp.name);(self.r/'legacy').mkdir();self.p=self.r/'legacy'/'a.py';self.p.write_text('import json\njson.dump({"ok":True},open("out.json","w"))');self.m={'a.py':sha(self.p)};self.s=dict(id='a',script='a.py',dependencies=[],output='out.json',schema={'type':'object','required':['ok']},timeout=3)
 def tearDown(self):self.tmp.cleanup()
 def runone(self):return execute(self.r,[self.s],self.m)[0]
 def test_single(self):self.assertEqual(self.runone()['status'],'completed')
 def test_multi(self):self.assertEqual(len(execute(self.r,[self.s,dict(self.s,id='b')],self.m)),2)
 def test_resume(self):self.runone();self.assertEqual(self.runone()['status'],'reused')
 def test_preserve(self):self.runone();self.runone();self.assertEqual(len(list((self.r/'runs').glob('*/state.json'))),2)
 def test_modified(self):self.p.write_text('pass');self.assertEqual(self.runone()['status'],'failed')
 def test_missing(self):self.s['dependencies']=['missing.py'];self.assertEqual(self.runone()['status'],'failed')
 def test_invalid(self):self.s['schema']['required']=['absent'];self.assertEqual(self.runone()['status'],'failed')
 def test_failure(self):self.p.write_text('raise RuntimeError()');self.m['a.py']=sha(self.p);self.assertEqual(self.runone()['status'],'failed');self.assertTrue(list((self.r/'runs').glob('*/stderr'))[0].read_text())
 def test_original(self):h=sha(self.p);self.runone();self.assertEqual(sha(self.p),h)
 def test_timeout(self):self.p.write_text('import time;time.sleep(2)');self.m['a.py']=sha(self.p);self.s['timeout']=.1;self.assertEqual(self.runone()['status'],'timeout')
 def test_report(self):self.runone();self.assertEqual(json.loads(next((self.r/'reports').glob('*.json')).read_text())[0]['status'],'completed')
 def test_corrupt_output(self):self.runone();next((self.r/'runs').glob('*/work/out.json')).write_text('{}');self.assertEqual(self.runone()['status'],'completed')
