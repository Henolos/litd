"""Independent namespace observation contract; no candidate imports."""
from dataclasses import dataclass
from enum import Enum
from time import monotonic
from queue import Empty
import unittest

SCENARIOS = ("NS-01", "NS-02", "NS-03", "NS-04", "NS-05", "NS-06")
class Verdict(str, Enum):
    PASS = "PASS"
    REFUSED = "REFUSED"
    FAIL = "FAIL"
    NOT_RUN = "NOT_RUN"
    UNSUPPORTED = "UNSUPPORTED"

@dataclass(frozen=True)
class Observation:
    scenario: str
    executed: bool
    supported: bool
    confirmed: tuple[str, ...] | None = None
    recovered: tuple[str, ...] | None = None
    conflicting_writer: bool | None = None
    redirected_publication: bool | None = None
    refused: bool = False

def evaluate(o):
    if o.scenario not in SCENARIOS:
        raise ValueError("unknown scenario")
    if not o.executed:
        return Verdict.NOT_RUN
    if o.conflicting_writer is True or o.redirected_publication is True:
        return Verdict.FAIL
    if not o.supported:
        return Verdict.UNSUPPORTED
    if o.conflicting_writer is not False or o.redirected_publication is not False:
        return Verdict.FAIL
    if o.confirmed is None or o.recovered is None:
        return Verdict.FAIL
    if len(set(o.confirmed)) != len(o.confirmed) or o.recovered != o.confirmed:
        return Verdict.FAIL
    return Verdict.REFUSED if o.refused else Verdict.PASS

def wait_marker(queue, marker, timeout):
    """Absolute deadline, unrelated output cannot extend the wait."""
    deadline = monotonic() + timeout
    while True:
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise TimeoutError(marker)
        try:
            line = queue.get(timeout=remaining)
        except Empty as exc:
            raise TimeoutError(marker) from exc
        if line == marker:
            return

class ContractTests(unittest.TestCase):
    def test_six_scenarios_and_mutants(self):
        from dataclasses import replace
        for scenario in SCENARIOS:
            good = Observation(scenario, True, True, ("a","b"), ("a","b"), False, False)
            self.assertEqual(evaluate(good), Verdict.PASS)
            self.assertEqual(evaluate(replace(good, refused=True)), Verdict.REFUSED)
            self.assertEqual(evaluate(replace(good, executed=False)), Verdict.NOT_RUN)
            self.assertEqual(evaluate(replace(good, supported=False)), Verdict.UNSUPPORTED)
            for change in ({"recovered":("a",)}, {"recovered":("a","b","b")}, {"recovered":("b","a")}, {"conflicting_writer":True}, {"redirected_publication":True}, {"recovered":None}, {"conflicting_writer":None}, {"redirected_publication":None}):
                with self.subTest(scenario=scenario, change=change):
                    self.assertEqual(evaluate(replace(good, **change)), Verdict.FAIL)
    def test_barrier(self):
        from queue import Queue
        q = Queue()
        q.put("noise")
        q.put("READY")
        wait_marker(q, "READY", 1)
        with self.assertRaises(TimeoutError):
            wait_marker(q, "READY", .01)

if __name__ == "__main__":
    unittest.main()
