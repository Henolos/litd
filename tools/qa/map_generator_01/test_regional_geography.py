import unittest
from copy import deepcopy
from collections import Counter
from world import generate
from geography import enrich
from regional_geography import generate_from_world
class RegionalGeographyTests(unittest.TestCase):
    def test_world_consistency(self):
        for i in range(100):
            w=enrich(generate(str(i),8));before=deepcopy(w)
            for r in w["regions"]:
                g=generate_from_world(w,r["id"],"dep-01",["q"])
                m=g["geography"];b=m["node_biomes"]
                self.assertEqual(set(b),{n["id"] for n in g["graph"]["nodes"]})
                self.assertTrue(set(b.values())<=set(r["biomes"]))
                self.assertGreaterEqual(len(set(b.values())),2)
                self.assertEqual(Counter(b.values()).most_common(1)[0],(r["dominant_biome"],7))
                self.assertEqual(m["coastal"],r["coastal"])
                self.assertEqual(g,generate_from_world(w,r["id"],"dep-01",["q"]))
            self.assertEqual(w,before)
    def test_unknown_region(self):
        with self.assertRaises(ValueError):generate_from_world(enrich(generate("a")),"missing","dep-01",[])
