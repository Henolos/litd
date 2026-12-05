import unittest
from region import generate_region
class DiversityTests(unittest.TestCase):
    def test_role_topologies(self):
        shapes=set()
        for i in range(100):
            g=generate_region(str(i),"region-01","dep-01",["q"])
            inv={v:k for k,v in g["roles"].items()}
            edges={tuple(sorted((inv[e["from"]],inv[e["to"]]))) for e in g["graph"]["edges"] if not e.get("require_discoveries")}
            self.assertEqual(len(edges),16)
            shapes.add(tuple(sorted(edges)))
        self.assertGreaterEqual(len(shapes),20)
