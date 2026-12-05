import itertools,json,math
from pathlib import Path
# Synthetic action model; identical physical gate for all curves.
def score(mode,a,s,c,req):
    if c<req:return 0
    x=(a-50)/50;y=(s-50)/50
    z={'linear':.65*y+.35*x,'saturating':math.tanh(.65*y+.35*x),'interaction':math.tanh(.65*y+.35*x+.2*x*y),'skill_only':math.tanh(y)}[mode]
    return (50+40*z)*c
modes=['linear','saturating','interaction','skill_only']; out={}
for m in modes:
    rows=[]
    for a,s,c,r in itertools.product(range(0,101,10),range(0,101,10),[0,.25,.5,.75,1],[.3,.7]):
        v=score(m,a,s,c,r); assert 0<=v<=100
        assert c>=r or v==0
        assert score(m,min(a+10,100),s,c,r)>=v-1e-9
        assert score(m,a,min(s+10,100),c,r)>=v-1e-9
        rows.append([a,s,c,r,v])
    out[m]={'cases':len(rows),'blocked':sum(x[-1]==0 for x in rows),'low_gain':score(m,20,50,1,.3)-score(m,10,50,1,.3),'high_gain':score(m,100,50,1,.3)-score(m,90,50,1,.3),'interaction':score(m,80,80,1,.3)-score(m,60,80,1,.3)-score(m,80,60,1,.3)+score(m,60,60,1,.3),'rows':rows}
Path(__file__).with_name('combat01_v15_results.json').write_text(json.dumps(out,indent=2))
for m,r in out.items(): print(m,{k:round(v,4) for k,v in r.items() if k!='rows'})
