"""Synthetic benchmark; never modifies the reference validator."""
import argparse, json, sys, time, tracemalloc
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("reference",type=Path)
p.add_argument("--max-states",type=int,default=20000,choices=(10000,20000),help="Explicit benchmark budget; 10000 remains available for baseline diagnostics.")
args=p.parse_args()
sys.path.insert(0,str(args.reference.resolve()))
from secure_validator import analyze
schema=json.loads((args.reference/"graph_v1_5.schema.json").read_text())
cases=json.loads(Path(__file__).with_name("fixtures.json").read_text())["cases"]
rows=[]
for case in cases:
    g=case["graph"]
    start=time.perf_counter()
    r=analyze(g,schema,campaign_id="MAP-BENCH-01",max_states=args.max_states)
    elapsed=time.perf_counter()-start
    tracemalloc.start()
    try:
        memory_run=analyze(g,schema,campaign_id="MAP-BENCH-01",max_states=args.max_states)
        _,peak=tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    row=dict(budget=args.max_states,id=case["id"],nodes=len(g["nodes"]),edges=len(g["edges"]),expected=case["expected"],status=r.status,reason=r.reason,states=r.explored,seconds=round(elapsed,6),traced_peak_bytes=peak,memory_run_status=memory_run.status)
    rows.append(row)
    print(json.dumps(row),flush=True)
Path("map-bench-results.json").write_text(json.dumps(rows,indent=2)+"\n")
# Indeterminate is a measured limitation, not a pass.
sys.exit(1 if any(r["status"]!=r["expected"] for r in rows) else 0)
