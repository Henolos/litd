import unittest
from unittest.mock import patch
from registry_adapter import select, run
import tempfile,json
from pathlib import Path

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.m={"a.py":"hash"}
        self.s=dict(id="S",module="M",enabled=True,status="validated",script="a.py",dependencies=[],output="out.json",timeout=10,schema={"type":"object"})
        self.r=dict(version=1,modules=[{"id":"M"}],scenarios=[self.s])
    def test_valid(self): self.assertEqual(len(select(self.r,self.m)),1)
    def test_disabled(self):
        self.s["enabled"]=False
        self.assertEqual(select(self.r,self.m),[])
    def test_historical(self):
        self.s["status"]="known_historical_failure"
        with self.assertRaises(ValueError): select(self.r,self.m)
    def test_experimental(self):
        self.s["status"]="experimental"
        with self.assertRaises(ValueError): select(self.r,self.m)
        self.assertEqual(len(select(self.r,self.m,"experimental")),1)
    def test_duplicate(self):
        self.r["scenarios"].append(self.s.copy())
        with self.assertRaises(ValueError): select(self.r,self.m)
    def test_missing_source(self):
        self.s["dependencies"]=["missing.py"]
        with self.assertRaises(ValueError): select(self.r,self.m)
    def test_timeout(self):
        self.s["timeout"]=0
        with self.assertRaises(ValueError): select(self.r,self.m)
    def test_path(self):
        self.s["output"]="../out.json"
        with self.assertRaises(ValueError): select(self.r,self.m)
    def test_empty_no_execution(self):
        self.s["enabled"]=False
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/"registry").mkdir()
            (p/"registry/modules.json").write_text(json.dumps(self.r))
            (p/"manifest04.json").write_text(json.dumps(self.m))
            with patch("registry_adapter.execute") as e:
                self.assertEqual(run(p)["status"],"no_enabled_scenarios")
                e.assert_not_called()
