import json,sys,unittest
from pathlib import Path
from witness_replay import reconstruct
ref=Path(sys.argv.pop(1)).resolve()
sys.path.insert(0,str(ref))
from secure_validator import analyze
schema=json.loads((ref/"graph_v1_5.schema.json").read_text())
def graph():
    return dict(schema_version=5,map_id="witness",expedition_id="witness",region_id="region",entry_id="e",nodes=[{"id":"e","exit":True},{"id":"a"},{"id":"b"},{"id":"z","add_world":["scar"]}],edges=[{"from":"e","to":"b"},{"from":"b","to":"a"},{"from":"a","to":"b"},{"from":"a","to":"z","require_resources":{"key":1},"remove_resources":{"key":1},"reward_id":"door","cost_once":True},{"from":"z","to":"e"},{"from":"b","to":"e"}],objectives=["z"],initial_resources={"key":1})
class Tests(unittest.TestCase):
    def test_snapshot(self):
        g=graph();steps,r=reconstruct(g,["e","a","z","e"])
        self.assertEqual(steps,[0,1,3,4])
        s=r["state"];oracle=analyze(g,schema,campaign_id="A")
        self.assertEqual(oracle.status,"valid")
        self.assertTrue(any(dict(x.resources)==s["resources"] and x.world==s["world"] and x.rewards==s["rewards"] and x.discoveries==s["discoveries"] and x.narrative==s["narrative"] for x in oracle.exits))
    def test_missing_key(self):
        g=graph();g["initial_resources"]={}
        with self.assertRaises(ValueError):reconstruct(g,["e","a","z"])
    def test_parallel(self):
        g=graph();g["edges"].insert(3,{"from":"a","to":"z","require_resources":{"missing":1}})
        steps,r=reconstruct(g,["e","a","z","e"]);self.assertEqual(steps,[0,1,4,5])
    def test_budget(self):
        with self.assertRaises(ValueError):reconstruct(graph(),["e","a","z"],limit=1)
    def test_exact_target(self):
        g=graph();g["edges"].insert(3,{"from":"a","to":"z"})
        _,r=reconstruct(g,["e","a","z","e"])
        target=r["state"].copy();target["resources"]={};target["rewards"]={"door"}
        steps,actual=reconstruct(g,["e","a","z","e"],target=target)
        self.assertEqual(actual["state"],target)
        self.assertIn(4,steps)
    def test_impossible_target(self):
        g=graph()
        with self.assertRaises(ValueError):reconstruct(g,["e","a","z"],target={})
    def test_abandonment_closure(self):
        from expedition_validator import PersistentState
        g=graph();g["abandonable_objectives"]=["z"];g["abandon_closes_expedition"]=True;g["nodes"][0]["allow_abandon"]=True
        r=analyze(g,schema,campaign_id="A")
        self.assertEqual(r.status,"valid")
        self.assertTrue(r.abandoned)
        for snapshot in r.abandoned:
            self.assertEqual(snapshot.campaign_id,"A")
            self.assertIn("witness",snapshot.closures)
            self.assertEqual(analyze(g,schema,snapshot,campaign_id="A").status,"closed")
            self.assertEqual(analyze(g,schema,snapshot,campaign_id="B").status,"invalid_schema")
    def test_replayed_abandonment(self):
        from abandon_replay import abandon
        from expedition_validator import PersistentState
        g=graph();g["abandonable_objectives"]=["z"];g["abandon_closes_expedition"]=True;g["nodes"][0]["allow_abandon"]=True
        oracle=analyze(g,schema,campaign_id="A")
        candidate=PersistentState(**abandon(g,[],campaign_id="A"))
        self.assertIn(candidate,oracle.abandoned)
        with self.assertRaises(ValueError):abandon(g,[],campaign_id="A",prior=candidate)
        with self.assertRaises(ValueError):abandon(g,[],campaign_id="B",prior=candidate)
    def test_abandon_required(self):
        from abandon_replay import abandon
        g=graph();g["nodes"][0]["allow_abandon"]=True
        with self.assertRaises(ValueError):abandon(g,[],campaign_id="A")
if __name__=="__main__":unittest.main(verbosity=2)
