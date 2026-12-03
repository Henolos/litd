import random,json,itertools
from pathlib import Path
from dataclasses import dataclass
from combat01_v6 import factor
@dataclass
class U:
 rank:int; role:str; hp:float=100; arm:float=1; leg:float=1; pa:int=1; fatigue:float=0; mark:bool=False
roles=('guard','breaker','striker','support')
policies=('focus','arm','leg','combo','protect','adaptive')
armor={'guard':(.35,.40,.25),'breaker':(.15,.15,.10),'striker':(.10,.10,.10),'support':(.15,.10,.15)}
def spend(u):
 if u.hp<=0 or not u.pa:return False
 u.pa=0;return True
def intercept(team,b,p):
 if p not in ('protect','adaptive'):return b
 for u in team:
  if u.role=='guard' and abs(u.rank-b.rank)==1 and u.arm>=.25 and u.leg>=.25 and spend(u):return u
 return b
def hit(a,b,m,r,part,partner=None,guard=False):
 if a.arm<.25:return False
 k=factor(m,a.arm,a.fatigue,1-a.hp/100); a.fatigue=min(1,a.fatigue+.035)
 chance=.8*(.5+.5*k)*({'hp':1,'arm':.75,'leg':.8}[part]); marked=b.mark
 if r.random()>=chance:return False
 synergy=partner is not None and {a.role,partner.role}=={'breaker','striker'}
 prot=armor[b.role][('hp','arm','leg').index(part)]
 if synergy:prot*=.35
 d=14*k*(1-prot)*(1.8 if synergy else 1)*(1.25 if marked else 1)*(.55 if guard else 1)
 b.hp=max(0,b.hp-d);b.mark=a.role=='support'
 if part!='hp':setattr(b,part,max(0,getattr(b,part)-.16*k*(1-prot)))
 return True
def battle(m,seed,p,mirror=False):
 r=random.Random(seed); teams=[[U(i,x) for i,x in enumerate(roles)] for _ in range(2)]; order=[seed%2,1-seed%2];order=order[::-1] if mirror else order
 for t in range(50):
  for team in teams:
   for u in team:u.pa=int(u.hp>0)
  queue=sorted(((s,u) for s in order for u in teams[s]),key=lambda x:(-x[1].leg,x[1].rank,order.index(x[0])))
  for s,a in queue:
   if not a.pa or a.hp<=0:continue
   live=[u for u in teams[1-s] if u.hp>0]
   if not live:return s
   policy=p[s]
   if a.arm<.25 or (policy=='adaptive' and a.fatigue>.55):spend(a);a.fatigue=max(0,a.fatigue-.4);continue
   part=policy if policy in ('arm','leg') else ('arm' if policy=='adaptive' and a.role=='breaker' else 'hp')
   b=min(live,key=lambda u:(getattr(u,part),u.rank)); target=intercept(teams[1-s],b,p[1-s]);partner=None
   if policy in ('combo','adaptive'):
    partner=next((u for u in teams[s] if u.hp>0 and u.pa and u.arm>=.25 and abs(u.rank-a.rank)==1 and {u.role,a.role}=={'breaker','striker'}),None)
   assert spend(a)
   if partner:assert spend(partner);partner.fatigue=min(1,partner.fatigue+.035)
   hit(a,target,m,r,part,partner,target is not b)
   if not any(u.hp>0 for u in teams[1-s]):return s
 return -1
class R:
 def random(self):return 0

def checks():
 a=U(1,'breaker');b=U(2,'striker');g=U(0,'guard');assert intercept([g,a],a,'protect') is g and not g.pa;assert intercept([g,a],a,'protect') is a
 assert not spend(g);assert not spend(U(0,'guard',hp=0))
 x=U(0,'guard');y=U(0,'striker');hit(U(1,'breaker'),x,'C',R(),'arm');hit(U(1,'breaker'),y,'C',R(),'arm');assert x.arm>y.arm
 x=U(0,'guard');y=U(0,'guard');hit(U(1,'breaker'),x,'C',R(),'hp',b);hit(U(1,'breaker'),y,'C',R(),'hp');assert x.hp<y.hp
 x=U(0,'guard');hit(U(1,'support'),x,'C',R(),'hp');assert x.mark
 x=U(0,'guard');assert not hit(U(1,'breaker',arm=0),x,'C',R(),'hp') and x.hp==100
 return 8
if __name__=='__main__':
 out={'checks':checks(),'seeds':40,'battles':0,'mirror_failures':0,'models':{}}
 for m in 'ABC':
  mat={p:{q:[0,0,0] for q in policies} for p in policies}
  for p,q in itertools.product(policies,repeat=2):
   for seed in range(40):
    x=battle(m,seed,(p,q));y=battle(m,seed,(q,p),True);out['battles']+=2;out['mirror_failures']+=int(y!=(-1 if x==-1 else 1-x));mat[p][q][x if x>=0 else 2]+=1
  out['models'][m]=mat
 assert out['mirror_failures']==0
 Path(__file__).with_name('combat01_v7_results.json').write_text(json.dumps(out,indent=2))
 for m,mat in out['models'].items():print(m,{p:round(sum(v[0] for q,v in row.items() if q!=p)/200*100,1) for p,row in mat.items()})
 print(out['battles'],out['checks'])
