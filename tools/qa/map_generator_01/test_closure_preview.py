import unittest,tempfile
from pathlib import Path
from region import DepartureSession
from world import generate
from geography import enrich
from departure_transaction import depart
from expedition_journal import ExpeditionJournal
from regional_preview import render
class ClosurePreviewTests(unittest.TestCase):
    def test_closed_receipt(self):
        w=enrich(generate("seed"));r=w["regions"][0]["id"]
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"dep";s=DepartureSession()
            g=depart(s,p,"A",w,r,"dep-01")
            ExpeditionJournal(Path(str(p)+".journal"),p,"A","dep-01").commit(0,close=True)
            fresh=DepartureSession()
            with self.assertRaisesRegex(ValueError,"closed expedition"):depart(fresh,p,"A",w,r,"dep-01")
            self.assertIsNone(fresh.active)
            svg=render(g)
            self.assertEqual(svg.count('r="10"'),13)
