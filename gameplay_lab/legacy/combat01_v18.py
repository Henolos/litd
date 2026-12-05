import ast, itertools, random, json, collections, hashlib
from pathlib import Path
from combat01_v7 import U, spend, armor
from combat01_v11 import move, intercept
p=Path(__file__); src=p.with_name('combat01_v16.py'); d={}
for n in ast.parse(src.read_text()).body:
 if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='groups':exec(compile(ast.Module(body=[n],type_ignores=[]),str(src),'exec'),d)
groups=d['groups']; builds={'guard':2,'breaker':0,'striker':1,'support':7}; policies=['focus','protect','maneuver','combo','injure']; comps=['mixed','specialized']; objectives=['kill','hold','escort']
def team(m,composition,injury):
 result=[]
 for i,role in enumerate(('guard','breaker','striker','support') if composition=='mixed' else ('striker','breaker','striker','support')):
  u=U(i,role); v=[0.]*9; g=groups[m]
  if composition=='mixed':
   for ids in g:
    for j in ids:v[j]=9/9
  else:
   ids=next(ids for ids in g if builds[role] in ids)
   for j in ids:v[j]=9/len(ids)
  assert abs(sum(v)-9)<1e-8;u.v=v
  if injury and i==1:u.arm=.45;u.leg=.6
  result.append(u)
 return result
def battle(a,b,pa,pb,obj,ca,cb,injury,seed,mirror=False):
 r=random.Random(seed); teams=[team(a,ca,injury),team(b,cb,injury)]; pol=[pa,pb]; order=[seed%2,1-seed%2];order=order[::-1] if mirror else order; c=collections.Counter();score=[0,0]
 for t in range(24 if obj=='kill' else 8):
  reserved=set()
  for s in order:
   for u in teams[s]:
    u.pa=int(u.hp>0)
    if u.pa and pol[s]=='protect' and u.role=='guard':reserved.add(id(u))
  q=sorted(((s,u) for s in order for u in teams[s]),key=lambda x:(-x[1].leg*(1+.04*x[1].v[5]),x[1].rank,order.index(x[0])))
  for s,u in q:
   if not u.pa or u.hp<=0 or id(u) in reserved:continue
   live=[v for v in teams[1-s] if v.hp>0]
   if not live:return s,c
   P=pol[s]
   if P=='maneuver' and u.rank>0 and t%3==0 and u.leg*(1+.04*u.v[8])>=.5 and move(teams[s],u,-1):c['move']+=1;continue
   if u.arm<.25 or u.fatigue>.65:assert spend(u);u.fatigue=max(0,u.fatigue-.4);c['recover']+=1;continue
   target=min(live,key=lambda z:(z.rank if P=='focus' else abs(z.rank-1) if P=='protect' else z.hp,z.rank));z=intercept(teams[1-s],target,reserved);c['intercept']+=int(z is not target)
   partner=next((v for v in teams[s] if v is not u and v.hp>0 and v.pa and id(v) not in reserved and v.arm>=.25 and abs(v.rank-u.rank)==1 and {v.role,u.role}=={'breaker','striker'}),None) if P=='combo' else None
   assert spend(u)
   if partner:assert spend(partner);c['combo']+=1
   part=r.choice(['arm','leg']) if P=='injure' else 'hp';k=u.arm*(1-.25*u.fatigue);u.fatigue=min(1,u.fatigue+.08/(1+.08*u.v[4]));chance=max(.05,min(.95,.65*k+.025*u.v[1]-.015*z.v[3]));
   if r.random()<chance:
    prot=armor[z.role][('hp','arm','leg').index(part)];damage=15*k*(1-prot)*(1+.06*u.v[0])*(1.5 if partner else 1)*(1.2 if z.mark else 1)*(.55 if z is not target else 1)/(1+.04*z.v[2]);z.hp=max(0,z.hp-damage);z.mark=u.role=='support';c['hit_'+part]+=1
    if part!='hp':setattr(z,part,max(0,getattr(z,part)-.2*k));c['injury']+=1
   if not any(v.hp>0 for v in teams[1-s]):return s,c
  for s in order:
   assert all(u.pa in (0,1) for u in teams[s]);assert len({u.rank for u in teams[s]})==4
   if obj=='hold':score[s]+=sum(u.hp>0 and u.rank<2 for u in teams[s])
   if obj=='escort':score[s]+=sum(u.hp>0 and u.role=='support' and u.rank==0 for u in teams[s])
 return (0 if score[0]>score[1] else 1 if score[1]>score[0] else -1),c
rows=[];coverage=collections.Counter()
for m,obj,policy,comp,inj in itertools.product(groups,objectives,policies,comps,(False,True)):
 outcomes=collections.Counter()
 for seed in range(20):
  a,c=battle(m,'0',policy,'focus',obj,comp,'mixed',inj,seed);b,e=battle('0',m,'focus',policy,obj,'mixed',comp,inj,seed,True)
  assert b==(-1 if a==-1 else 1-a) and c==e
  outcomes[str(a)]+=1;coverage.update(c)
 rows.append(dict(model=m,objective=obj,policy=policy,composition=comp,injury=inj,outcomes=dict(outcomes)))
summary={m:{'win':sum(x['outcomes'].get('0',0) for x in rows if x['model']==m),'draw':sum(x['outcomes'].get('-1',0) for x in rows if x['model']==m)} for m in groups}
out=dict(rows=rows,coverage=dict(coverage),summary=summary,mirror_pairs=len(rows)*20,sha256={f:hashlib.sha256(p.with_name(f).read_bytes()).hexdigest() for f in ['combat01_v18.py','combat01_v16.py','combat01_v11.py','combat01_v7.py','combat01_v6.py']});p.with_name('combat01_v18_results.json').write_text(json.dumps(out,indent=2));print(summary,coverage,len(rows))
