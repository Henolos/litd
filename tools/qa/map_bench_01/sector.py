"""MAP-BENCH-04: conservative contraction of reversible neutral corridors.
No persistent field is discarded. Original graph remains authoritative.
"""
import json, sys, time
from pathlib import Path
from dataclasses import asdict
from collections import defaultdict
from copy import deepcopy
ref=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(ref))
from secure_validator import analyze
from jsonschema import Draft202012Validator
schema=json.loads((ref/"graph_v1_5.schema.json").read_text())
cases=json.loads(Path(__file__).with_name("fixtures.json").read_text())["cases"]
def dependencies(g):
    out=defaultdict(lambda: {"read":set(),"write":set()})
    for i,obj in enumerate(g["nodes"]+g["edges"]):
        for k,v in obj.items():
            for prefix in ("require_","block_","add_","remove_"):
                if k.startswith(prefix):
                    for name in v:
                        out[k[len(prefix):]+":"+name]["read" if prefix in ("require_","block_") else "write"].add(i)
        if "reward_id" in obj: out["reward:"+obj["reward_id"]]["write"].add(i)
        for k,v in obj.get("refuge",{}).items():
            if k.startswith(("require_","block_")):
                for name in v: out[k.split("_",1)[1]+":"+name]["read"].add(i)
    return {k:{a:sorted(b) for a,b in v.items()} for k,v in out.items()}
def contract(g):
    if not Draft202012Validator(schema).is_valid(g): return deepcopy(g)
    ids={n["id"] for n in g["nodes"]}
    if len(ids)!=len(g["nodes"]) or g["entry_id"] not in ids or any(e["from"] not in ids or e["to"] not in ids for e in g["edges"]): return deepcopy(g)
    protected=set(g["objectives"])|set(g.get("optional_objectives",[]))|{g["entry_id"]}
    neutral={n["id"] for n in g["nodes"] if set(n)=={"id"}}-protected
    parent={p:p for p in neutral}
    def root(p):
        while parent[p]!=p: p=parent[p]
        return p
    pure={(e["from"],e["to"]) for e in g["edges"] if set(e)=={"from","to"}}
    for a,b in sorted(pure):
        if a in neutral and b in neutral and (b,a) in pure:
            x,y=root(a),root(b)
            if x!=y: parent[max(x,y)]=min(x,y)
    mapping={p:root(p) for p in neutral}
    h=deepcopy(g)
    h["nodes"]=[n for n in h["nodes"] if mapping.get(n["id"],n["id"])==n["id"]]
    edges={}
    for e in h["edges"]:
        e["from"]=mapping.get(e["from"],e["from"])
        e["to"]=mapping.get(e["to"],e["to"])
        if e["from"]==e["to"] and set(e)=={"from","to"}: continue
        edges[json.dumps(e,sort_keys=True)]=e
    h["edges"]=list(edges.values())
    return h
def signature(r): return (r.status,r.exits,r.abandoned)
rows=[]
for c in cases:
    g=c["graph"]
    h=contract(g)
    t=time.perf_counter(); a=analyze(g,schema,campaign_id="MAP-BENCH-04",max_states=20000); ta=time.perf_counter()-t
    t=time.perf_counter(); b=analyze(h,schema,campaign_id="MAP-BENCH-04",max_states=20000); tb=time.perf_counter()-t
    limited=analyze(h,schema,campaign_id="MAP-BENCH-04",max_states=10000)
    row=dict(id=c["id"],expected=c["expected"],reference=a.status,candidate=b.status,reference_reason=a.reason,candidate_reason=b.reason,equivalent=signature(a)==signature(b),nodes=len(g["nodes"]),contracted_nodes=len(h["nodes"]),reference_states=a.explored,candidate_states=b.explored,reference_seconds=ta,candidate_seconds=tb,limited_status=limited.status,dependencies=dependencies(g))
    rows.append(row)
    print(json.dumps({k:v for k,v in row.items() if k!="dependencies"}),flush=True)
Path("map-bench-sector.json").write_text(json.dumps(rows,indent=2)+"\n")
sys.exit(int(any(not r["equivalent"] or r["reference"]!=r["expected"] or r["limited_status"]!=r["expected"] for r in rows)))
