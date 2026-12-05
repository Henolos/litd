import unittest
from region import generate_region,DepartureSession
class RegionTests(unittest.TestCase):
    def test_graph(self):
        for i in range(100):
            g=generate_region(str(i),"region-01","dep-01",["q1","q2","q3"])
            self.assertEqual(g,generate_region(str(i),"region-01","dep-01",["q3","q2","q1"]))
            graph=g["graph"];ids={n["id"] for n in graph["nodes"]}
            self.assertEqual(len(ids),13)
            self.assertEqual(len(graph["objectives"]),3)
            self.assertTrue(set(graph["objectives"])<=ids)
            secret=g["secret_node"]
            self.assertTrue(all(e.get("require_discoveries")==["hidden_route"] for e in graph["edges"] if secret in (e["from"],e["to"])))
            seen={graph["entry_id"]}
            for _ in ids:
                seen.update(e["to"] for e in graph["edges"] if e["from"] in seen and not e.get("require_discoveries"))
            self.assertEqual(seen,ids-{secret})
    def test_departure(self):
        s=DepartureSession()
        for q in ["q1","q2","q3"]:s.accept_at_guild(q)
        self.assertIsNone(s.active)
        first=s.depart("seed","region-01","dep-01")
        self.assertEqual(len(first["quest_objectives"]),3)
        self.assertEqual(s.discover_quest("q4"),first)
        with self.assertRaises(ValueError):s.depart("seed","region-01","dep-02")
        s.return_to_guild()
        with self.assertRaises(ValueError):s.depart("seed","region-01","dep-01")
        self.assertNotEqual(s.depart("seed","region-01","dep-02"),first)
    def test_capacity(self):
        s=DepartureSession()
        for i in range(4):s.accept_at_guild(str(i))
        with self.assertRaises(ValueError):s.depart("seed","region-01","dep-01")
        self.assertIsNone(s.active)
        self.assertEqual(len(s.pending),4)
