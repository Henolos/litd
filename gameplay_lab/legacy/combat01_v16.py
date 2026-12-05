import itertools,json,math,hashlib
from pathlib import Path
# Nine operational dimensions; equal total improvement per budget point.
groups={'0':[[i] for i in range(9)],'4':[[0],[4],[1,2,3,5,8],[6,7]],'5':[[0],[4],[1,2],[3,5,8],[6,7]],'7':[[0],[4],[1,2],[3,8],[5],[7],[6]]}
roles={'offensive':[3,3,0,1,1,1,0,0,1],'protecteur':[1,1,4,1,2,0,1,0,0],'mage':[0,1,0,1,1,0,2,4,1],'hybride':[2,2,1,1,1,0,1,1,1]}
def allocations(n,b):
 if n==1:yield (b,);return
 for i in range(b+1):
  for rest in allocations(n-1,b-i):yield (i,)+rest
def vector(g,a):
 v=[0.]*9
 for ids,p in zip(g,a):
  for i in ids:v[i]=p/len(ids)
 assert abs(sum(v)-sum(a))<1e-9
 return v
def utility(v,w,curve,injured):
 cap=[.5,.5,1,.6,1,.6,1,1,.6] if injured else [1]*9
 return sum(x*c*(y if curve=='linear' else 3*math.log1p(y/3)) for x,y,c in zip(w,v,cap))/sum(w)
out={}; count=0
for k,g in groups.items():
 assert sorted(sum(g,[]))==list(range(9))
 rows=[]
 for b in (3,6,9):
  vs=[(a,vector(g,a)) for a in allocations(len(g),b)]
  for role,w in roles.items():
   for curve,injured in itertools.product(('linear','log'),(False,True)):
    scores=[utility(v,w,curve,injured) for a,v in vs];count+=len(scores)
    best=max(scores);idx=scores.index(best)
    rows.append(dict(budget=b,role=role,curve=curve,injured=injured,allocations=len(vs),best=best,allocation=vs[idx][0],near_optimal=sum(s>=.95*best for s in scores)))
 out[k]=rows
exceptions=[]
for i,r in enumerate(out['0']):
 for k in ('4','5','7'):
  if r['best']+1e-9<out[k][i]['best']:exceptions.append([k,i,out[k][i]['best']-r['best']])
summary={k:{'mean_ratio':sum(r['best']/base['best'] for r,base in zip(rows,out['0']))/len(rows),'budget9_log_intact':{r['role']:round(r['best']/out['0'][i]['best'],4) for i,r in enumerate(rows) if r['budget']==9 and r['curve']=='log' and not r['injured']}} for k,rows in out.items()}
p=Path(__file__);p.with_name('combat01_v16_results.json').write_text(json.dumps(dict(evaluations=count,exceptions=exceptions,summary=summary,rows=out,source_sha256=hashlib.sha256(p.read_bytes()).hexdigest()),indent=2));print(count,len(exceptions),json.dumps(summary))
