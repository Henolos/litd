"""Isolated world graph prototype; not a production save system."""
import hashlib
from copy import deepcopy
def generate(seed, region_count=8):
    if type(seed) is not str or not seed or type(region_count) is not int or not 3<=region_count<=32:
        raise ValueError("invalid generation parameters")
    def rank(label):
        return hashlib.sha256((seed+"\0"+label).encode("utf-8")).hexdigest()
    ids=[f"region-{i:02d}" for i in range(region_count)]
    order=sorted(ids,key=rank)
    # Grow a connected irregular landmass from a deterministic frontier.
    cells={(0,0)}
    positions={order[0]:(0,0)}
    for a in order[1:]:
        frontier={(x+dx,y+dy) for x,y in cells for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))}-cells
        p=min(frontier,key=lambda p:(rank(a+":"+str(p)),p))
        cells.add(p);positions[a]=p
    edges=[]
    for i,a in enumerate(order):
        x,y=positions[a]
        for b in order[i+1:]:
            u,v=positions[b]
            if abs(x-u)+abs(y-v)==1:edges.append(sorted((a,b)))
    regions=[]
    for a in ids:
        x,y=positions[a]
        dominant=("forest","plain","mountain","wetland")[int(rank("climate:"+str(y//2))[:8],16)%4]
        nearby={"forest":["plain","wetland"],"plain":["forest","mountain"],"mountain":["forest","plain"],"wetland":["forest","plain"]}
        palette=[dominant]+nearby[dominant]
        regions.append({"id":a,"position":[x,y],"dominant_biome":dominant,"biomes":palette})
    return {"version":3,"seed":seed,"regions":regions,"connections":sorted(edges)}
class WorldSession:
    """In-memory guard only; durable persistence is a separate requirement."""
    def __init__(self):
        self._world=None
    def start(self,seed,region_count=8):
        if self._world is not None:raise ValueError("world already initialized")
        self._world=generate(seed,region_count)
        return self.snapshot()
    def snapshot(self):
        if self._world is None:raise ValueError("world not initialized")
        return deepcopy(self._world)
