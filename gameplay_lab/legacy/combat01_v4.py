import random, math, json, statistics
# Experimental formula families, not approved gameplay. Same anatomy and actions.
# q = local limb function; f = fatigue fraction; g = general injury fraction.
def A(q,f,g): return max(.05,(.5+.5*q)*(1-.5*f)*(1-.5*g)*q)
def B(q,f,g): return max(.05,1-.55*(1-q)-.25*f-.20*g)
def C(q,f,g): return max(.05,q*(1-.25*f)*(1-.20*g))
models={'A':A,'B':B,'C':C}
def chance(k):return .75*k
def duel(fn,seed,wounded,policy):
 r=random.Random(seed); hp=[100,100]; q=[wounded,1.]; fatigue=[0.,0.]; turns=0
 for t in range(40):
  # Alternate first actor across seeds; identical random stream per model.
  for i in (seed%2,1-seed%2):
   j=1-i; turns+=1
   # One action: recover, guard (reduce next hit), or attack.
   if policy=='recover' and fatigue[i]>=.45:
    fatigue[i]=max(0,fatigue[i]-.4);continue
   k=fn(q[i],fatigue[i],1-hp[i]/100)
   if r.random()<chance(k):
    hp[j]-=12*k; q[j]=max(.1,q[j]-.045*k)
    if hp[j]<=0:return i,turns
   fatigue[i]=min(1,fatigue[i]+.035)
 return -1,turns
out={}
for name,fn in models.items():
 assert fn(1,0,0)==1
 assert all(fn(q,f,g)<=fn(q+.1,f,g)+1e-9 for q in [.1,.3,.5,.7,.9] for f in [0,.5,1] for g in [0,.5,1])
 assert all(.05<=fn(q,f,g)<=1 for q in [0,.25,.5,.75,1] for f in [0,.5,1] for g in [0,.5,1])
 rows={}
 for w in [1.,.75,.5,.25]:
  for policy in ['attack','recover']:
   results=[duel(fn,s,w,policy) for s in range(2000)]
   rows[f'{w}:{policy}']={'wins':sum(x==0 for x,t in results),'losses':sum(x==1 for x,t in results),'draws':sum(x==-1 for x,t in results),'mean_actions':statistics.mean(t for x,t in results)}
 out[name]={'duels':rows,'local_only':[fn(q,0,0) for q in [1,.75,.5,.25,0]],'combined':[fn(q,.5,.5) for q in [1,.75,.5,.25,0]]}
print(json.dumps(out,indent=2))
