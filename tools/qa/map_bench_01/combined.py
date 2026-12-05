"""Combine the exact OPT-02 transformation with OPT-04 contraction in isolation."""
import ast, json, sys, tempfile, shutil, subprocess
from pathlib import Path
ref=Path(sys.argv[1]).resolve()
here=Path(__file__).resolve().parent
# Reuse only function definitions, never execute other benchmark entry points.
def definitions(file,names,namespace):
    tree=ast.parse(file.read_text())
    selected=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(file),"exec"),namespace)
ns={}
definitions(here/"compare.py",{"replace_once","transform"},ns)
worker=r'''
import ast,json,sys,time,tracemalloc
from pathlib import Path
from copy import deepcopy
from jsonschema import Draft202012Validator
from secure_validator import analyze
schema=json.loads(Path("graph_v1_5.schema.json").read_text())
tree=ast.parse(Path(sys.argv[1]).read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="contract"],type_ignores=[]),"<contract>","exec"))
from dataclasses import asdict
def canon(x):
    if isinstance(x,dict):return {k:canon(v) for k,v in x.items()}
    if isinstance(x,(set,frozenset)):return sorted((canon(v) for v in x),key=lambda v:json.dumps(v,sort_keys=True))
    if isinstance(x,(tuple,list)):return [canon(v) for v in x]
    return x
rows=[]
for c in json.loads(Path(sys.argv[2]).read_text())["cases"]:
    g=c["graph"]
    start=time.perf_counter()
    if sys.argv[3]!="reference":g=contract(g)
    r=analyze(g,schema,campaign_id="MAP-BENCH-05",max_states=20000 if sys.argv[3]=="reference" else 10000)
    elapsed=time.perf_counter()-start
    tracemalloc.start()
    m=analyze(g,schema,campaign_id="MAP-BENCH-05",max_states=20000 if sys.argv[3]=="reference" else 10000)
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    rows.append(dict(id=c["id"],expected=c["expected"],status=r.status,reason=r.reason,states=r.explored,seconds=elapsed,peak=peak,memory_status=m.status,exits=canon(r.exits) if not r.exits else sorted([canon(asdict(v)) for v in r.exits],key=lambda v:json.dumps(v,sort_keys=True)),abandoned=sorted([canon(asdict(v)) for v in r.abandoned],key=lambda v:json.dumps(v,sort_keys=True))))
print(json.dumps(rows))
'''
results={}
for mode in ("reference","sector","combined"):
    with tempfile.TemporaryDirectory() as td:
        dest=Path(td)/"oracle"
        shutil.copytree(ref,dest)
        if mode=="combined":
            f=dest/"expedition_validator.py"
            f.write_text(ns["transform"](f.read_text(),"opt02"))
        p=subprocess.run([sys.executable,"-c",worker,str(here/"sector.py"),str(Path(sys.argv[2]).resolve() if len(sys.argv)>2 else here/"fixtures.json"),mode],cwd=dest,text=True,capture_output=True,timeout=240)
        if p.returncode: raise RuntimeError(p.stderr)
        results[mode]=json.loads(p.stdout)
        for row in results[mode]:
            print(mode,json.dumps({k:v for k,v in row.items() if k not in ("exits","abandoned")}),flush=True)
diff=[]
for mode in ("sector","combined"):
    for a,b in zip(results["reference"],results[mode],strict=True):
        if any(a[k]!=b[k] for k in ("id","status","reason","exits","abandoned")):diff.append([mode,a["id"]])
Path(sys.argv[3] if len(sys.argv)>3 else "map-bench-combined.json").write_text(json.dumps({"results":results,"differences":diff},indent=2)+"\n")
sys.exit(int(bool(diff) or any(r["status"]!=r["expected"] for rows in results.values() for r in rows)))
