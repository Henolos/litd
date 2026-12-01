"""Isolated 13-node regional playtest generator, schema V5 graph plus presentation metadata."""
import hashlib
from copy import deepcopy
def generate_region(seed,region,departure,quests):
    if not all(type(v) is str and v for v in (seed,region,departure)):raise ValueError("invalid identity")
    if not isinstance(quests,(list,tuple)) or any(type(q) is not str or not q for q in quests):raise ValueError("invalid quests")
    quests=sorted(set(quests))
    if len(quests)>3:raise ValueError("playtest capacity: three mandatory objectives")
    def rank(s):return hashlib.sha256((seed+"\0"+region+"\0"+departure+"\0"+s).encode()).hexdigest()
    roles=["entry","gate","forest","bridge","village","altar","crossroads","marsh","pagoda","dungeon","tower","exit_gate","secret"]
    ids=dict(zip(roles,["n00"]+sorted([f"n{i:02}" for i in range(1,13)],key=rank)))
    nodes=[{"id":ids[r]} for r in roles]
    nodes[0]["exit"]=True
    nodes[5]["add_discoveries"]=["hidden_route"]
    links=[("entry","gate"),("gate","forest"),("gate","bridge"),("gate","village"),("forest","altar"),("forest","crossroads"),("bridge","crossroads"),("village","marsh"),("village","crossroads"),("altar","pagoda"),("altar","crossroads"),("crossroads","dungeon"),("crossroads","marsh"),("marsh","tower"),("pagoda","dungeon"),("pagoda","exit_gate"),("dungeon","tower"),("tower","exit_gate")]
    extra=[("forest","village"),("bridge","pagoda"),("marsh","exit_gate")]
    # Select a seeded spanning tree, then restore alternative routes.
    pool=links+extra
    parent={r:r for r in roles}
    def root(a):
        while parent[a]!=a:a=parent[a]
        return a
    links=[];remaining=[]
    for a,b in sorted(pool,key=lambda p:rank("edge:"+":".join(p))):
        x,y=root(a),root(b)
        if x!=y:parent[x]=y;links.append((a,b))
        else:remaining.append((a,b))
    links.extend(remaining[:5])
    edges=[]
    for a,b in links:
        edges.extend([{"from":ids[a],"to":ids[b]},{"from":ids[b],"to":ids[a]}])
    for a,b in [("altar","secret"),("secret","exit_gate")]:
        edges.extend([{"from":ids[a],"to":ids[b],"require_discoveries":["hidden_route"]},{"from":ids[b],"to":ids[a],"require_discoveries":["hidden_route"]}])
    slots=sorted(["pagoda","dungeon","tower"],key=rank)
    objectives={q:ids[r] for q,r in zip(quests,slots)}
    graph={"schema_version":5,"map_id":"region:"+departure,"expedition_id":departure,"region_id":region,"entry_id":ids["entry"],"nodes":nodes,"edges":edges,"objectives":list(objectives.values())}
    return {"graph":graph,"roles":ids,"quest_objectives":objectives,"secret_node":ids["secret"]}
class DepartureSession:
    """In-memory lifecycle prototype, not durable campaign state."""
    def __init__(self):
        self.active=None;self.used=set();self.pending=set();self.discovered=set();self.late_objectives={}
    def accept_at_guild(self,quest):
        if self.active is not None:raise ValueError("not at guild")
        if type(quest) is not str or not quest:raise ValueError("invalid quest")
        self.pending.add(quest)
    def depart(self,seed,region,departure,*,world=None):
        if self.active is not None or departure in self.used:raise ValueError("duplicate departure")
        if world is None:
            result=generate_region(seed,region,departure,sorted(self.pending))
        else:
            from regional_geography import generate_from_world
            if world["seed"]!=seed:raise ValueError("world seed mismatch")
            result=generate_from_world(world,region,departure,sorted(self.pending))
        from dungeon import attach_dungeon
        result=attach_dungeon(seed,result)
        self.active=result;self.used.add(departure);self.pending.clear();self.discovered.clear();self.late_objectives.clear()
        return deepcopy(result)
    def discover_quest(self,quest):
        if self.active is None:raise ValueError("no active expedition")
        self.discovered.add(quest)
        return deepcopy(self.active)
    def return_to_guild(self):
        if self.active is None:raise ValueError("no active expedition")
        self.active=None
