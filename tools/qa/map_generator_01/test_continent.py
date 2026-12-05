import unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from world import generate
from geography import enrich
from world_store import initialize,load
class ContinentTests(unittest.TestCase):
    def test_irregular_shapes(self):
        shapes=set()
        irregular=0
        for seed in range(100):
            g=generate(str(seed),16)
            cells={tuple(r["position"]) for r in g["regions"]}
            x0=min(x for x,y in cells);y0=min(y for x,y in cells)
            shapes.add(tuple(sorted((x-x0,y-y0) for x,y in cells)))
            area=(max(x for x,y in cells)-x0+1)*(max(y for x,y in cells)-y0+1)
            irregular+=area>len(cells)
        self.assertGreater(len(shapes),1)
        self.assertGreater(irregular,90)
    def test_full_snapshot(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"world.json"
            original=initialize(p,"A","alpha",16)
            self.assertEqual(original,enrich(generate("alpha",16)))
            self.assertIn("transitions",original)
            with patch("world_store.generate",side_effect=AssertionError("regeneration")),patch("world_store.enrich",side_effect=AssertionError("recomputation")):
                self.assertEqual(load(p,"A"),original)
