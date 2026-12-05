import itertools,json,random
from pathlib import Path
from combat01_v7 import U,armor,spend,policies
from combat01_v6 import factor
BASE=dict(reserve=True,armchance=.75,legchance=.8,injury=.16,combo=1.8,guard=.55,mark=1.25,armor=1.)
COMPS={'balanced':('guard','breaker','striker','support'),'offense':('breaker','striker','breaker','striker'),'defense':('guard','guard','striker','support'),'support':('guard','striker','support','support')}
def battle(m,seed,p,comps,c,mirror=False):
 r=random.Random(seed); teams=[[U(i,x) for i,x in enumerate(COMPS[k])] for k in comps]; order=[seed%2,1-seed%2];order=order[::-1] if mirror else order
 reactions=0
 for t in range(50):
  for team in teams:
   for u in team:u.pa=int(u.hp>0)
  queue=sorted(((s,u) for s in order for u in teams[s]),key=lambda x:(-x[1].leg,x[1].rank,order.index(x[0])))
  for s,a in queue:
   if not a.pa or a.hp<=0:continue
   live=[u for u in teams[1-s] if u.hp>0]; policy=p[s]
   if not live:return s,reactions
   if c['reserve'] and policy in ('protect','adaptive') and a.role=='guard' and a.arm>=.25 and a.leg>=.25 and any(u.hp>0 and abs(u.rank-a.rank)==1 for u in teams[s]):continue
   if a.arm<.25 or (policy=='adaptive' and a.fatigue>.55):assert spend(a);a.fatigue=max(0,a.fatigue-.4);continue
   part=policy if policy in ('arm','leg') else ('arm' if policy=='adaptive' and a.role=='breaker' else 'hp')
   b=min(live,key=lambda u:(getattr(u,part),u.rank));target=b
   if p[1-s] in ('protect','adaptive'):
    for u in teams[1-s]:
     if u.role=='guard' and abs(u.rank-b.rank)==1 and u.arm>=.25 and u.leg>=.25 and spend(u):target=u;reactions+=1;break
   partner=None
   if policy in ('combo','adaptive'):
    partner=next((u for u in teams[s] if u.hp>0 and u.pa and u.arm>=.25 and abs(u.rank-a.rank)==1 and {u.role,a.role}=={'breaker','striker'}),None)
   assert spend(a)
   if partner:assert spend(partner);partner.fatigue=min(1,partner.fatigue+.035)
   k=factor(m,a.arm,a.fatigue,1-a.hp/100);a.fatigue=min(1,a.fatigue+.035)
   if r.random()<.8*(.5+.5*k)*{'hp':1,'arm':c['armchance'],'leg':c['legchance']}[part]:
    prot=armor[target.role][('hp','arm','leg').index(part)]*c['armor'];prot*=.35 if partner else 1
    d=14*k*(1-prot)*(c['combo'] if partner else 1)*(c['mark'] if target.mark else 1)*(c['guard'] if target is not b else 1)
    target.hp=max(0,target.hp-d);target.mark=a.role=='support'
    if part!='hp':setattr(target,part,max(0,getattr(target,part)-c['injury']*k*(1-prot)))
   if not any(u.hp>0 for u in teams[1-s]):return s,reactions
 return -1,reactions

def run():
 out={'baseline':{},'sensitivity':{},'battles':0,'mirror_failures':0,'seeds':12,'parameters':BASE}
 def sample(m,p,q,x,y,c):
  w=[0,0,0];react=0
  for seed in range(out['seeds']):
   a,n=battle(m,seed,(p,q),(x,y),c);b,o=battle(m,seed,(q,p),(y,x),c,True)
   out['battles']+=2;out['mirror_failures']+=int(b!=(-1 if a==-1 else 1-a) or n!=o);w[a if a>=0 else 2]+=1;react+=n
  return {'outcomes':w,'reactions':react}
 for m,x in itertools.product('ABC',COMPS):
  out['baseline'][m+':'+x]={p:{q:sample(m,p,q,x,x,BASE) for q in policies} for p in policies}
 for x,y in itertools.permutations(COMPS,2):
  out['baseline']['C:'+x+':'+y]={p:{q:sample('C',p,q,x,y,BASE) for q in policies} for p in policies}
 for key,vals in {'reserve':[False],'armchance':[.6,.9],'legchance':[.65,.95],'injury':[.12,.20],'combo':[1.4,2.2],'guard':[.35,.75],'mark':[1.1,1.4],'armor':[.8,1.2]}.items():
  for v in vals:
   c=BASE|{key:v};out['sensitivity'][key+':'+str(v)]={p:{q:sample('C',p,q,'balanced','balanced',c) for q in policies} for p in policies}
 assert not out['mirror_failures'];Path(__file__).with_name('combat01_v8_results.json').write_text(json.dumps(out,indent=2))
 print(out['battles'],out['mirror_failures'])
 def scores(mat):return {p:round(sum(v['outcomes'][0] for q,v in row.items() if q!=p)/60*100,1) for p,row in mat.items()}
 for k,mat in out['baseline'].items():print(k,scores(mat))
 for k,mat in out['sensitivity'].items():print(k,scores(mat),sum(v['reactions'] for row in mat.values() for v in row.values()))
 print('base reactions',sum(v['reactions'] for row in out['baseline']['C:balanced'].values() for v in row.values()))
if __name__=='__main__':run()
