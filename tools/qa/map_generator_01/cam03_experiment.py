"""CAM-03 isolated structural experiment; not production gameplay."""
import hashlib
import json
from collections import deque

def generate(kind,n,profile,seed):
    bounds={"main":(50,80),"secondary":(20,50),"dungeon":(30,70)}
    lo,hi=bounds[kind]
    if not lo<=n<=hi or profile not in "ABC": raise ValueError("configuration")
    def rank(x): return hashlib.sha256(f"{kind}:{n}:{seed}:{x}".encode()).hexdigest()
    order=[0]+sorted(range(1,n-1),key=rank)
    pool=sorted({tuple(sorted((order[i],order[j]))) for i in range(len(order)) for j in range(i+1,min(i+4,len(order)))},key=rank)
    parent=list(range(n))
    def root(a):
        while parent[a]!=a:a=parent[a]
        return a
    links=[];extra=[]
    for a,b in pool:
        x,y=root(a),root(b)
        if x!=y:parent[x]=y;links.append((a,b))
        else:extra.append((a,b))
    links+=extra[:max(5,n//5)]
    sites=order[1:3] if kind=="main" else order[1:2] if kind=="secondary" else []
    objective=order[-1]
    eligible=[x for x in order if x not in [0,*sites]]
    rate={"A":(20,40),"B":(30,50),"C":(40,65)}[profile][kind=="dungeon"]
    combat=sorted(eligible,key=lambda x:rank("combat:"+str(x)))[:round(n*rate/100)]
    return dict(kind=kind,n=n,entry=0,objective=objective,sites=sites,combat=combat,links=links,secret=n-1,secret_links=[(order[3],n-1),(n-1,order[-2])])

def check(g):
    n=g["n"];adj=[[] for _ in range(n)]
    for a,b in g["links"]:adj[a].append(b);adj[b].append(a)
    def reach(start):
        dist={start:0};q=deque([start])
        while q:
            a=q.popleft()
            for b in adj[a]:
                if b not in dist:dist[b]=dist[a]+1;q.append(b)
        return dist
    d=reach(0)
    assert len(d)==n-1 and g["objective"] in d
    assert len(g["sites"])=={"main":2,"secondary":1,"dungeon":0}[g["kind"]]
    assert all(x in d for x in g["sites"])
    for a,b in g["secret_links"]:adj[a].append(b);adj[b].append(a)
    assert len(reach(0))==n
    return d[g["objective"]]

def run():
    rows=[]
    for kind,sizes in [("main",[50,65,80]),("secondary",[20,35,50]),("dungeon",[30,50,70])]:
        for n in sizes:
            for p in "ABC":
                distances=[]
                for seed in range(100):
                    g=generate(kind,n,p,seed)
                    assert g==generate(kind,n,p,seed)
                    distances.append(check(g))
                rows.append(dict(kind=kind,n=n,profile=p,cases=100,mean_distance=sum(distances)/100))
    return rows
if __name__=="__main__":print(json.dumps(run(),indent=2))
