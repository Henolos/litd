import unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from region import DepartureSession
from world import generate
from geography import enrich
from departure_transaction import depart,assign_discovered
class DepartureTransactionTests(unittest.TestCase):
    def test_receipt_retry(self):
        w=enrich(generate("seed"));r=w["regions"][0]["id"]
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"dep.json";s=DepartureSession();s.accept_at_guild("q")
            g=depart(s,p,"A",w,r,"dep-01")
            fresh=DepartureSession();fresh.accept_at_guild("q")
            with patch("departure_transaction.generate_from_world",side_effect=AssertionError("regeneration")):
                self.assertEqual(depart(fresh,p,"A",w,r,"dep-01"),g)
            self.assertEqual(fresh.pending,set())
            other=DepartureSession();other.accept_at_guild("different")
            with self.assertRaises(ValueError):depart(other,p,"A",w,r,"dep-01")
            self.assertEqual(other.pending,{"different"})
    def test_failed_save(self):
        w=enrich(generate("seed"));s=DepartureSession();s.accept_at_guild("q")
        with tempfile.TemporaryDirectory() as td:
            with patch("departure_transaction.save",side_effect=OSError("disk")):
                with self.assertRaises(OSError):depart(s,Path(td)/"dep.json","A",w,w["regions"][0]["id"],"dep-01")
        self.assertIsNone(s.active);self.assertEqual(s.pending,{"q"});self.assertFalse(s.used)
    def test_late_quest(self):
        s=DepartureSession();g=s.depart("seed","region-01","dep-01")
        node=g["roles"]["tower"]
        self.assertEqual(assign_discovered(s,"late",node),{"late":node})
        self.assertEqual(s.active,g)
        with self.assertRaises(ValueError):assign_discovered(s,"late",g["roles"]["secret"])
