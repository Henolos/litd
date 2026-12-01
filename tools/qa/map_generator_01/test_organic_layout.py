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

    def test_refinement(self):
        from organic_layout import choose_consolidated,screen_positions,clearance
        for seed in ("alpha","beta","gamma"):
            g=generate_region(seed,"region-01","dep-01",[])["graph"]
            b={n["id"]:"forest" for n in g["nodes"]}
            old=screen_positions(choose(g,b));new=choose_consolidated(g,b)
            self.assertLessEqual(clearance(g,new),clearance(g,old))
            self.assertEqual(set(new),set(old))
