"""Actual regional graph SVG exports, diagnostic only."""
import json,math
from pathlib import Path
from xml.sax.saxutils import escape
from world import generate
from geography import enrich
from regional_geography import generate_from_world
def render_before(result):
    g=result["graph"];roles=result["roles"]
    # Fixed role-based layout; graph topology is generated independently.
    coords=[(450,45),(450,120),(180,210),(450,210),(720,210),(180,320),(450,320),(720,320),(180,430),(450,430),(720,430),(450,550),(65,500)]
    pos=dict(zip(roles.values(),coords))
    colors={"forest":"#59745b","plain":"#a39970","mountain":"#81858b","wetland":"#567f80","coast":"#6a8da4"}
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="620" viewBox="0 0 900 620">','<rect width="900" height="620" fill="#222825"/>']
    seen=set()
    for e in g["edges"]:
        a,b=e["from"],e["to"];key=tuple(sorted((a,b)))
        if key in seen:continue
        seen.add(key);x,y=pos[a];xx,yy=pos[b]
        dash=' stroke-dasharray="6 6"' if e.get("require_discoveries") else ''
        parts.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="#b8af98" stroke-width="2"{dash}/>')
    for node,(x,y) in pos.items():
        color=colors.get(result["geography"]["node_biomes"][node],"#aaa")
        parts.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{color}" stroke="#e1d8c0" stroke-width="2"/>')
        label=escape(result["labels"][node])
        parts.append(f'<text x="{x}" y="{y+25}" fill="#eee7d8" font-size="12" text-anchor="middle">{label}</text>')
        if node in g["objectives"]:parts.append(f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="#e6bb58" stroke-width="2"/>')
    return "".join(parts)+"</svg>"
def render(result):
    from map_layout import layout
    g=result["graph"];l=layout(g);scale=36
    colors={"forest":"#59745b","plain":"#a39970","mountain":"#81858b","wetland":"#567f80","coast":"#6a8da4"}
    w,h=l["width"]*scale,l["height"]*scale
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',f'<rect width="{w}" height="{h}" fill="#222825"/>']
    secret={tuple(sorted((e["from"],e["to"]))) for e in g["edges"] if e.get("require_discoveries")}
    for key,path in l["routes"].items():
        points=" ".join(f"{x*scale},{y*scale}" for x,y in path)
        dash=' stroke-dasharray="6 6"' if key in secret else ''
        parts.append(f'<polyline points="{points}" fill="none" stroke="#222825" stroke-width="8" stroke-linejoin="round"/>')
        parts.append(f'<polyline points="{points}" fill="none" stroke="#b8af98" stroke-width="2" stroke-linejoin="round"{dash}/>')
    for node,(x,y) in l["positions"].items():
        x*=scale;y*=scale
        color=colors.get(result["geography"]["node_biomes"][node],"#aaa")
        parts.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{color}" stroke="#e1d8c0" stroke-width="2"/>')
        label=escape(result["labels"][node])
        parts.append(f'<text x="{x}" y="{y+25}" fill="#eee7d8" font-size="12" text-anchor="middle">{label}</text>')
        if node in g["objectives"]:parts.append(f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="#e6bb58" stroke-width="2"/>')
    return "".join(parts)+"</svg>"
def render_organic(result, consolidated=False):
    from organic_layout import choose,metrics,choose_consolidated,clearance
    g=result["graph"];b=result["geography"]["node_biomes"];raw=choose(g,b)
    xmin=min(x for x,y in raw.values());ymin=min(y for x,y in raw.values())
    scale=min(740/max(.001,max(x for x,y in raw.values())-xmin),460/max(.001,max(y for x,y in raw.values())-ymin))
    pos={k:(80+(x-xmin)*scale,65+(y-ymin)*scale) for k,(x,y) in raw.items()}
    if consolidated:pos=choose_consolidated(g,b)
    colors={"forest":"#59745b","plain":"#a39970","mountain":"#81858b","wetland":"#567f80","coast":"#6a8da4"}
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="620" viewBox="0 0 900 620">','<rect width="900" height="620" fill="#222825"/>']
    seen=set()
    for e in g["edges"]:
        a,c=e["from"],e["to"];key=tuple(sorted((a,c)))
        if key in seen:continue
        seen.add(key);x,y=pos[a];xx,yy=pos[c]
        dash=' stroke-dasharray="6 6"' if e.get("require_discoveries") else ''
        if consolidated:parts.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="#222825" stroke-width="8"/>')
        parts.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="#b8af98" stroke-width="2"{dash}/>')
    for node,(x,y) in pos.items():
        parts.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{colors.get(b[node],"#aaa")}" stroke="#e1d8c0" stroke-width="2"/>')
        if node in g["objectives"]:parts.append(f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="#e6bb58" stroke-width="2"/>')
        label=escape(result["labels"][node])
        if consolidated:
            parts.append(f'<text x="{x}" y="{y+25}" fill="#222825" stroke="#222825" stroke-width="4" font-size="12" text-anchor="middle">{label}</text>')
            parts.append(f'<text x="{x}" y="{y+25}" fill="#eee7d8" font-size="12" text-anchor="middle">{label}</text>')
        else:parts.append(f'<text x="{x}" y="{y+25}" fill="#eee7d8" font-size="12" text-anchor="middle">{label}</text>')
    m=metrics(g,pos,b)
    m["node_hits"],m["near_pairs"]=clearance(g,pos)
    old=dict(zip(result["roles"].values(),[(450,45),(450,120),(180,210),(450,210),(720,210),(180,320),(450,320),(720,320),(180,430),(450,430),(720,430),(450,550),(65,500)]))
    return "".join(parts)+"</svg>",{"v1":metrics(g,old,b) if set(old)==set(pos) else None,"v3":m,"v3_min_spacing":min(math.dist(pos[a],pos[c]) for a in pos for c in pos if a<c)}
if __name__=="__main__":
    out=Path("regional-previews");out.mkdir(exist_ok=True)
    for seed in ("litd-alpha","litd-beta","litd-gamma"):
        w=enrich(generate(seed,8));r=generate_from_world(w,w["regions"][0]["id"],"dep-01",["q1","q2"])
        (out/(seed+".json")).write_text(json.dumps(r,ensure_ascii=False,indent=2))
        (out/(seed+".svg")).write_text(render(r))
        (out/(seed+"-before.svg")).write_text(render_before(r))
        svg,comparison=render_organic(r)
        (out/(seed+"-organic.svg")).write_text(svg)
        (out/(seed+"-organic-metrics.json")).write_text(json.dumps(comparison))
        svg,comparison=render_organic(r,consolidated=True)
        (out/(seed+"-consolidated.svg")).write_text(svg)
        (out/(seed+"-consolidated-metrics.json")).write_text(json.dumps(comparison))
        from map_layout import layout
        l=layout(r["graph"])
        (out/(seed+"-metrics.json")).write_text(json.dumps({k:l[k] for k in ("shared_segments","shared_vertices")}))
