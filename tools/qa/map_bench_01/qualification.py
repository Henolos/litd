"""Supplementary isolated qualification: campaign binding and multi-objective graphs."""
import ast, json, sys, tempfile, shutil, subprocess
from pathlib import Path
ref=Path(sys.argv[1]).resolve()
here=Path(__file__).resolve().parent
tree=ast.parse((here/"compare.py").read_text())
ns={}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in {"replace_once","transform"}],type_ignores=[]),"<transform>","exec"),ns)
worker=r'''
import ast,json,sys,unittest
from pathlib import Path
from copy import deepcopy
from jsonschema import Draft202012Validator
from secure_validator import analyze
from expedition_validator import PersistentState
schema=json.loads(Path("graph_v1_5.schema.json").read_text())
tree=ast.parse(Path(sys.argv[1]).read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="contract"],type_ignores=[]),"<contract>","exec"))
def graph():
    return dict(schema_version=5,map_id="qual",expedition_id="exp",region_id="region",entry_id="e",nodes=[{"id":"e","exit":True},{"id":"a"},{"id":"b"},{"id":"q1"},{"id":"q2"}],edges=[{"from":a,"to":b} for x,y in [("e","a"),("a","b"),("b","q1"),("a","q2")] for a,b in [(x,y),(y,x)]],objectives=["q1","q2"])
def check(g,prior=None,campaign="A"):
    h=contract(g) if sys.argv[2]=="combined" else g
    return analyze(h,schema,prior,campaign_id=campaign,max_states=10000)
class Qualification(unittest.TestCase):
    def test_same_campaign(self):
        self.assertEqual(check(graph(),PersistentState(campaign_id="A")).status,"valid")
    def test_other_campaign(self):
        r=check(graph(),PersistentState(campaign_id="B"))
        self.assertEqual((r.status,r.reason),("invalid_schema","invalid_prior_identity"))
    def test_closed_campaign(self):
        r=check(graph(),PersistentState(campaign_id="A",closures=frozenset({"exp"})))
        self.assertEqual(r.status,"closed")
    def test_unbound_prior(self):
        self.assertEqual(check(graph(),PersistentState(resources=(("coin",1),))).status,"invalid_schema")
    def test_campaign_snapshot(self):
        r=check(graph(),campaign="B")
        self.assertEqual(r.status,"valid")
        self.assertTrue(r.exits)
        self.assertTrue(all(x.campaign_id=="B" for x in r.exits))
    def test_two_objectives(self):
        self.assertEqual(check(graph()).status,"valid")
    def test_unreachable_second(self):
        g=graph();g["edges"]=[e for e in g["edges"] if "q2" not in (e["from"],e["to"])]
        self.assertEqual(check(g).status,"invalid")
    def test_cross_objective_dependency(self):
        g=graph();g["nodes"][3]["add_discoveries"]=["key"]
        for e in g["edges"]:
            if e["to"]=="q2":e["require_discoveries"]=["key"]
        r=check(g);self.assertEqual(r.status,"valid")
        self.assertTrue(all("key" in s.discoveries for s in r.exits))
    def test_diagnostic_original(self):
        g=graph();g["nodes"].append({"id":"trap"});g["edges"].append({"from":"b","to":"trap"})
        r=analyze(g,schema,campaign_id="A")
        self.assertEqual(r.reason,"irreversible_block")
        self.assertEqual(r.path[0],"e");self.assertEqual(r.path[-1],"trap")
        edges={(e["from"],e["to"]) for e in g["edges"]}
        self.assertTrue(all(x in edges for x in zip(r.path,r.path[1:])))
        c=check(g);self.assertEqual((c.status,c.reason),(r.status,r.reason))
        # A contracted path is not a physical path; reconstruction remains a separate requirement.
unittest.main(argv=["qualification"],verbosity=2)
'''
failed=False
for mode in ("reference","combined"):
    with tempfile.TemporaryDirectory() as td:
        dest=Path(td)/"oracle";shutil.copytree(ref,dest)
        if mode=="combined":
            f=dest/"expedition_validator.py";f.write_text(ns["transform"](f.read_text(),"opt02"))
        p=subprocess.run([sys.executable,"-c",worker,str(here/"sector.py"),mode],cwd=dest,text=True,capture_output=True,timeout=120)
        print(mode,p.stdout,p.stderr,flush=True)
        failed|=p.returncode!=0
sys.exit(int(failed))
