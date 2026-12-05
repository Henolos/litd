"""Capture diagnostic state in temporary copies; compare physical replay."""
import ast,json,sys,tempfile,shutil,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
ref=Path(sys.argv[1]).resolve()
worker=r'''
import ast,json,sys
from pathlib import Path
from copy import deepcopy
from jsonschema import Draft202012Validator
import expedition_validator as ev
from secure_validator import analyze
sys.path.insert(0,sys.argv[1])
from witness_replay import reconstruct
from physical_path import mapping
schema=json.loads(Path("graph_v1_5.schema.json").read_text())
tree=ast.parse((Path(sys.argv[1])/"sector.py").read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="contract"],type_ignores=[]),"<contract>","exec"))
g=dict(schema_version=5,map_id="diagnostic",expedition_id="diagnostic",region_id="region",entry_id="e",nodes=[{"id":"e","exit":True},{"id":"a"},{"id":"b"},{"id":"z","add_world":["scar"]},{"id":"trap"}],edges=[{"from":"e","to":"b"},{"from":"b","to":"a"},{"from":"a","to":"b"},{"from":"a","to":"z","require_resources":{"key":1},"remove_resources":{"key":1},"reward_id":"door","cost_once":True},{"from":"z","to":"e"},{"from":"z","to":"trap"},{"from":"b","to":"e"}],objectives=["z"],initial_resources={"key":1})
h=contract(g) if sys.argv[2] in ("sector","combined") else g
r=analyze(h,schema,campaign_id="A")
assert (r.status,r.reason)==("invalid","irreversible_block"),r
p,inv,vals,rewards,seen=ev.CAPTURED
target={"resources":dict(inv),"rewards":set(rewards),**{k:set(v) for k,v in zip(ev.KINDS,vals)}}
mapped=[]
for node in r.path:
    x=mapping(g)[node]
    if not mapped or mapped[-1]!=x:mapped.append(x)
steps,actual=reconstruct(g,mapped,target=target)
assert actual["state"]==target
assert actual["objectives"]==(set(g["objectives"])&set(seen) if not isinstance(seen,int) else set(g["objectives"])&{k for k,v in ev.CAPTURED_BITS.items() if seen & v})
assert actual["path"][-1]=="trap"
print(sys.argv[2],r.path,steps,actual["path"],"exact state and objectives matched")
'''
with tempfile.TemporaryDirectory() as td:
    dest=Path(td)/"oracle";shutil.copytree(ref,dest)
    f=dest/"expedition_validator.py";s=f.read_text()
    anchor="        path=[]\n        while state is not None:"
    if s.count(anchor)!=1:raise RuntimeError("reference mismatch")
    f.write_text(s.replace(anchor,"        global CAPTURED\n        CAPTURED=state\n"+anchor))
    for mode in ("reference","sector","combined"):
        if mode=="combined":
            tree=ast.parse((here/"compare.py").read_text())
            ns={}
            exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("replace_once","transform")],type_ignores=[]),"<transform>","exec"),ns)
            src=ns["transform"](f.read_text(),"opt02")
            src=src.replace("global CAPTURED\n        CAPTURED=state","global CAPTURED, CAPTURED_BITS\n        CAPTURED_BITS=bits.copy()\n        CAPTURED=state")
            f.write_text(src)
        p=subprocess.run([sys.executable,"-c",worker,str(here),mode],cwd=dest,text=True,capture_output=True,timeout=120)
        print(p.stdout,p.stderr,flush=True)
        if p.returncode:sys.exit(p.returncode)
