import json
import tempfile
import unittest
from pathlib import Path
from campaign import execute, sha
from registry_adapter import run

class ExperimentalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for kind in ("legacy", "experimental", "registry"):
            (self.root / kind).mkdir()
        self.manifests = {}
        for kind in ("legacy", "experimental"):
            p = self.root / kind / "a.py"
            p.write_text("import json\nwith open('out.json','w') as f: json.dump({'kind': %r},f)\n" % kind)
            self.manifests[kind] = {"a.py": sha(p)}
        self.spec = dict(id="S", script="a.py", dependencies=[], output="out.json", timeout=5, schema={"type":"object","required":["kind"]})

    def execute_kind(self, kind):
        return execute(self.root, [self.spec], self.manifests[kind], source_kind=kind)[0]

    def test_separate_outputs(self):
        for kind in ("legacy", "experimental"):
            r = self.execute_kind(kind)
            self.assertEqual(r["status"], "completed")
            p = self.root / "runs" / r["id"] / "work" / "out.json"
            self.assertEqual(json.loads(p.read_text())["kind"], kind)

    def test_cache_separation_identical_sources(self):
        p = self.root / "experimental/a.py"
        p.write_bytes((self.root / "legacy/a.py").read_bytes())
        self.manifests["experimental"] = self.manifests["legacy"].copy()
        a = self.execute_kind("legacy")
        b = self.execute_kind("experimental")
        self.assertEqual((a["status"], b["status"]), ("completed", "completed"))
        self.assertNotEqual(a["fingerprint"], b["fingerprint"])
        self.assertEqual(self.execute_kind("experimental")["status"], "reused")

    def test_no_fallback(self):
        (self.root / "experimental/a.py").unlink()
        self.assertEqual(self.execute_kind("experimental")["status"], "failed")
        self.assertEqual(self.execute_kind("legacy")["status"], "completed")

    def test_unknown_kind(self):
        with self.assertRaises(ValueError):
            self.execute_kind_invalid()

    def execute_kind_invalid(self):
        return execute(self.root, [self.spec], self.manifests["legacy"], source_kind="../legacy")

    def test_registry_experimental(self):
        spec = dict(self.spec, module="M", enabled=True, status="experimental")
        (self.root / "registry/modules.json").write_text(json.dumps(dict(version=1,modules=[{"id":"M"}],scenarios=[spec])))
        (self.root / "manifest_experimental.json").write_text(json.dumps(self.manifests["experimental"]))
        self.assertEqual(run(self.root, "experimental")["status"], "completed")

    def test_modified_experimental(self):
        (self.root / "experimental/a.py").write_text("pass")
        self.assertEqual(self.execute_kind("experimental")["status"], "failed")
        self.assertEqual(self.execute_kind("legacy")["status"], "completed")
