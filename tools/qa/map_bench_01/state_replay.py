"""Independent replay of explicit original edge indices; never infer ambiguous edges."""
from copy import deepcopy
KINDS=("discoveries","narrative","context","world")
def replay(g,steps,initial=None):
    nodes={n["id"]:n for n in g["nodes"]}
    if len(nodes)!=len(g["nodes"]):raise ValueError("duplicate node")
    state=deepcopy(initial) if initial is not None else {"resources":dict(g.get("initial_resources",{})),**{k:set(g.get("initial_"+k,[])) for k in KINDS},"rewards":set()}
    seen=set()
    def apply(obj):
        inv=state["resources"]; rewards=state["rewards"]; rid=obj.get("reward_id")
        paid=rid is not None and rid in rewards
        cost={} if obj.get("cost_once") and paid else obj.get("remove_resources",{})
        if any(inv.get(k,0)<v for k,v in obj.get("require_resources",{}).items()) or any(inv.get(k,0)>=v for k,v in obj.get("block_resources",{}).items()) or any(inv.get(k,0)<v for k,v in cost.items()):raise ValueError("resource condition")
        for k in KINDS:
            if not set(obj.get("require_"+k,[]))<=state[k] or set(obj.get("block_"+k,[]))&state[k]:raise ValueError("state condition")
        for k,v in cost.items():inv[k]-=v
        if not paid:
            for k,v in obj.get("add_resources",{}).items():inv[k]=inv.get(k,0)+v
            for k in KINDS:
                state[k].difference_update(obj.get("remove_"+k,[]));state[k].update(obj.get("add_"+k,[]))
            if rid is not None:rewards.add(rid)
        state["resources"]={k:v for k,v in inv.items() if v>0}
    def arrive(p):
        if p not in seen:apply(nodes[p]);seen.add(p)
    p=g["entry_id"];arrive(p);path=[p]
    for i in steps:
        if type(i) is not int or not 0<=i<len(g["edges"]):raise ValueError("edge index")
        e=g["edges"][i]
        if e["from"]!=p or e["to"] not in nodes:raise ValueError("edge direction")
        apply(e);p=e["to"];arrive(p);path.append(p)
    return {"path":path,"state":state,"objectives":set(g["objectives"])&seen}
