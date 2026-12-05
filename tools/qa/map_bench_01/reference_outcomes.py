"""Classify exact historical benchmark reproduction, not graph validity."""

def classify(rows):
    known = {"region_150_c4", "dungeon_120_c4"}
    observed = set()
    unexpected = []
    for row in rows:
        if row["status"] == row["expected"] and row["memory_run_status"] == row["expected"]:
            continue
        if (row["id"] in known and row["expected"] == "valid"
                and row["status"] == row["memory_run_status"] == "indeterminate"
                and row["reason"] == "state_budget" and row["states"] == 10001):
            observed.add(row["id"])
        else:
            unexpected.append(row["id"])
    if observed != known:
        unexpected.append("historical_limitation_changed")
    return observed, unexpected
