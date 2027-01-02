"""Independent synthetic oracle, no storage adapter imports.
Initial scope: irreversible death, unique rewards, idempotency, revision.
Not a full LITD combat model or independent IV&V.
"""
from copy import deepcopy
import unittest

def expected(events):
    state={"revision":0,"dead":[],"rewards":[],"gold":0}
    seen={}
    for e in events:
        tx=e["id"]
        if tx in seen:
            if seen[tx]!=e:
                raise ValueError("conflicting duplicate")
            continue
        if e["base"]!=state["revision"]:
            raise ValueError("revision mismatch")
        if e["kind"]=="death":
            if e["hero"] in state["dead"]:
                raise ValueError("already dead")
            state["dead"].append(e["hero"])
        elif e["kind"]=="reward":
            if e["reward"] in state["rewards"] or type(e["gold"]) is not int or e["gold"]<0:
                raise ValueError("invalid reward")
            state["rewards"].append(e["reward"])
            state["gold"]+=e["gold"]
        elif e["kind"]=="succession":
            if e["old"] not in state["dead"] or e["new"] in state["dead"] or e["old"]==e["new"]:
                raise ValueError("invalid succession")
            if state.get("protagonist",e["old"])!=e["old"]:
                raise ValueError("wrong predecessor")
            state["protagonist"]=e["new"]
        elif e["kind"]=="transfer":
            owners=state.setdefault("owners",{})
            if owners.get(e["item"])!=e["from"] or e["to"] in state["dead"]:
                raise ValueError("invalid ownership")
            owners[e["item"]]=e["to"]
        elif e["kind"]=="rng":
            results=state.setdefault("results",{})
            if e["key"] in results:
                raise ValueError("reroll")
            results[e["key"]]=deepcopy(e["value"])
        else:
            raise ValueError("unknown event")
        seen[tx]=deepcopy(e)
        state["revision"]+=1
    return state

def verify(events, observed):
    if expected(events)!=observed:
        raise ValueError("state mismatch")

class OracleTests(unittest.TestCase):
    def setUp(self):
        self.events=[{"id":"a","base":0,"kind":"death","hero":"h1"},
                     {"id":"b","base":1,"kind":"reward","reward":"r1","gold":7}]
        self.truth={"revision":2,"dead":["h1"],"rewards":["r1"],"gold":7}
    def test_reference(self):
        verify(self.events,self.truth)
    def test_mutants(self):
        for key,value in [("dead",[]),("gold",14),("revision",1),("rewards",["r1","r1"])]:
            with self.subTest(key=key):
                mutant=deepcopy(self.truth)
                mutant[key]=value
                with self.assertRaises(ValueError):
                    verify(self.events,mutant)
    def test_duplicate(self):
        verify(self.events+[self.events[1]],self.truth)
    def test_conflicting_duplicate(self):
        with self.assertRaises(ValueError):
            expected(self.events+[dict(self.events[1],gold=99)])
    def test_gap(self):
        with self.assertRaises(ValueError):
            expected([dict(self.events[0],base=2)])

    def test_extended(self):
        events=self.events+[
            {"id":"c","base":2,"kind":"succession","old":"h1","new":"h2"},
            {"id":"d","base":3,"kind":"transfer","item":"sword","from":None,"to":"h2"},
            {"id":"e","base":4,"kind":"rng","key":"hit1","value":17}]
        truth=dict(self.truth,revision=5,protagonist="h2",owners={"sword":"h2"},results={"hit1":17})
        verify(events,truth)
        for key,value in [("protagonist","h1"),("owners",{"sword":"h3"}),("results",{"hit1":18})]:
            with self.assertRaises(ValueError):
                verify(events,dict(truth,**{key:value}))
        for bad in [
            {"id":"f","base":5,"kind":"rng","key":"hit1","value":18},
            {"id":"f","base":5,"kind":"transfer","item":"sword","from":None,"to":"h3"},
            {"id":"f","base":5,"kind":"succession","old":"h1","new":"h3"}]:
            with self.assertRaises(ValueError):
                expected(events+[bad])

if __name__=="__main__":
    unittest.main()
