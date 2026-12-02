import copy
import unittest
from experimental.com_bench_checker import check_trace, compare_replays

def event():
    state = dict(immunities=["gel"], injuries={"fracture":1}, afflictions={}, capacities={"movement":40})
    return dict(id=1,actor="a",kind="affliction",affliction="gel",applied=False,before=copy.deepcopy(state),after=copy.deepcopy(state))

class CheckerTests(unittest.TestCase):
    def rejects(self, events, code):
        self.assertIn(code,[c for _,c in check_trace(events)])
    def test_valid(self):
        self.assertEqual(check_trace([event()]),[])
    def test_empty(self):
        self.rejects([],"MALFORMED_TRACE")
    def test_missing(self):
        e=event(); del e["after"]; self.rejects([e],"MALFORMED_TRACE")
    def test_capacity(self):
        e=event(); e["after"]["capacities"]["movement"]=101; self.rejects([e],"MALFORMED_TRACE")
    def test_immunity(self):
        e=event(); e["applied"]=True; self.rejects([e],"IMMUNITY_BYPASS")
    def test_hidden_immunity(self):
        e=event(); e["after"]["afflictions"]["gel"]=1; self.rejects([e],"IMMUNITY_BYPASS")
    def test_protection_injury(self):
        e=event(); e["kind"]="protection"; e["after"]["injuries"]={}; self.rejects([e],"PROTECTION_CHANGED_INJURY")
    def test_protection_affliction(self):
        e=event(); e["kind"]="protection"; e["before"]["afflictions"]={"poison":1}; self.rejects([e],"PROTECTION_CHANGED_AFFLICTION")
    def test_discontinuity(self):
        a,b=event(),event(); b["id"]=2; b["before"]["injuries"]={}; self.rejects([a,b],"STATE_DISCONTINUITY")
    def test_order(self):
        self.rejects([event(),event()],"EVENT_ORDER")
    def test_cause(self):
        e=event(); e["cause"]=2; self.rejects([e],"INVALID_CAUSE")
    def test_valid_cause(self):
        a,b=event(),event(); b.update(id=2,cause=1); self.assertEqual(check_trace([a,b]),[])
    def test_replay(self):
        a,b=event(),event(); self.assertEqual(compare_replays([a],[b]),[]); b["actor"]="b"; self.assertEqual(compare_replays([a],[b]),["REPLAY_DIVERGENCE"])
    def test_invalid_replay(self):
        self.assertEqual(compare_replays([],[]),["INVALID_REPLAY"])
