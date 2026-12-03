"""Preliminary independent trace contract, not a complete gameplay oracle."""
from jsonschema import Draft202012Validator

STATE = {"type":"object","required":["immunities","injuries","afflictions","capacities"],"properties":{
    "immunities":{"type":"array","items":{"type":"string"},"uniqueItems":True},
    "injuries":{"type":"object"}, "afflictions":{"type":"object"},
    "capacities":{"type":"object","minProperties":1,"additionalProperties":{"type":"number","minimum":0,"maximum":100}}
}}
EVENT = {"type":"object","required":["id","actor","kind","before","after"],"properties":{
    "id":{"type":"integer","minimum":0},"actor":{"type":"string","minLength":1},
    "kind":{"enum":["affliction","protection","damage","treatment","tick"]},
    "before":STATE,"after":STATE,"cause":{"type":"integer","minimum":0},
    "affliction":{"type":"string","minLength":1},"applied":{"type":"boolean"}
},"allOf":[{"if":{"properties":{"kind":{"const":"affliction"}}},"then":{"required":["affliction","applied"]}}]}
TRACE = {"type":"array","minItems":1,"items":EVENT}
Draft202012Validator.check_schema(TRACE)

def check_trace(events):
    if not Draft202012Validator(TRACE).is_valid(events):
        return [(-1,"MALFORMED_TRACE")]
    errors = []
    previous = {}
    seen = set()
    for i, e in enumerate(events):
        actor = e["actor"]
        before, after = e["before"], e["after"]
        if e["id"] in seen or (i and e["id"] <= events[i-1]["id"]):
            errors.append((i,"EVENT_ORDER"))
        if "cause" in e and e["cause"] not in seen:
            errors.append((i,"INVALID_CAUSE"))
        seen.add(e["id"])
        if actor in previous and previous[actor] != before:
            errors.append((i,"STATE_DISCONTINUITY"))
        if e["kind"] == "affliction" and e["affliction"] in before["immunities"]:
            a = e["affliction"]
            if e["applied"] or before["afflictions"].get(a) != after["afflictions"].get(a):
                errors.append((i,"IMMUNITY_BYPASS"))
        if e["kind"] == "protection":
            if before["injuries"] != after["injuries"]:
                errors.append((i,"PROTECTION_CHANGED_INJURY"))
            if before["afflictions"] != after["afflictions"]:
                errors.append((i,"PROTECTION_CHANGED_AFFLICTION"))
        previous[actor] = after
    return errors

def compare_replays(left, right):
    if check_trace(left) or check_trace(right):
        return ["INVALID_REPLAY"]
    return [] if left == right else ["REPLAY_DIVERGENCE"]

def compare_camps(left, right, actor_map):
    """Compare traces after explicit bijective actor relabeling."""
    if check_trace(left) or check_trace(right):
        return ["INVALID_REPLAY"]
    actors = {e["actor"] for e in left}
    targets = {e["actor"] for e in right}
    if set(actor_map) != actors or set(actor_map.values()) != targets or len(actor_map) != len(targets):
        return ["INVALID_ACTOR_MAP"]
    normalized = [dict(e, actor=actor_map[e["actor"]]) for e in left]
    return [] if normalized == right else ["CAMP_DIVERGENCE"]

# Optional strict physical profile for new experimental fixtures.
# Values are test representations, not adopted gameplay coefficients.
PHYSICAL = {"type":"object","required":["hp","anatomical_limits"],"properties":{
    "hp":{"type":"number","minimum":0},
    "anatomical_limits":{"type":"object","minProperties":1,"additionalProperties":{"type":"number","minimum":0,"maximum":100}}
}}
def check_physical_trace(events):
    errors = check_trace(events)
    if errors:
        return errors
    for i,e in enumerate(events):
        b,a=e["before"],e["after"]
        if any(not Draft202012Validator(PHYSICAL).is_valid(s) for s in (b,a)):
            errors.append((i,"MISSING_PHYSICAL_PROFILE"))
            continue
        for s in (b,a):
            if set(s["capacities"]) != set(s["anatomical_limits"]):
                errors.append((i,"FUNCTION_SET_MISMATCH"))
            elif any(v > s["anatomical_limits"][k] for k,v in s["capacities"].items()):
                errors.append((i,"ANATOMICAL_LIMIT_EXCEEDED"))
        if e["kind"] == "protection":
            if b["hp"] != a["hp"]:
                errors.append((i,"PROTECTION_CHANGED_HP"))
            if b["anatomical_limits"] != a["anatomical_limits"]:
                errors.append((i,"PROTECTION_CHANGED_ANATOMY"))
    return errors

def check_damage_fixture(events, expected_damage):
    """Check externally supplied damage expectations, not candidate-reported totals."""
    errors = check_physical_trace(events)
    if errors:
        return errors
    ids = {e["id"] for e in events}
    if not expected_damage or not set(expected_damage).issubset(ids):
        return [(-1,"INVALID_DAMAGE_EXPECTATIONS")]
    for i,e in enumerate(events):
        if e["id"] in expected_damage:
            amount = expected_damage[e["id"]]
            if type(amount) not in (int,float) or not 0 <= amount < float("inf"):
                errors.append((i,"INVALID_DAMAGE_EXPECTATION"))
            elif e["after"]["hp"] != max(0,e["before"]["hp"]-amount):
                errors.append((i,"DAMAGE_MISMATCH"))
    return errors

def check_control_fixture(opportunities, maximum_blocked):
    """Experimental threshold supplied by the test, not a gameplay rule."""
    if type(maximum_blocked) is not int or maximum_blocked < 0 or not isinstance(opportunities,list) or not opportunities or any(type(x) is not bool for x in opportunities):
        return ["INVALID_CONTROL_FIXTURE"]
    streak = 0
    for blocked in opportunities:
        streak = streak+1 if blocked else 0
        if streak > maximum_blocked:
            return ["CONTROL_STREAK_EXCEEDED"]
    return []

def check_treatment_fixture(events, expected):
    """External treatment expectations keyed by event id; no candidate imports."""
    errors = check_physical_trace(events)
    if errors:
        return errors
    treatments = {e["id"] for e in events if e["kind"] == "treatment"}
    if not treatments or set(expected) != treatments:
        return [(-1,"INCOMPLETE_TREATMENT_EXPECTATIONS")]
    for i,e in enumerate(events):
        if e["kind"] != "treatment":
            continue
        b,a=e["before"],e["after"]
        target=expected[e["id"]]
        fields=("control_memory","injuries","anatomical_limits","hp","afflictions")
        if not isinstance(target,dict) or set(target)!=set(fields):
            errors.append((i,"INVALID_TREATMENT_EXPECTATION"))
            continue
        if not isinstance(b.get("control_memory"),dict) or not isinstance(a.get("control_memory"),dict):
            errors.append((i,"MISSING_CONTROL_MEMORY"))
            continue
        for field in fields:
            if a[field]!=target[field]:
                errors.append((i,"TREATMENT_MISMATCH_"+field.upper()))
    return errors
