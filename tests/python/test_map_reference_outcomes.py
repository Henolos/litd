from tools.qa.map_bench_01.reference_outcomes import classify

def rows():
    return [dict(id=i, expected="valid", status="indeterminate",
                 memory_run_status="indeterminate", reason="state_budget", states=10001)
            for i in ("region_150_c4", "dungeon_120_c4")]

def test_exact_reproduction():
    observed, errors = classify(rows())
    assert len(observed) == 2 and not errors

def test_unexpected_changes_block():
    for key, value in [("reason", "timeout"), ("states", 10002),
                       ("status", "invalid"), ("memory_run_status", "invalid"),
                       ("id", "unknown"), ("expected", "invalid")]:
        cases = rows()
        cases[0][key] = value
        assert classify(cases)[1], key
    assert classify(rows()[:1])[1]

def test_unrelated_failure_blocks():
    cases = rows()
    cases.append(dict(id="other", expected="valid", status="invalid",
                      memory_run_status="invalid", reason="", states=1))
    assert classify(cases)[1]
