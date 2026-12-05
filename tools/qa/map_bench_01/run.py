"""Synthetic benchmark; never modifies the reference validator."""
import argparse, json, sys, time, tracemalloc
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("reference",type=Path)
args=p.parse_args()
sys.path.insert(0,str(args.reference.resolve()))
from secure_validator import analyze
schema=json.loads((args.reference/"graph_v1_5.schema.json").read_text())
cases=json.loads(Path(__file__).with_name("fixtures.json").read_text())["cases"]
rows=[]
for case in cases:
    g=case["graph"]
    start=time.perf_counter()
    r=analyze(g,schema,campaign_id="MAP-BENCH-01")
    elapsed=time.perf_counter()-start
    tracemalloc.start()
    try:
        memory_run=analyze(g,schema,campaign_id="MAP-BENCH-01")
        _,peak=tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    row=dict(id=case["id"],nodes=len(g["nodes"]),edges=len(g["edges"]),expected=case["expected"],status=r.status,reason=r.reason,states=r.explored,seconds=round(elapsed,6),traced_peak_bytes=peak,memory_run_status=memory_run.status)
    rows.append(row)
    print(json.dumps(row),flush=True)
Path("map-bench-results.json").write_text(json.dumps(rows,indent=2)+"\n")
# Preserve raw outcomes; qualify reproduction separately from graph validity.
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
print(json.dumps({"historical_limitations": sorted(observed),
                  "unexpected": unexpected, "reference_graph_validity": "partial"}))
sys.exit(bool(unexpected))
