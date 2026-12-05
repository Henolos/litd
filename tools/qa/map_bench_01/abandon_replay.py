"""Build an abandonment candidate from an explicit physical witness.
No save is committed. Inputs must already satisfy the V1.5 schema.
"""
from state_replay import replay
def abandon(g,steps,*,campaign_id,prior=None):
    if not isinstance(campaign_id,str) or not campaign_id:raise ValueError("campaign")
    if prior is not None and prior.campaign_id!=campaign_id:raise ValueError("campaign mismatch")
    closures=set(prior.closures) if prior is not None else set()
    if g["expedition_id"] in closures:raise ValueError("closed")
    initial=None if prior is None else dict(resources=dict(prior.resources),discoveries=set(prior.discoveries),narrative=set(prior.narrative),world=set(prior.world),rewards=set(prior.rewards),context=set(g.get("initial_context",[])))
    r=replay(g,steps,initial)
    node=next(n for n in g["nodes"] if n["id"]==r["path"][-1])
    objectives=set(g["objectives"]);required=objectives-set(g.get("abandonable_objectives",[]))
    if not node.get("exit") or not node.get("allow_abandon") or not required<=r["objectives"] or objectives<=r["objectives"]:raise ValueError("abandonment forbidden")
    s=r["state"];refuge=node.get("refuge",{})
    for k,v in refuge.get("require_resources",{}).items():
        if s["resources"].get(k,0)<v:raise ValueError("refuge condition")
    for k,v in refuge.get("block_resources",{}).items():
        if s["resources"].get(k,0)>=v:raise ValueError("refuge condition")
    for k in ("discoveries","narrative","context","world"):
        if not set(refuge.get("require_"+k,[]))<=s[k] or set(refuge.get("block_"+k,[]))&s[k]:raise ValueError("refuge condition")
    if g.get("abandon_closes_expedition"):closures.add(g["expedition_id"])
    return dict(resources=tuple(sorted(s["resources"].items())),**{k:frozenset(s[k]) for k in ("discoveries","narrative","world","rewards")},campaign_id=campaign_id,closures=frozenset(closures))
