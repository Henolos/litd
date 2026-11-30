"""Isolated world graph prototype. Not a production generator or save system."""
import hashlib
def generate(seed, region_count=8):
    if type(seed) is not str or not seed or type(region_count) is not int or not 3<=region_count<=32:
        raise ValueError("invalid generation parameters")
    def rank(label):
        return hashlib.sha256((seed+"\0"+label).encode("utf-8")).hexdigest()
    ids=[f"region-{i:02d}" for i in range(region_count)]
    order=sorted(ids,key=rank)
    edges={tuple(sorted((a,b))) for a,b in zip(order,order[1:]+order[:1])}
    candidates=sorted((a,b) for i,a in enumerate(ids) for b in ids[i+1:] if (a,b) not in edges)
    degree={a:sum(a in e for e in edges) for a in ids}
    for a,b in sorted(candidates,key=lambda e:rank(":".join(e))):
        if len(edges)>=region_count+region_count//3:break
        if degree[a]<4 and degree[b]<4:
            edges.add((a,b));degree[a]+=1;degree[b]+=1
    biomes=("forest","mountain","wetland","plain","coast","arid")
    regions=[]
    for a in ids:
        palette=sorted(biomes,key=lambda b:rank(a+":"+b))
        regions.append({"id":a,"dominant_biome":palette[0],"biomes":palette[:3]})
    return {"version":1,"seed":seed,"regions":regions,"connections":[list(e) for e in sorted(edges)]}
