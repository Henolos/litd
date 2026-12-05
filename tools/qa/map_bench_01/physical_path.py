"""Conservative physical witness expansion. Conditional witnesses fail closed.
This is a topology verifier, not a gameplay-state replay engine.
"""
from collections import deque
def mapping(g):
    protected=set(g["objectives"])|set(g.get("optional_objectives",[]))|{g["entry_id"]}
    neutral={n["id"] for n in g["nodes"] if set(n)=={"id"}}-protected
    pure={(e["from"],e["to"]) for e in g["edges"] if set(e)=={"from","to"}}
    adj={n:[] for n in neutral}
    for a,b in sorted(pure):
        if a in neutral and b in neutral and (b,a) in pure:adj[a].append(b)
    m={n["id"]:n["id"] for n in g["nodes"]}
    seen=set()
    for a in sorted(neutral):
        if a in seen:continue
        q=[a];seen.add(a)
        for x in q:
            m[x]=a
            for y in adj[x]:
                if y not in seen:seen.add(y);q.append(y)
    return m
def expand(g,path):
    m=mapping(g)
    if not path or path[0]!=g["entry_id"]:raise ValueError("entry")
    current=path[0];out=[current]
    pure={(e["from"],e["to"]) for e in g["edges"] if set(e)=={"from","to"}}
    def inside(a,b):
        q=deque([(a,[a])]);seen={a}
        while q:
            x,p=q.popleft()
            if x==b:return p
            for u,v in sorted(pure):
                if u==x and v not in seen and m[v]==m[a] and (v,u) in pure:
                    seen.add(v);q.append((v,p+[v]))
        raise ValueError("disconnected sector")
    for a,b in zip(path,path[1:]):
        if m[current]!=a:raise ValueError("sector mismatch")
        options=[e for e in g["edges"] if m[e["from"]]==a and m[e["to"]]==b]
        if not options or any(set(e)!={"from","to"} for e in options):
            raise ValueError("conditional or ambiguous transition")
        e=sorted(options,key=lambda e:(e["from"],e["to"]))[0]
        out.extend(inside(current,e["from"])[1:]);current=e["to"];out.append(current)
    return out
