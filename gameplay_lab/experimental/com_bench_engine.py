"""Exploratory control-only engine. Parameters are hypotheses, not gameplay rules."""
from hashlib import sha256
from copy import deepcopy

CANDIDATES=("REF","A","B","C")
def draw(seed,event_id):
    return int.from_bytes(sha256(f"{seed}:{event_id}".encode()).digest()[:8],"big") / 2**64

def simulate(candidate,schedule,seed):
    if candidate not in CANDIDATES:
        raise ValueError("unknown candidate")
    active={}
    count=0
    streak=0
    protection=False
    journal=[]
    for turn,attacks in enumerate(schedule):
        attempts=[]
        for index,affliction in enumerate(attacks):
            roll=draw(seed,f"{turn}:{index}")
            probability=(1,.75,.5,.25,.1)[min(count,4)] if candidate=="A" else 1
            duration=(4,3,2,1,0)[min(count,4)] if candidate=="B" else 4
            applied=not protection and roll<probability and duration>0
            if applied:
                active[affliction]=max(active.get(affliction,0),duration)
            attempts.append(dict(affliction=affliction,draw=roll,applied=applied,duration=duration))
            count+=1
        blocked=bool(active) and not protection
        journal.append(dict(turn=turn,attempts=attempts,active=deepcopy(active),blocked=blocked,protection=protection))
        active={k:v-4 for k,v in active.items() if v>4}
        streak=streak+1 if blocked else 0
        protection=candidate=="C" and streak>=2
        if not blocked:
            count=0
    return journal
