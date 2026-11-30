"""Provisional spatial geography layer, independent of rendering."""
import hashlib
def enrich(world):
    from copy import deepcopy
    g=deepcopy(world)
    seed=g["seed"]
    def sample(label):
        return int(hashlib.sha256((seed+"\0"+label).encode()).hexdigest()[:8],16)/0xffffffff
    cells={tuple(r["position"]):r for r in g["regions"]}
    directions=((1,0),(-1,0),(0,1),(0,-1))
    for (x,y),r in cells.items():
        neighbors=[(x+dx,y+dy) for dx,dy in directions]
        coast=any(p not in cells for p in neighbors)
        # Shared low-frequency samples produce neighboring elevation bands.
        elevation=round(sum(sample("height:"+str(i)+":"+str(j)) for i in (x//2,x//2+1) for j in (y//2,y//2+1))/4,3)
        moisture=round(sum(sample("wet:"+str(i)+":"+str(j)) for i in (x//2,x//2+1) for j in (y//2,y//2+1))/4,3)
        r.update(elevation=elevation,moisture=moisture,coastal=coast)
        dominant="mountain" if elevation>=.65 else "wetland" if moisture>=.65 and elevation<.5 else "forest" if moisture>=.45 else "plain"
        r["dominant_biome"]=dominant
        r["biomes"]=list(dict.fromkeys([dominant,"forest","plain","coast" if coast else "mountain" if elevation>=.55 else "wetland"]))
    byid={r["id"]:r for r in g["regions"]}
    g["transitions"]=[{"regions":[a,b],"shared_biomes":sorted(set(byid[a]["biomes"])&set(byid[b]["biomes"]))} for a,b in g["connections"]]
    g["geography_version"]=1
    return g
