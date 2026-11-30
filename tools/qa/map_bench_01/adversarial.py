"""60 deterministic adversarial graph cases; differential qualification, not certification."""
import json
from pathlib import Path
def make(family,i):
    # Vary corridor length, preserve explicit semantic expectations.
    neutral=[f"n{j}" for j in range(i+2)]
    nodes=[{"id":"entry","exit":True},{"id":"goal"}]+[{"id":n} for n in neutral]
    edges=[]
    def link(a,b,**kw):edges.append(dict({"from":a,"to":b},**kw))
    def pair(a,b):link(a,b);link(b,a)
    chain=["entry"]+neutral+["goal"]
    for a,b in zip(chain,chain[1:]):pair(a,b)
    g=dict(schema_version=5,map_id=f"{family}_{i}",expedition_id=f"{family}_{i}",region_id="adversarial",entry_id="entry",nodes=nodes,edges=edges,objectives=["goal"])
    expected="valid"
    a,b=neutral[0],neutral[-1]
    if family=="one_way":
        edges.remove({"from":b,"to":neutral[-2]})
        if i%2==0:
            edges.remove({"from":"goal","to":b});expected="invalid"
        else:link("goal","entry")
    elif family=="resource":
        nodes[2]["add_resources"]={"key":1}
        edges[-2]["remove_resources"]={"key":1}
        edges[-2]["reward_id"]="door";edges[-2]["cost_once"]=True
    elif family=="shared_reward":
        nodes[2].update(reward_id="shared",add_resources={"coin":1})
        nodes[-1].update(reward_id="shared",add_resources={"coin":2})
    elif family=="objectives":
        g["objectives"]=["goal",a,b]
    elif family=="secret":
        nodes[2]["add_discoveries"]=["secret"]
        edges[-2]["require_discoveries"]=["secret"]
    elif family=="world":
        nodes[2]["add_world"]=["scar"]
        nodes[-1]["remove_world"]=["scar"]
    elif family=="deadlock":
        nodes.append({"id":"trap"});link(a,"trap");expected="invalid"
    elif family=="abandon":
        g["abandonable_objectives"]=["goal"]
        g["abandon_closes_expedition"]=True
        nodes[0]["allow_abandon"]=True
    elif family=="multiquest":
        nodes.extend([{"id":"q1"},{"id":"q2"}]);pair(a,"q1");pair(b,"q2")
        g["objectives"]=["goal","q1","q2"]
    elif family=="campaign":
        # Explicit bootstrap data; cross-campaign prior tests require a separate harness.
        g["initial_world"]=[f"campaign_marker_{i}"]
        edges[-2]["require_world"]=[f"campaign_marker_{i}"]
    elif family=="diagnostic":
        nodes.append({"id":"trap","require_resources":{"missing":1}})
        link(b,"trap");expected="invalid"
    elif family=="dense":
        for j in range(i+2):
            nodes[2+j]["add_resources"]={f"token{j}":1}
            nodes[2+j]["reward_id"]=f"reward{j}"
        for n in neutral:pair(n,"entry")
    return {"id":g["map_id"],"expected":expected,"graph":g}
families=("one_way","resource","shared_reward","objectives","secret","world","deadlock","abandon","multiquest","campaign","diagnostic","dense")
cases=[make(f,i) for f in families for i in range(5)]
assert len(cases)==60 and len({c["id"] for c in cases})==60
Path(__file__).with_name("adversarial-fixtures.json").write_text(json.dumps({"cases":cases},indent=2)+"\n")
