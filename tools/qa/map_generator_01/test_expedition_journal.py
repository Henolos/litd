import unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from region import generate_region
from regional_store import save
from expedition_journal import ExpeditionJournal
class JournalTests(unittest.TestCase):
    def test_restart_close(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"map";j=Path(td)/"state";g=generate_region("seed","region-01","dep-01",["q"])
            save(p,"A",g);before=p.read_bytes()
            a=ExpeditionJournal(j,p,"A","dep-01");node=g["roles"]["tower"]
            a.commit(0,quest="late",node=node)
            b=ExpeditionJournal(j,p,"A","dep-01")
            self.assertEqual(b.read()["late_objectives"],{"late":node})
            with self.assertRaises(ValueError):b.commit(0,close=True)
            b.commit(1,close=True)
            self.assertTrue(ExpeditionJournal(j,p,"A","dep-01").read()["closed"])
            with self.assertRaises(ValueError):b.commit(2,quest="other",node=node)
            self.assertEqual(p.read_bytes(),before)
    def test_failed_replace(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"map";j=Path(td)/"state";g=generate_region("seed","region-01","dep-01",[])
            save(p,"A",g);a=ExpeditionJournal(j,p,"A","dep-01")
            a.commit(0,quest="q",node=g["roles"]["tower"]);before=j.read_bytes()
            with patch("expedition_journal.os.replace",side_effect=OSError("disk")):
                with self.assertRaises(OSError):a.commit(1,close=True)
            self.assertEqual(j.read_bytes(),before);self.assertFalse(a.read()["closed"])
