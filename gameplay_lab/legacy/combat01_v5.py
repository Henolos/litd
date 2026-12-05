import random,json,statistics
from dataclasses import dataclass,field
@dataclass
class Unit:
 rank:int; hp:float=100; arm:float=1; leg:float=1; fatigue:float=0; pa:int=1
 def alive(self):return self.hp>0

def factor(model,q,f,g):
 return max(.05, {'A':(.5+.5*q)*(1-.5*f)*(1-.5*g)*q,'B':1-.55*(1-q)-.25*f-.2*g,'C':q*(1-.25*f)*(1-.2*g)}[model])
def spend(u):
 if not u.alive() or not u.pa:return False
 u.pa=0;return True

def intercept(team,target):
 for u in team:
  if u is not target and abs(u.rank-target.rank)==1 and u.arm>=.25 and u.leg>=.25 and spend(u):return u
 return target

def strike(a,b,model,r,part,combo=1):
 if a.arm<.25:return False
 k=factor(model,a.arm,a.fatigue,1-a.hp/100)
 a.fatigue=min(1,a.fatigue+.035)
 if r.random()>=.75*k:return False
 d=12*k*combo;b.hp=max(0,b.hp-d)
 if part=='arm':b.arm=max(0,b.arm-.12*k)
 if part=='leg':b.leg=max(0,b.leg-.12*k)
 return True

def battle(model,seed,policy,wounded):
 r=random.Random(seed); teams=[[Unit(i) for i in range(4)] for _ in range(2)];teams[0][0].arm=wounded
 counts=dict(combo=0,intercept=0,actions=0)
 for turn in range(60):
  for team in teams:
   for u in team:u.pa=int(u.alive())
  for rank in range(4):
   for side in (seed%2,1-seed%2):
    own,other=teams[side],teams[1-side];a=own[rank]
    if not a.alive() or not a.pa:continue
    live=[u for u in other if u.alive()]
    if not live:return side,turn+1,counts
    p=policy if side==0 else 'focus'
    if a.arm<.25 or (p=='recover' and a.fatigue>=.45):spend(a);a.fatigue=max(0,a.fatigue-.4);continue
    b=min(live,key=lambda u:(u.hp,u.rank)) if p=='focus' else min(live,key=lambda u:(u.arm if p=='arm' else u.rank,u.rank))
    if p=='protect' or side==1:
     t=intercept(other,b);counts['intercept']+=int(t is not b);b=t
    partner=next((u for u in own if u is not a and abs(u.rank-a.rank)==1 and u.alive() and u.pa and u.arm>=.25),None) if p=='combo' else None
    assert spend(a);counts['actions']+=1
    if partner is not None:assert spend(partner);counts['combo']+=1;counts['actions']+=1
    strike(a,b,model,r,'arm' if p=='arm' else 'leg' if p=='leg' else 'body',1.65 if partner else 1)
    if not any(u.alive() for u in other):return side,turn+1,counts
  assert all(u.pa in (0,1) for team in teams for u in team)
 return -1,60,counts

def checks():
 u=Unit(0);assert spend(u) and not spend(u)
 assert not spend(Unit(0,hp=0));a,b=Unit(0),Unit(1);assert intercept([a,b],a) is b and b.pa==0;assert intercept([a,b],a) is a
 a,b=Unit(0),Unit(3);assert intercept([a,b],a) is a
 a,b=Unit(0),Unit(1,leg=0);assert intercept([a,b],a) is a
 a,b=Unit(0,arm=0),Unit(1);assert not strike(a,b,'B',random.Random(1),'arm') and b.hp==100
 return 6
if __name__=='__main__':
 out={'checks':checks(),'seeds':400,'results':{}}
 for m in 'ABC':
  out['results'][m]={}
  for w in [1,.75]:
   for p in ['focus','arm','leg','combo','protect','recover']:
    rows=[battle(m,s,p,w) for s in range(400)]
    out['results'][m][f'{w}:{p}']={'wins':sum(x==0 for x,t,c in rows),'losses':sum(x==1 for x,t,c in rows),'draws':sum(x==-1 for x,t,c in rows),'mean_rounds':statistics.mean(t for x,t,c in rows),'combos':sum(c['combo'] for x,t,c in rows),'interceptions':sum(c['intercept'] for x,t,c in rows)}
 print(json.dumps(out,indent=2))
