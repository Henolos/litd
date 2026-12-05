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

def screen_positions(p):
    xmin=min(x for x,y in p.values());ymin=min(y for x,y in p.values())
    s=min(740/max(.001,max(x for x,y in p.values())-xmin),460/max(.001,max(y for x,y in p.values())-ymin))
    return {k:(80+(x-xmin)*s,65+(y-ymin)*s) for k,(x,y) in p.items()}
def clearance(graph,p):
    edges=sorted({tuple(sorted((e["from"],e["to"]))) for e in graph["edges"]})
    def distance(a,b,c):
        dx=b[0]-a[0];dy=b[1]-a[1]
        t=max(0,min(1,((c[0]-a[0])*dx+(c[1]-a[1])*dy)/max(1e-12,dx*dx+dy*dy)))
        return math.hypot(c[0]-a[0]-t*dx,c[1]-a[1]-t*dy)
    hits=sum(distance(p[a],p[b],p[c])<18 for a,b in edges for c in p if c not in (a,b))
    near=sum(math.dist(p[a],p[b])<36 for a in p for b in p if a<b)
    return hits,near
def choose_consolidated(graph,biomes):
    candidates=[screen_positions(organic(graph,biomes,i)) for i in range(12 if len(graph["nodes"])!=15 else 48)]
    def score(p):
        m=metrics(graph,p,biomes)
        spacing=min(math.dist(p[a],p[b]) for a in p for b in p if a<b)
        return (*clearance(graph,p),m["crossings"],max(0,100-spacing),m["length"])
    p=min(candidates,key=score)
    # Bounded local refinement, never accept a worse lexicographic score.
    for step in ((48,36,24,24,12,12,6) if len(graph["nodes"])==15 else (24,12,6)):
        for node in sorted(p):
            x,y=p[node]
            options=[p]
            directions=((step,0),(-step,0),(0,step),(0,-step))
            if len(graph["nodes"])==15:directions+=((step,step),(step,-step),(-step,step),(-step,-step))
            for dx,dy in directions:
                if 40<=x+dx<=860 and 35<=y+dy<=565:
                    options.append({**p,node:(x+dx,y+dy)})
            p=min(options,key=score)
    return p
