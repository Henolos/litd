import random,json,statistics
from dataclasses import dataclass
from pathlib import Path
@dataclass
class Unit:
 rank:int; hp:float=100; arm:float=1; leg:float=1; fatigue:float=0; pa:int=1
 def alive(self):return self.hp>0

def factor(m,q,f,g):
 return max(.05,{'A':(.5+.5*q)*(1-.5*f)*(1-.5*g)*q,'B':1-.55*(1-q)-.25*f-.2*g,'C':q*(1-.25*f)*(1-.2*g)}[m])
def spend(u):
 if not u.alive() or not u.pa:return False
 u.pa=0;return True

def intercept(team,target,policy):
 if policy!='protect':return target
 for u in team:
  if u is not target and abs(u.rank-target.rank)==1 and u.arm>=.25 and u.leg>=.25 and spend(u):return u
 return target

def strike(a,b,m,r,part,partner=None):
 if a.arm<.25:return False
 k=factor(m,a.arm,a.fatigue,1-a.hp/100)
 a.fatigue=min(1,a.fatigue+.035)
 if partner:partner.fatigue=min(1,partner.fatigue+.035)
 if r.random()>=.75*k:return False
 d=12*k*(1+.65*factor(m,partner.arm,partner.fatigue,1-partner.hp/100) if partner else 1)
 b.hp=max(0,b.hp-d)
 if part=='arm':b.arm=max(0,b.arm-.12*k)
 if part=='leg':b.leg=max(0,b.leg-.12*k)
 return True

def battle(m,seed,policies,wounds=(1,1),mirror=False):
 r=random.Random(seed); teams=[[Unit(i) for i in range(4)] for _ in range(2)]
 for i in range(2):teams[i][0].arm=wounds[i]
 order=(seed%2,1-seed%2);order=order[::-1] if mirror else order
 counts=[dict(combo=0,intercept=0,actions=0) for _ in range(2)]
 for turn in range(60):
  for team in teams:
   for u in team:u.pa=int(u.alive())
  # mobility affects initiative, ties use mirrored side priority
  queue=sorted(((s,u) for s in order for u in teams[s]),key=lambda x:(-x[1].leg,x[1].rank,order.index(x[0])))
  for side,a in queue:
   own,other=teams[side],teams[1-side];p=policies[side]
   if not a.alive() or not a.pa:continue
   live=[u for u in other if u.alive()]
   if not live:return side,turn+1,counts
   if a.arm<.25 or (p=='recover' and a.fatigue>=.45):assert spend(a);a.fatigue=max(0,a.fatigue-.4);continue
   b=min(live,key=lambda u:((u.arm if p=='arm' else u.leg if p=='leg' else u.hp),u.rank))
   t=intercept(other,b,policies[1-side]);counts[1-side]['intercept']+=int(t is not b);b=t
   partner=next((u for u in own if u is not a and abs(u.rank-a.rank)==1 and u.alive() and u.pa and u.arm>=.25),None) if p=='combo' else None
   assert spend(a);counts[side]['actions']+=1
   if partner:assert spend(partner);counts[side]['combo']+=1;counts[side]['actions']+=1
   strike(a,b,m,r,p,partner)
   if not any(u.alive() for u in other):return side,turn+1,counts
  assert all(u.pa in (0,1) for team in teams for u in team)
 return -1,60,counts

def checks():
 a,b=Unit(0),Unit(1);assert intercept([a,b],a,'focus') is a and b.pa==1
 assert intercept([a,b],a,'protect') is b and b.pa==0
 assert intercept([a,b],a,'protect') is a
 a,b=Unit(0),Unit(1,leg=0);assert intercept([a,b],a,'protect') is a
 a,b=Unit(0),Unit(3);assert intercept([a,b],a,'protect') is a
 assert not spend(Unit(0,hp=0))
 a,b=Unit(0,arm=0),Unit(1);assert not strike(a,b,'B',random.Random(1),'arm') and b.hp==100
 class Hit:
  def random(self):return 0
 a,b=Unit(0),Unit(1);strike(a,b,'C',Hit(),'leg');assert b.leg<1 and b.arm==1
 a,b=Unit(0),Unit(1);strike(a,b,'C',Hit(),'arm');assert b.arm<1 and b.leg==1
 return 9
if __name__=='__main__':
 out={'checks':checks(),'seeds':100,'results':{},'mirror_failures':0,'battles':0}
 for m in 'ABC':
  out['results'][m]={}
  for w in [1,.75]:
   for p in ['focus','arm','leg','combo','protect','recover']:
    rows=[]
    for s in range(100):
     x=battle(m,s,(p,'focus'),(w,1));y=battle(m,s,('focus',p),(1,w),True)
     out['battles']+=2
     if (x[0] if x[0]==-1 else 1-x[0],x[1],x[2][::-1])!=y:out['mirror_failures']+=1
     rows.append(x)
    out['results'][m][f'{w}:{p}']={'wins':sum(x==0 for x,t,c in rows),'losses':sum(x==1 for x,t,c in rows),'draws':sum(x==-1 for x,t,c in rows),'mean_rounds':statistics.mean(t for x,t,c in rows)}
 assert out['mirror_failures']==0
 Path(__file__).with_name('combat01_v6_results.json').write_text(json.dumps(out,indent=2))
 print(json.dumps(out))
