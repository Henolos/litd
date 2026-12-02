"""Independent preliminary trace checks; no candidate transition imports."""
def check_trace(events):
    errors = []
    previous = {}
    for i, e in enumerate(events):
        try:
            actor = e["actor"]
            before, after = e["before"], e["after"]
            if actor in previous and previous[actor] != before:
                errors.append((i, "STATE_DISCONTINUITY"))
            if e["kind"] == "affliction":
                if e["affliction"] in before["immunities"] and e["applied"]:
                    errors.append((i, "IMMUNITY_BYPASS"))
            if e["kind"] == "protection":
                if before["injuries"] != after["injuries"]:
                    errors.append((i, "PROTECTION_CHANGED_INJURY"))
                if before["afflictions"] != after["afflictions"]:
                    errors.append((i, "PROTECTION_CHANGED_AFFLICTION"))
            for state in (before, after):
                for value in state["capacities"].values():
                    if type(value) not in (int, float) or not 0 <= value <= 100:
                        errors.append((i, "INVALID_CAPACITY"))
            previous[actor] = after
        except (KeyError, TypeError, AttributeError):
            errors.append((i, "MALFORMED_TRACE"))
    return errors

def compare_replays(left, right):
    return [] if left == right else ["REPLAY_DIVERGENCE"]
