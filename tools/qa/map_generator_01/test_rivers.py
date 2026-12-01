import unittest
from world import generate
from geography import enrich
class RiverTests(unittest.TestCase):
    def test_rivers(self):
        count=0
        for seed in range(100):
            g=enrich(generate(str(seed),32))
            byid={r["id"]:r for r in g["regions"]}
            edges={frozenset(e) for e in g["connections"]}
            for route in g["rivers"]:
                count+=1
                self.assertGreater(len(route),1)
                self.assertEqual(len(route),len(set(route)))
                self.assertTrue(byid[route[-1]]["coastal"])
                for a,b in zip(route,route[1:]):
                    self.assertIn(frozenset((a,b)),edges)
                    self.assertGreater(byid[a]["elevation"],byid[b]["elevation"])
        self.assertGreater(count,0)
