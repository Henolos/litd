"""Bounded witness search on original edges, constrained by contracted node path."""
from collections import deque
from physical_path import mapping
from state_replay import replay
def reconstruct(g,path,limit=10000, *, target=None, initial=None):
    m=mapping(g)
    if not path or path[0]!=g["entry_id"]:raise ValueError("entry")
    q=deque([(0,[],g["entry_id"])])
    visited=set();count=0
    while q:
        i,steps,p=q.popleft()
        try:r=replay(g,steps,initial)
        except ValueError:continue
        s=r["state"]
        key=(i,p,tuple(sorted(s["resources"].items())),tuple((k,tuple(sorted(v))) for k,v in sorted(s.items()) if k!="resources"),frozenset(r["path"]))
        if key in visited:continue
        visited.add(key);count+=1
        if count>limit:raise ValueError("witness budget")
        if i==len(path)-1:
            if target is None or s==target:return steps,r
            continue
        for j,e in enumerate(g["edges"]):
            if e["from"]!=p:continue
            a,b=m[p],m[e["to"]]
            if b==path[i+1]:q.append((i+1,steps+[j],e["to"]))
            elif a==b and set(e)=={"from","to"}:q.append((i,steps+[j],e["to"]))
    raise ValueError("no feasible witness")
