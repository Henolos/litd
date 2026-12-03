import unittest
from experimental.com_bench_engine import simulate,CANDIDATES
from experimental.com_bench_checker import check_control_fixture

class EngineTests(unittest.TestCase):
    def test_replay(self):
        for c in CANDIDATES:
            self.assertEqual(simulate(c,[["gel"],["paralysis"]],42),simulate(c,[["gel"],["paralysis"]],42))
    def test_shared_draws(self):
        schedule=[["gel","paralysis"]]*5
        rolls=lambda c:[[a["draw"] for a in t["attempts"]] for t in simulate(c,schedule,42)]
        for c in CANDIDATES:
            self.assertEqual(rolls(c),rolls("REF"))
    def test_affliction_identity(self):
        t=simulate("REF",[["gel","paralysis"]],42)[0]
        self.assertEqual(set(t["active"]),{"gel","paralysis"})
    def test_reference_streak(self):
        t=simulate("REF",[["gel"]]*6,42)
        self.assertEqual(check_control_fixture([x["blocked"] for x in t],2),["CONTROL_STREAK_EXCEEDED"])
    def test_temporary_protection(self):
        t=simulate("C",[["gel"]]*6,42)
        self.assertEqual(check_control_fixture([x["blocked"] for x in t],2),[])
    def test_recovery(self):
        for c in CANDIDATES:
            self.assertFalse(simulate(c,[["gel"],[]],42)[-1]["blocked"])
