import ast,json,itertools,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
p=Path(__file__); old=p.with_name('combat01_v16.py'); tree=ast.parse(old.read_text()); d={}
for n in tree.body:
 if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('groups','roles'): exec(compile(ast.Module(body=[n],type_ignores=[]),str(old),"exec"),d)
rows=[]
for role,w in d['roles'].items():
 for budget,talent,cost,cap,injury in itertools.product((3,9),(False,True),(False,True),(False,True),(False,True)):
  w=np.array(w); t=np.ones(9); t[np.argmax(w)]=1.4 if talent else 1
  c=np.where(w>=2,.8,1.2) if cost else np.ones(9); limits=np.where(w==0,1.,budget) if cap else np.full(9,budget); h=np.array([.5,.5,1,.6,1,.6,1,1,.6]) if injury else np.ones(9)
  vals={}
  for k,g in d['groups'].items():
   M=np.zeros((9,len(g)))
   for j,ids in enumerate(g): M[ids,j]=1/len(ids)
   def obj(x): return -float(np.dot(w*h,3*np.log1p(t*(M@x)/3))/sum(w))
   def spend(x):
    v=M@x;return float(c@v+(.08*np.dot(v,v) if cost else 0))
   cons=[{'type':'ineq','fun':lambda x:budget-spend(x)},{'type':'ineq','fun':lambda x:limits-M@x}]
   r=minimize(obj,np.zeros(len(g)),bounds=[(0,budget*2)]*len(g),constraints=cons,method='SLSQP',options={'ftol':1e-10,'maxiter':300})
   assert r.success,(k,r.message); assert spend(r.x)<=budget+1e-6;assert min(limits-M@r.x)>=-1e-6
   vals[k]=-r.fun
  assert all(vals['0']>=v-1e-7 for v in vals.values()),vals
  rows.append(dict(role=role,budget=budget,talent=talent,cost=cost,cap=cap,injury=injury,values=vals))
summary={k:{'mean':float(np.mean([r['values'][k]/r['values']['0'] for r in rows])),'min':min(r['values'][k]/r['values']['0'] for r in rows)} for k in d['groups']}
result=dict(rows=rows,summary=summary,source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),v16_sha256=hashlib.sha256(old.read_bytes()).hexdigest());p.with_name('combat01_v17_results.json').write_text(json.dumps(result,indent=2));print(len(rows),summary)
