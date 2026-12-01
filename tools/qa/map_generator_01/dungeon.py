"""Experimental dungeon graph generated within the regional departure."""
import hashlib
from copy import deepcopy
def attach_dungeon(seed,result):
    result=deepcopy(result)
    g=result["graph"];site=result["roles"]["dungeon"]
    def rank(s):
        return hashlib.sha256(repr((seed,g["region_id"],g["expedition_id"],site,s)).encode()).hexdigest()
    roles=["entry","gallery","guardroom","ossuary","altar","cistern","archive","crossroads","prison","shrine","bridge","guardian","reliquary","side_exit","secret"]
    ids=dict(zip(roles,["d00"]+sorted([f"d{i:02}" for i in range(1,15)],key=rank)))
    nodes=[{"id":ids[r]} for r in roles]
    nodes[0]["exit"]=True
    nodes[4]["add_discoveries"]=["dungeon_hidden_route"]
    pool=[(roles[i],roles[i+1]) for i in range(13)]+[("entry","ossuary"),("gallery","altar"),("guardroom","cistern"),("ossuary","archive"),("altar","crossroads"),("cistern","prison"),("archive","shrine"),("crossroads","bridge"),("prison","guardian"),("shrine","reliquary"),("bridge","side_exit")]
    parent={r:r for r in roles}
    def root(a):
        while parent[a]!=a:a=parent[a]
        return a
    links=[];extra=[]
    for a,b in sorted(pool,key=lambda p:rank(repr(p))):
        x,y=root(a),root(b)
        if x!=y:parent[x]=y;links.append((a,b))
        else:extra.append((a,b))
    edges=[]
    for a,b in links+extra[:5]:
        edges.extend([{"from":ids[a],"to":ids[b]},{"from":ids[b],"to":ids[a]}])
    for a,b in [("altar","secret"),("secret","reliquary")]:
        edges.extend([{"from":ids[a],"to":ids[b],"require_discoveries":["dungeon_hidden_route"]},{"from":ids[b],"to":ids[a],"require_discoveries":["dungeon_hidden_route"]}])
    dg={"schema_version":5,"map_id":"dungeon:"+g["expedition_id"]+":"+site,"expedition_id":g["expedition_id"],"region_id":g["region_id"],"entry_id":ids["entry"],"nodes":nodes,"edges":edges,"objectives":[ids["reliquary"]]}
    exits={ids["entry"]:site}
    if int(rank("alternate-exit"),16)%2==0:
        target=result["roles"]["tower"]
        exits[ids["side_exit"]]=target
        next(n for n in nodes if n["id"]==ids["side_exit"])["exit"]=True
    result["dungeons"]={site:{"graph":dg,"roles":ids,"regional_site":site,"return_node":site,"exits":exits}}
    return result
def enter_dungeon(result,regional_node):
    return deepcopy(result["dungeons"][regional_node])
def exit_dungeon(dungeon,node):
    exits=dungeon.get("exits",{dungeon["graph"]["entry_id"]:dungeon["return_node"]})
    if node not in exits:raise ValueError("not a real exit")
    return exits[node]
