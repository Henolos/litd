import unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from world import generate
from geography import enrich
from region import DepartureSession
from regional_store import save,load
class RegionalStoreTests(unittest.TestCase):
    def test_departure_snapshot(self):
        w=enrich(generate("seed"));s=DepartureSession()
        s.accept_at_guild("q1");s.accept_at_guild("q2")
        g=s.depart("seed",w["regions"][0]["id"],"dep-01",world=w)
        self.assertIn("geography",g);self.assertEqual(len(g["labels"]),13)
        self.assertEqual(s.discover_quest("q3"),g)
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"region.json";save(p,"A",g)
            with patch("region.generate_region",side_effect=AssertionError("regeneration")):
                self.assertEqual(load(p,"A","dep-01"),g)
            with self.assertRaises(FileExistsError):save(p,"A",g)
            with self.assertRaises(ValueError):load(p,"B","dep-01")
            with self.assertRaises(ValueError):load(p,"A","dep-02")
    def test_invalid_world(self):
        s=DepartureSession();s.accept_at_guild("q")
        with self.assertRaises(ValueError):s.depart("wrong","region-00","dep-01",world=enrich(generate("seed")))
        self.assertIsNone(s.active);self.assertEqual(s.pending,{"q"})
