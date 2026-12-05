import unittest,json,tempfile
from pathlib import Path
from region import generate_region
from dungeon import attach_dungeon
from regional_store import save,load
from dungeon_references import catalog,element_reference
class ReferenceTests(unittest.TestCase):
    def test_stability_and_scope(self):
        r=attach_dungeon("seed",generate_region("seed","region-01","dep-01",[]))
        c=catalog("A",r);m=next(iter(c));n=next(iter(c[m]))
        self.assertEqual(len(set(c[m].values())),15)
        self.assertEqual(c,catalog("A",json.loads(json.dumps(r))))
        self.assertNotEqual(c,catalog("B",r))
        other=attach_dungeon("seed",generate_region("seed","region-01","dep-02",[]))
        self.assertTrue(set(c[m].values()).isdisjoint(next(iter(catalog("A",other).values())).values()))
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"map";save(p,"A",r)
            self.assertEqual(c,catalog("A",load(p,"A","dep-01")))
        refs={element_reference("A",r,m,n,k,"slot-01") for k in ("mechanism","encounter","reward","resource","objective")}
        self.assertEqual(len(refs),5)
        self.assertNotIn(c[m][n],refs)
        self.assertNotEqual(element_reference("A",r,m,n,"reward","a"),element_reference("A",r,m,n,"reward","b"))
        with self.assertRaises(ValueError):element_reference("A",r,m,"missing","reward","a")
        with self.assertRaises(ValueError):element_reference("A",r,m,n,"reward","")
    def test_no_graph_mutation(self):
        r=attach_dungeon("seed",generate_region("seed","region-01","dep-01",[]))
        before=json.dumps(r,sort_keys=True);catalog("A",r)
        self.assertEqual(before,json.dumps(r,sort_keys=True))
