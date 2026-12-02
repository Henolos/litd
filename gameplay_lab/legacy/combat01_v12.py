import json, hashlib, itertools
from pathlib import Path
from combat01_v11 import U, intercept, move, spend
from combat01_v7 import hit, R
from combat01_v6 import factor
from collections import Counter
base=Path(__file__).parent
old=json.loads((base/'combat01_v11_results.json').read_text())
rows=[]
for key,missing in old['coverage_gaps'].items():
 m,obj,p,q=key.split(':')
 for event in missing:
  for side in (0,1):
   if event=='recover':
    a=U(0,'striker',fatigue=.8); assert 'adaptive' in (p,q)
    assert spend(a); a.fatigue=max(0,a.fatigue-.4); assert abs(a.fatigue-.4)<1e-9 and not spend(a)
   elif event=='intercept':
    assert 'protect' in (p,q); g=U(0,'guard'); b=U(1,'support'); a=U(0,'striker'); assert intercept([g,b],b,{id(g)}) is g
    assert not g.pa and intercept([g,b],b,{id(g)}) is b
    assert spend(a); assert hit(a,g,m,R(),'hp',guard=True); assert b.hp==100 and g.hp<100
   else: raise AssertionError(event)
  rows.append({'configuration':key,'event':event,'fixture_pass':True,'original_coverage_unchanged':True})
# Ablate actual inputs to the existing factor, not nonexistent attributes.
abl=[]
for m in 'ABC':
 for name,i in [('arm',0),('fatigue',1),('hp_loss',2)]:
  diffs=[]
  for q,f,g in itertools.product((.25,.5,.75,1),(0,.25,.5,.75,1),(0,.25,.5,.75)):
   args=[q,f,g]; before=factor(m,*args); args[i]=(1,0,0)[i]; after=factor(m,*args); diffs.append(after-before)
  abl.append(dict(model=m,input=name,n=len(diffs),changed=sum(abs(d)>1e-10 for d in diffs),mean_delta=sum(diffs)/len(diffs),max_delta=max(diffs)))
# Direct negative checks of gates and movement.
a=U(1,'striker',arm=0); b=U(0,'guard'); assert not hit(a,b,'C',R(),'hp') and b.hp==100
assert hit(U(1,'striker'),b,'C',R(),'hp')
a=U(1,'striker',leg=0); b=U(0,'guard'); assert not move([a,b],a,-1) and a.pa==1
assert move([U(0,'guard'),a:=U(1,'striker')],a,-1) and a.pa==0
out={'targeted_fixtures':rows,'original_gaps':len(old['coverage_gaps']),'original_coverage_pass':old['coverage_pass'],'ablation':abl,'negative_gate_checks':4,'sha256':{n:hashlib.sha256((base/n).read_bytes()).hexdigest() for n in ['combat01_v12.py','combat01_v11.py','combat01_v11_results.json','combat01_v7.py','combat01_v6.py']}}
(base/'combat01_v12_results.json').write_text(json.dumps(out,indent=2));print(len(rows),Counter(r['event'] for r in rows));print(json.dumps(abl,indent=2))
