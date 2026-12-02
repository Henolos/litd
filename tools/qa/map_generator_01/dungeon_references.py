"""Versioned experimental location references; no gameplay state or storage ownership."""
import json
def reference(campaign,region,departure,map_id,node,kind="location",slot=""):
    fields=(campaign,region,departure,map_id,node,kind,slot)
    if any(type(x) is not str or not x for x in fields[:-1]) or type(slot) is not str:
        raise ValueError("invalid reference")
    if kind not in {"location","mechanism","encounter","reward","resource","objective"}:
        raise ValueError("unknown kind")
    if (kind=="location") != (slot==""):
        raise ValueError("invalid slot")
    return json.dumps([1,*fields],ensure_ascii=True,separators=(",",":"))
def catalog(campaign,result):
    refs={}
    for site,d in sorted(result.get("dungeons",{}).items()):
        g=d["graph"]
        if site not in {n["id"] for n in result["graph"]["nodes"]} or d["regional_site"]!=site or any(g[k]!=result["graph"][k] for k in ("region_id","expedition_id")):
            raise ValueError("invalid dungeon binding")
        if g["map_id"] in refs:raise ValueError("duplicate map")
        nodes=[n["id"] for n in g["nodes"]]
        if len(set(nodes))!=len(nodes):raise ValueError("duplicate node")
        refs[g["map_id"]]={n:reference(campaign,g["region_id"],g["expedition_id"],g["map_id"],n) for n in nodes}
    return refs
def element_reference(campaign,result,map_id,node,kind,slot):
    if node not in catalog(campaign,result).get(map_id,{}):
        raise ValueError("unknown location")
    g=result["graph"]
    return reference(campaign,g["region_id"],g["expedition_id"],map_id,node,kind,slot)
