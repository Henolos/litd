import random,json,itertools,hashlib
from collections import Counter
from pathlib import Path
from combat01_v7 import U,spend,armor,hit
from combat01_v6 import factor

def move(team,a,d):
 b=next((u for u in team if u.rank==a.rank+d),None)
 if not b or b.hp<=0 or a.leg<.25 or not spend(a):return False
 a.rank,b.rank=b.rank,a.rank;return True

def intercept(team,b,reserved):
 for g in sorted(team,key=lambda u:u.rank):
  if id(g) in reserved and g.role=='guard' and abs(g.rank-b.rank)==1 and min(g.arm,g.leg)>=.25 and spend(g):return g
 return b

def battle(m,seed,pol,objective,mirror=False):
 r=random.Random(seed);teams=[[U(i,x) for i,x in enumerate(('guard','breaker','striker','support'))] for _ in range(2)];order=[seed%2,1-seed%2];order=order[::-1] if mirror else order
 c=Counter();scores=[0,0]
 for t in range(20):
  reserved=set()
  for s in order:
   for u in teams[s]:
    u.pa=int(u.hp>0)
    if u.pa and u.role=='guard' and pol[s]=='protect':reserved.add(id(u));c['reserve']+=1
  queue=sorted(((s,u) for s in order for u in teams[s]),key=lambda x:(-x[1].leg,x[1].rank,order.index(x[0])))
  for s,a in queue:
   if not a.pa or a.hp<=0 or id(a) in reserved:continue
   live=[u for u in teams[1-s] if u.hp>0]
   if not live:return s,c
   p=pol[s]
   if p=='maneuver' and a.rank>0 and t%3==0 and move(teams[s],a,-1):c['move']+=1;continue
   if a.arm<.25 or (p=='adaptive' and a.fatigue>.55):
    assert spend(a);a.fatigue=max(0,a.fatigue-.4);c['recover']+=1;continue
   part=r.choice(('hp','arm','leg')) if p=='diverse' else 'hp'
   b=min(live,key=lambda u:(u.rank if p=='front' else abs(u.rank-1) if p=='protect' else -u.rank,u.rank))
   if p=='diverse':b=r.choice(sorted(live,key=lambda u:u.rank))
   c['target_'+part]+=1;c['rank_'+str(b.rank)]+=1
   g=intercept(teams[1-s],b,reserved)
   if g is not b:c['intercept']+=1
   partner=next((u for u in teams[s] if u is not a and u.hp>0 and u.pa and id(u) not in reserved and u.arm>=.25 and abs(u.rank-a.rank)==1 and {u.role,a.role}=={'breaker','striker'}),None) if p in ('combo','adaptive') else None
   assert spend(a)
   if partner:
    assert spend(partner);partner.fatigue=min(1,partner.fatigue+.035);c['combo']+=1
   marked=g.mark
   if hit(a,g,m,r,part,partner,g is not b):
    c['hit_'+part]+=1
    if marked:c['mark_used']+=1
    if g.mark:c['mark_set']+=1
   if not any(u.hp>0 for u in teams[1-s]):return s,c
  for s in order:
   if objective=='hold':scores[s]+=sum(u.hp>0 and u.rank<2 for u in teams[s])
   if objective=='escort':scores[s]+=sum(u.hp>0 and u.role=='support' and u.rank==0 for u in teams[s])
  if objective!='eliminate' and t==7:
   c['objective_'+objective]+=1;return (0 if scores[0]>scores[1] else 1 if scores[1]>scores[0] else -1),c
 return -1,c

def checks():
 g=U(0,'guard');b=U(1,'support');a=U(2,'striker');team=[g,b,a]
 assert intercept(team,b,{id(g)}) is g and g.pa==0
 assert intercept(team,b,{id(g)}) is b and not spend(g)
 g.pa=1;assert intercept(team,a,{id(g)}) is a and g.pa==1
 assert intercept(team,b,set()) is b
 g.leg=0;assert intercept(team,b,{id(g)}) is b
 assert move(team,a,-1) and (a.rank,b.rank)==(1,2) and not a.pa
 assert not move(team,a,-1)
 assert not move(team,g,1)
 return 8
if __name__=='__main__':
 out={'checks':checks(),'rows':{},'mirror_pairs':0,'coverage':{},'seeds':20};total=Counter()
 for m,obj,p,q in itertools.product('ABC',('eliminate','hold','escort'),('front','protect','diverse','maneuver','combo','adaptive'),('front','protect','diverse','maneuver','combo','adaptive')):
  c=Counter();w=Counter()
  for seed in range(4000,4020):
   a,x=battle(m,seed,(p,q),obj);b,y=battle(m,seed,(q,p),obj,True)
   assert b==(-1 if a==-1 else 1-a) and x==y,(m,obj,p,q,seed,x,y)
   c.update(x);w[str(a)]+=1;out['mirror_pairs']+=1
  out['rows'][':'.join((m,obj,p,q))]={'outcomes':dict(w),'coverage':dict(c)};total.update(c)
 out['coverage']=dict(total)
 gaps={}
 for key,row in out['rows'].items():
  m,obj,p,q=key.split(':');req=['hit_hp','mark_set','mark_used']
  for policy,event in [('protect','intercept'),('maneuver','move'),('diverse','hit_arm'),('diverse','hit_leg'),('combo','combo'),('adaptive','recover')]:
   if policy in (p,q):req.append(event)
  if obj!='eliminate':req.append('objective_'+obj)
  missing=[k for k in req if not row['coverage'].get(k,0)]
  if missing:gaps[key]=missing
 out['coverage_gaps']=gaps
 out['coverage_pass']=not gaps
 required=['combo','recover','mark_set','mark_used','intercept','move','hit_hp','hit_arm','hit_leg','objective_hold','objective_escort']+['rank_'+str(i) for i in range(4)]
 assert all(total[k]>0 for k in required)
 out['required_coverage']=required
 out['sha256']={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ('combat01_v11.py','combat01_v7.py','combat01_v6.py')}
 Path('combat01_v11_results.json').write_text(json.dumps(out,indent=2));print(out['mirror_pairs'],out['checks'],out['coverage']);print('gaps',len(gaps),Counter(k for v in gaps.values() for k in v));assert not gaps, 'coverage per configuration failed'
