import unittest
from physical_path import expand,mapping
def verify(g,path):
    # Independent conservative check: no reliance on sector mapping.
    if not path or path[0]!=g["entry_id"]:return False
    nodes={n["id"]:n for n in g["nodes"]}
    if any(n not in nodes for n in path):return False
    for a,b in zip(path,path[1:]):
        edges=[e for e in g["edges"] if e["from"]==a and e["to"]==b]
        if not edges or any(set(e)!={"from","to"} for e in edges):return False
    # Node effects or refuge conditions require state replay, not topology alone.
    return all(set(nodes[n])<={"id","exit"} for n in path)
def graph():
    return dict(entry_id="e",objectives=["z"],nodes=[{"id":"e","exit":True},{"id":"a"},{"id":"b"},{"id":"c"},{"id":"z"}],edges=[{"from":a,"to":b} for x,y in [("e","b"),("b","a"),("a","c"),("c","z")] for a,b in [(x,y),(y,x)]])
class Tests(unittest.TestCase):
    def test_expand(self):
        g=graph();p=expand(g,["e","a","z"]);self.assertEqual(p,["e","b","a","c","z"]);self.assertTrue(verify(g,p))
    def test_reverse(self):
        g=graph();self.assertTrue(verify(g,expand(g,["e","a","z","a","e"])))
    def test_wrong_entry(self):
        with self.assertRaises(ValueError):expand(graph(),["a","z"])
    def test_missing_transition(self):
        with self.assertRaises(ValueError):expand(graph(),["e","z"])
    def test_conditional(self):
        g=graph();g["edges"][-2]["require_resources"]={"key":1}
        with self.assertRaises(ValueError):expand(g,["e","a","z"])
    def test_parallel_ambiguity(self):
        g=graph();g["edges"].append({"from":"c","to":"z","require_resources":{"key":1}})
        with self.assertRaises(ValueError):expand(g,["e","a","z"])
    def test_forged_path(self):
        self.assertFalse(verify(graph(),["e","z"]))
    def test_direction(self):
        g=graph();g["edges"].remove({"from":"z","to":"c"})
        self.assertFalse(verify(g,["e","b","a","c","z","c"]))
    def test_node_effect(self):
        g=graph();g["nodes"][-1]["add_resources"]={"coin":1}
        self.assertFalse(verify(g,["e","b","a","c","z"]))
    def test_objective_protected(self):
        g=graph();g["objectives"].append("b");self.assertEqual(mapping(g)["b"],"b")
if __name__=="__main__":unittest.main(verbosity=2)
