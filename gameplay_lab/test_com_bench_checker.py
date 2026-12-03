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

from experimental.com_bench_checker import check_physical_trace, compare_camps

class PhysicalTests(unittest.TestCase):
    def fixture(self):
        e=event()
        e["kind"]="protection"
        for s in (e["before"],e["after"]):
            s.update(hp=60,anatomical_limits={"movement":40})
        return e
    def rejects(self,e,code):
        self.assertIn(code,[c for _,c in check_physical_trace([e])])
    def test_valid(self):
        self.assertEqual(check_physical_trace([self.fixture()]),[])
    def test_missing_profile(self):
        self.rejects(event(),"MISSING_PHYSICAL_PROFILE")
    def test_hp(self):
        e=self.fixture(); e["after"]["hp"]=100; self.rejects(e,"PROTECTION_CHANGED_HP")
    def test_anatomy(self):
        e=self.fixture(); e["after"]["anatomical_limits"]["movement"]=100; self.rejects(e,"PROTECTION_CHANGED_ANATOMY")
    def test_capacity_ceiling(self):
        e=self.fixture(); e["after"]["capacities"]["movement"]=80; self.rejects(e,"ANATOMICAL_LIMIT_EXCEEDED")
    def test_missing_function(self):
        e=self.fixture(); e["after"]["anatomical_limits"]["vision"]=100; self.rejects(e,"FUNCTION_SET_MISMATCH")
    def test_treatment_ceiling(self):
        e=self.fixture(); e["kind"]="treatment"; e["after"]["capacities"]["movement"]=80; self.rejects(e,"ANATOMICAL_LIMIT_EXCEEDED")
    def test_camp_equal(self):
        a,b=event(),event(); b["actor"]="b"; self.assertEqual(compare_camps([a],[b],{"a":"b"}),[])
    def test_camp_divergence(self):
        a,b=event(),event(); b["actor"]="b"; b["after"]["capacities"]["movement"]=20; self.assertEqual(compare_camps([a],[b],{"a":"b"}),["CAMP_DIVERGENCE"])
    def test_camp_mapping(self):
        self.assertEqual(compare_camps([event()],[event()],{}),["INVALID_ACTOR_MAP"])

from experimental.com_bench_checker import check_damage_fixture, check_control_fixture

class DamageControlTests(unittest.TestCase):
    def damage(self):
        e=event(); e["kind"]="damage"
        for s in (e["before"],e["after"]):
            s.update(hp=60,anatomical_limits={"movement":40})
        e["after"]["hp"]=45
        return e
    def test_damage_preserved(self):
        self.assertEqual(check_damage_fixture([self.damage()],{1:15}),[])
    def test_damage_erased(self):
        e=self.damage(); e["after"]["hp"]=60
        self.assertIn((0,"DAMAGE_MISMATCH"),check_damage_fixture([e],{1:15}))
    def test_damage_floor(self):
        e=self.damage(); e["after"]["hp"]=0
        self.assertEqual(check_damage_fixture([e],{1:100}),[])
    def test_missing_expectation(self):
        self.assertEqual(check_damage_fixture([self.damage()],{2:15}),[(-1,"INVALID_DAMAGE_EXPECTATIONS")])
    def test_control_recovery(self):
        self.assertEqual(check_control_fixture([True,True,False,True],2),[])
    def test_control_streak(self):
        self.assertEqual(check_control_fixture([True,True,True],2),["CONTROL_STREAK_EXCEEDED"])
    def test_control_empty(self):
        self.assertEqual(check_control_fixture([],2),["INVALID_CONTROL_FIXTURE"])

from experimental.com_bench_checker import check_treatment_fixture

class TreatmentTests(unittest.TestCase):
    def fixture(self):
        e=event(); e["kind"]="treatment"
        for s in (e["before"],e["after"]):
            s.update(hp=60,anatomical_limits={"movement":40},control_memory={"count":2})
        e["before"]["afflictions"]={"paralysis":1,"poison":2}
        e["after"]["afflictions"]={"poison":2}
        expected={1:dict(control_memory={"count":2},injuries={"fracture":1},anatomical_limits={"movement":40},hp=60,afflictions={"poison":2})}
        return e,expected
    def test_valid_treatment(self):
        e,x=self.fixture(); self.assertEqual(check_treatment_fixture([e],x),[])
    def test_reset(self):
        e,x=self.fixture(); e["after"]["control_memory"]["count"]=0
        self.assertIn((0,"TREATMENT_MISMATCH_CONTROL_MEMORY"),check_treatment_fixture([e],x))
    def test_unrelated_affliction(self):
        e,x=self.fixture(); e["after"]["afflictions"]={}
        self.assertIn((0,"TREATMENT_MISMATCH_AFFLICTIONS"),check_treatment_fixture([e],x))
    def test_injury(self):
        e,x=self.fixture(); e["after"]["injuries"]={}
        self.assertIn((0,"TREATMENT_MISMATCH_INJURIES"),check_treatment_fixture([e],x))
    def test_missing_memory(self):
        e,x=self.fixture(); del e["after"]["control_memory"]
        self.assertIn((0,"MISSING_CONTROL_MEMORY"),check_treatment_fixture([e],x))
    def test_missing_expectation(self):
        e,x=self.fixture(); self.assertEqual(check_treatment_fixture([e],{}),[(-1,"INCOMPLETE_TREATMENT_EXPECTATIONS")])
