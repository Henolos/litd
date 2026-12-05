"""Diagnostic only: preserve production budgets and reference source."""
import json, sys, time
from pathlib import Path
ref=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(ref))
from secure_validator import analyze
schema=json.loads((ref/"graph_v1_5.schema.json").read_text())
cases=json.loads(Path(__file__).with_name("fixtures.json").read_text())["cases"]
rows=[]
for case in cases:
    if case["id"] not in ("region_150_c4","dungeon_120_c4","region_150_c3","dungeon_120_c3"):
        continue
    for budget in (10000,20000,40000,80000):
        for repeat in range(3):
            start=time.perf_counter()
            r=analyze(case["graph"],schema,campaign_id="MAP-BENCH-02",max_states=budget,max_seconds=5)
            row=dict(id=case["id"],budget=budget,repeat=repeat,status=r.status,reason=r.reason,states=r.explored,seconds=round(time.perf_counter()-start,6))
            rows.append(row)
            print(json.dumps(row),flush=True)
Path("map-bench-sweep.json").write_text(json.dumps(rows,indent=2)+"\n")
# Diagnostic completion is not production acceptance.
if any(r["status"] not in ("valid","indeterminate") for r in rows):
    sys.exit(1)
