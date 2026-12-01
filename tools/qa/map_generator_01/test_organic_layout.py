import unittest
from copy import deepcopy
from region import generate_region
from organic_layout import choose,metrics
class OrganicTests(unittest.TestCase):
    def test_determinism(self):
        g=generate_region("alpha","region-01","dep-01",[])["graph"];before=deepcopy(g)
        b={n["id"]:"forest" for n in g["nodes"]}
        p=choose(g,b)
        self.assertEqual(p,choose(g,b));self.assertEqual(g,before)
        self.assertEqual(set(p),set(b));self.assertEqual(len(set(p.values())),13)
        self.assertGreaterEqual(metrics(g,p,b)["crossings"],0)
