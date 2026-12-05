import unittest
from world import generate
from geography import enrich
class GeographyTests(unittest.TestCase):
    def test_geography(self):
        for size in range(3,33):
            for seed in range(20):
                base=generate(str(seed),size);g=enrich(base)
                self.assertEqual(g,enrich(base))
                self.assertEqual(g["connections"],base["connections"])
                cells={tuple(r["position"]) for r in g["regions"]}
                for r in g["regions"]:
                    x,y=r["position"]
                    self.assertEqual(r["coastal"],any((x+dx,y+dy) not in cells for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))))
                    self.assertEqual("coast" in r["biomes"],r["coastal"])
                    self.assertTrue(0<=r["elevation"]<=1 and 0<=r["moisture"]<=1)
                    self.assertGreaterEqual(len(set(r["biomes"])),2)
                    self.assertIn(r["dominant_biome"],r["biomes"])
                self.assertEqual(len(g["transitions"]),len(g["connections"]))
                for edge in g["transitions"]:self.assertTrue(edge["shared_biomes"])
                self.assertNotIn("geography_version",base)
