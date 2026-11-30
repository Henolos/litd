"""Experimental source transformations on temporary copies only."""
import json, sys, time, tempfile, shutil, subprocess
from pathlib import Path
ref=Path(sys.argv[1]).resolve()
fixtures=Path(__file__).with_name("fixtures.json").resolve()
worker=r'''
import json, sys, time, tracemalloc
from pathlib import Path
from dataclasses import asdict
from secure_validator import analyze
def canonical(x):
    if isinstance(x,dict): return {k:canonical(v) for k,v in x.items()}
    if isinstance(x,(set,frozenset)): return sorted((canonical(v) for v in x),key=lambda v:json.dumps(v,sort_keys=True))
    if isinstance(x,(tuple,list)): return [canonical(v) for v in x]
    return x
def snapshot(s): return canonical(asdict(s))
schema=json.loads(Path("graph_v1_5.schema.json").read_text())
rows=[]
for c in json.loads(Path(sys.argv[1]).read_text())["cases"]:
    start=time.perf_counter()
    r=analyze(c["graph"],schema,campaign_id="MAP-BENCH-03",max_states=20000)
    elapsed=time.perf_counter()-start
    tracemalloc.start()
    m=analyze(c["graph"],schema,campaign_id="MAP-BENCH-03",max_states=20000)
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    rows.append(dict(id=c["id"],expected=c["expected"],status=r.status,reason=r.reason,states=r.explored,seconds=elapsed,peak=peak,memory_status=m.status,exits=sorted(map(snapshot,r.exits),key=lambda v:json.dumps(v,sort_keys=True)),abandoned=sorted(map(snapshot,r.abandoned),key=lambda v:json.dumps(v,sort_keys=True))))
print(json.dumps(rows))
'''
def replace_once(s,a,b):
    if s.count(a)!=1: raise RuntimeError("reference source mismatch")
    return s.replace(a,b)
def transform(s,mode):
    if mode=="opt01":
        # A reward-only node with no arrival guards or resource cost has
        # idempotent effects once its persistent reward identifier is recorded.
        anchor="    def cost(obj,rewards):"
        s=replace_once(s,anchor,"""    tracked -= {p for p,n in nodes.items() if p not in objectives and n.get('reward_id') and not any(k.startswith(('require_','block_','remove_')) for k in n)}
"""+anchor)
    if mode=="opt02":
        # Exact bitset for visited tracked nodes; no semantic state pruning.
        s=replace_once(s,"    def cost(obj,rewards):","    bits={p:1<<i for i,p in enumerate(sorted(tracked))}\n    objective_mask=sum(bits[p] for p in objectives)\n    required_mask=sum(bits[p] for p in required)\n    def cost(obj,rewards):")
        s=replace_once(s,"if p not in seen:","if not (seen & bits.get(p,0)):")
        s=replace_once(s,"seen|({p} if p in tracked else set())","seen|bits.get(p,0)")
        s=replace_once(s,"prior.rewards,frozenset())","prior.rewards,0)")
        s=replace_once(s,"required<=seen and not objectives<=seen","(seen & required_mask)==required_mask and (seen & objective_mask)!=objective_mask")
        s=replace_once(s,"if objectives<=seen:","if (seen & objective_mask)==objective_mask:")
    return s
all_rows={}
tests={}
for mode in ("reference","opt01","opt02"):
    with tempfile.TemporaryDirectory() as td:
        dest=Path(td)/"oracle"
        shutil.copytree(ref,dest)
        f=dest/"expedition_validator.py"
        f.write_text(transform(f.read_text(),mode))
        t=subprocess.run([sys.executable,"-m","unittest","discover"],cwd=dest,text=True,capture_output=True,timeout=180)
        tests[mode]={"returncode":t.returncode,"log":t.stdout+t.stderr}
        print(mode,tests[mode],flush=True)
        p=subprocess.run([sys.executable,"-c",worker,str(fixtures)],cwd=dest,text=True,capture_output=True,timeout=240,check=True)
        all_rows[mode]=json.loads(p.stdout)
        for row in all_rows[mode]:
            print(mode,json.dumps({k:v for k,v in row.items() if k not in ("exits","abandoned")}),flush=True)
keys=("status","reason","exits","abandoned")
differences=[]
for mode in ("opt01","opt02"):
    for a,b in zip(all_rows["reference"],all_rows[mode],strict=True):
        if a["id"]!=b["id"] or any(a[k]!=b[k] for k in keys):
            differences.append([mode,a["id"]])
report={"tests":tests,"rows":all_rows,"differences":differences}
Path("map-bench-compare.json").write_text(json.dumps(report,indent=2)+"\n")
print("differences",differences,flush=True)
sys.exit(int(bool(differences) or any(t["returncode"] for t in tests.values()) or any(r["status"]!=r["expected"] for rows in all_rows.values() for r in rows)))
