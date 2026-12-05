"""Deterministic diagnostic layout; independent of gameplay graph."""
import math,heapq
def layout(graph):
    ids=sorted(n["id"] for n in graph["nodes"])
    if len(ids)!=len(set(ids)) or not ids:raise ValueError("invalid nodes")
    cols=math.ceil(math.sqrt(len(ids)*1.5))
    # Separate node/label rectangles with routing corridors.
    pos={n:(4+8*(i%cols),4+6*(i//cols)) for i,n in enumerate(ids)}
    width=8*cols+2;height=6*math.ceil(len(ids)/cols)+3
    blocked=set()
    for x,y in pos.values():
        blocked.update((a,b) for a in range(x-2,x+3) for b in range(y-1,y+3))
    routes={};occupied={};vertices={}
    for e in graph["edges"]:
        a,b=e["from"],e["to"]
        if a==b:raise ValueError("self loop unsupported")
        key=tuple(sorted((a,b)))
        if key in routes:continue
        start,end=pos[key[0]],pos[key[1]]
        # Route out of the top of each node; other node/label boxes are forbidden.
        s=(start[0],start[1]-2);t=(end[0],end[1]-2)
        queue=[(0,0,s)];dist={s:0};parent={}
        while queue:
            _,cost,p=heapq.heappop(queue)
            if cost!=dist[p]:continue
            if p==t:break
            for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
                q=(p[0]+dx,p[1]+dy)
                if not(0<=q[0]<width and 0<=q[1]<height) or q in blocked:continue
                segment=tuple(sorted((p,q)))
                nc=cost+1+30*occupied.get(segment,0)+5*vertices.get(q,0)
                if nc<dist.get(q,math.inf):
                    dist[q]=nc;parent[q]=p
                    heapq.heappush(queue,(nc+abs(q[0]-t[0])+abs(q[1]-t[1]),nc,q))
        if t not in dist:raise ValueError("no route")
        path=[t]
        while path[-1]!=s:path.append(parent[path[-1]])
        core=list(reversed(path))
        for p,q in zip(core,core[1:]):
            segment=tuple(sorted((p,q)));occupied[segment]=occupied.get(segment,0)+1
        for p in core:vertices[p]=vertices.get(p,0)+1
        routes[key]=[start]+core+[end]
    return {"positions":pos,"routes":routes,"width":width,"height":height,"shared_segments":sum(v-1 for v in occupied.values()),"shared_vertices":sum(v-1 for v in vertices.values())}
