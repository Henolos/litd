import unittest,tempfile
from pathlib import Path
from collections import deque
from unittest.mock import patch
from region import generate_region
from dungeon import attach_dungeon
from regional_store import save
from expedition_journal import ExpeditionJournal

def walk(j,g,target):
    s=j.read();start=s["position"];queue=deque([(start,[])])
    seen={start}
    while queue:
        node,path=queue.popleft()
        if node==target:
            for dest in path:
                j.commit(j.read()["revision"],action="move",node=dest)
            return
        for e in g["edges"]:
            if e["from"]==node and set(e)=={"from","to"} and e["to"] not in seen:
                seen.add(e["to"]);queue.append((e["to"],path+[e["to"]]))
    raise AssertionError("no ordinary path")

class DungeonJournalTests(unittest.TestCase):
    def test_reload_and_exits(self):
        for alternate in (False,True):
            for i in range(100):
                r=attach_dungeon(str(i),generate_region(str(i),"region-01","dep-01",[]))
                site=r["roles"]["dungeon"];d=r["dungeons"][site]
                if (len(d["exits"])==2)==alternate:break
            else:self.fail("missing exit variant")
            with tempfile.TemporaryDirectory() as td:
                p=Path(td)/"map";state=Path(td)/"journal";save(p,"A",r);original=p.read_bytes()
                j=ExpeditionJournal(state,p,"A","dep-01")
                with self.assertRaises(ValueError):j.commit(0,action="enter",node=site)
                walk(j,r["graph"],site)
                j.commit(j.read()["revision"],action="enter",node=site)
                walk(j,d["graph"],d["roles"]["altar"])
                j.commit(j.read()["revision"],action="move",node=d["roles"]["secret"])
                before=j.read()
                with patch("dungeon.attach_dungeon",side_effect=AssertionError("regeneration")):
                    j=ExpeditionJournal(state,p,"A","dep-01")
                    self.assertEqual(j.read(),before)
                    with self.assertRaises(ValueError):j.commit(before["revision"],action="exit",node=d["roles"]["secret"])
                    with self.assertRaises(ValueError):j.commit(before["revision"],close=True)
                    j.commit(before["revision"],action="move",node=d["roles"]["altar"])
                    target=d["roles"]["side_exit"] if alternate else d["graph"]["entry_id"]
                    walk(j,d["graph"],target)
                    after=j.commit(j.read()["revision"],action="exit",node=target)
                    self.assertEqual(after["position"],d["exits"][target])
                    self.assertIsNone(after["dungeon"])
                    self.assertIn("dungeon_hidden_route",after["dungeon_progress"][site]["discoveries"])
                    self.assertEqual(ExpeditionJournal(state,p,"A","dep-01").read(),after)
                self.assertEqual(p.read_bytes(),original)
    def test_failed_transition_write(self):
        r=attach_dungeon("seed",generate_region("seed","region-01","dep-01",[]))
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"map";state=Path(td)/"journal";save(p,"A",r)
            j=ExpeditionJournal(state,p,"A","dep-01");site=r["roles"]["dungeon"]
            walk(j,r["graph"],site);before=j.read()
            with patch("expedition_journal.os.replace",side_effect=OSError("disk")):
                with self.assertRaises(OSError):j.commit(before["revision"],action="enter",node=site)
            self.assertEqual(j.read(),before)
