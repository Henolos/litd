"""Experimental deterministic organic placement, no graph mutation."""
import math,random
def organic(graph,biomes,seed=0):
    ids=sorted(n["id"] for n in graph["nodes"])
    edges=sorted({tuple(sorted((e["from"],e["to"]))) for e in graph["edges"]})
    rng=random.Random(seed)
    p={n:[rng.uniform(-1,1),rng.uniform(-1,1)] for n in ids}
    for step in range(180):
        f={n:[0.,0.] for n in ids}
        for i,a in enumerate(ids):
            for b in ids[i+1:]:
                dx=p[b][0]-p[a][0];dy=p[b][1]-p[a][1]
                d=max(math.hypot(dx,dy),.001)
                force=-.15/(d*d)+(.035*d if biomes.get(a)==biomes.get(b) else 0)
                for k,v in enumerate((dx,dy)):
                    f[a][k]+=force*v/d;f[b][k]-=force*v/d
        for a,b in edges:
            dx=p[b][0]-p[a][0];dy=p[b][1]-p[a][1];d=max(math.hypot(dx,dy),.001)
            for k,v in enumerate((dx,dy)):
                force=.7*(d-.7)*v/d;f[a][k]+=force;f[b][k]-=force
        for n in ids:
            for k in (0,1):p[n][k]+=max(-.12,min(.12,f[n][k]*.06))*(1-step/200)
    return {n:tuple(p[n]) for n in ids}
def metrics(graph,p,biomes):
    edges=sorted({tuple(sorted((e["from"],e["to"]))) for e in graph["edges"]})
    def orient(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    crossings=0
    for i,(a,b) in enumerate(edges):
        for c,d in edges[i+1:]:
            if len({a,b,c,d})==4 and orient(p[a],p[b],p[c])*orient(p[a],p[b],p[d])<0 and orient(p[c],p[d],p[a])*orient(p[c],p[d],p[b])<0:crossings+=1
    return {"crossings":crossings,"length":sum(math.dist(p[a],p[b]) for a,b in edges)}
def choose(graph,biomes):
    candidates=[organic(graph,biomes,i) for i in range(12)]
    return min(candidates,key=lambda p:(metrics(graph,p,biomes)["crossings"],metrics(graph,p,biomes)["length"]))
