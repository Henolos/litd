import json,tempfile,unittest,subprocess,sys
from pathlib import Path
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
from world_store import initialize,load
class StoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/"world.json"
    def test_roundtrip(self):
        original=initialize(self.path,"A","seed")
        with patch("world_store.generate",side_effect=AssertionError("regeneration")):
            self.assertEqual(load(self.path,"A"),original)
    def test_restart(self):
        original=initialize(self.path,"A","seed")
        script="import json,sys;from world_store import load;print(json.dumps(load(sys.argv[1],'A')))"
        out=subprocess.check_output([sys.executable,"-c",script,str(self.path)],cwd=Path(__file__).parent)
        self.assertEqual(json.loads(out),original)
    def test_no_overwrite(self):
        original=initialize(self.path,"A","seed");before=self.path.read_bytes()
        with self.assertRaises(FileExistsError):initialize(self.path,"A","other")
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(load(self.path,"A"),original)
    def test_wrong_campaign(self):
        initialize(self.path,"A","seed")
        with self.assertRaises(ValueError):load(self.path,"B")
    def test_corruption(self):
        initialize(self.path,"A","seed")
        data=json.loads(self.path.read_bytes());data["payload"]["world"]["regions"].clear()
        self.path.write_text(json.dumps(data))
        with self.assertRaises(ValueError):load(self.path,"A")
    def test_missing(self):
        with self.assertRaises(FileNotFoundError):load(self.path,"A")
        self.assertFalse(self.path.exists())
    def test_concurrent_initialization(self):
        def attempt(seed):
            try:return initialize(self.path,"A",seed)
            except FileExistsError:return None
        with ThreadPoolExecutor(max_workers=2) as pool:
            results=list(pool.map(attempt,["one","two"]))
        winners=[r for r in results if r is not None]
        self.assertEqual(len(winners),1)
        self.assertEqual(load(self.path,"A"),winners[0])
    def test_failed_publication(self):
        with patch("world_store.os.link",side_effect=OSError("injected")):
            with self.assertRaises(OSError):initialize(self.path,"A","seed")
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.iterdir()),[])
