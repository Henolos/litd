import unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from region import DepartureSession,generate_region
from dungeon import attach_dungeon,enter_dungeon,exit_dungeon
from departure_transaction import depart,assign_discovered
from world import generate
from geography import enrich
class DungeonTests(unittest.TestCase):
    def test_corpus(self):
        topologies=set()
        for i in range(100):
            r=generate_region(str(i),"region-01","dep-"+str(i),[])
            a=attach_dungeon(str(i),r)
            self.assertEqual(a,attach_dungeon(str(i),r))
            self.assertEqual(a["graph"],r["graph"])
            d=enter_dungeon(a,r["roles"]["dungeon"])
            g=d["graph"]
            self.assertEqual(len(g["nodes"]),15)
            self.assertEqual(len(g["edges"]),40)
            inverse={v:k for k,v in d["roles"].items()}
            topologies.add(tuple(sorted((inverse[e["from"]],inverse[e["to"]]) for e in g["edges"])))
        self.assertGreaterEqual(len(topologies),20)
    def test_entry_exit(self):
        s=DepartureSession();r=s.depart("seed","region-01","dep-01")
        site=r["roles"]["dungeon"]
        with patch("dungeon.attach_dungeon",side_effect=AssertionError("regeneration")):
            d=enter_dungeon(r,site)
            self.assertEqual(exit_dungeon(d,d["graph"]["entry_id"]),site)
            with self.assertRaises(ValueError):exit_dungeon(d,d["roles"]["side_exit"])
            with self.assertRaises(KeyError):enter_dungeon(r,r["roles"]["tower"])
            d["graph"]["nodes"].clear()
            self.assertEqual(len(enter_dungeon(r,site)["graph"]["nodes"]),15)
            self.assertEqual(s.discover_quest("late"),r)
            assign_discovered(s,"late",site)
            self.assertEqual(s.active,r)
    def test_receipt_reload(self):
        w=enrich(generate("seed"));region=w["regions"][0]["id"]
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"dep.json";s=DepartureSession();s.accept_at_guild("q")
            r=depart(s,p,"A",w,region,"dep-01")
            fresh=DepartureSession();fresh.accept_at_guild("q")
            with patch("dungeon.attach_dungeon",side_effect=AssertionError("regeneration")):
                self.assertEqual(depart(fresh,p,"A",w,region,"dep-01"),r)
            self.assertEqual(enter_dungeon(fresh.active,r["roles"]["dungeon"]),enter_dungeon(r,r["roles"]["dungeon"]))
