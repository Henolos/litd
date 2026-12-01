"""Actual regional graph SVG exports, diagnostic only."""
import json,math
from pathlib import Path
from xml.sax.saxutils import escape
from world import generate
from geography import enrich
from regional_geography import generate_from_world
def render(result):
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
if __name__=="__main__":
    out=Path("regional-previews");out.mkdir(exist_ok=True)
    for seed in ("litd-alpha","litd-beta","litd-gamma"):
        w=enrich(generate(seed,8));r=generate_from_world(w,w["regions"][0]["id"],"dep-01",["q1","q2"])
        (out/(seed+".json")).write_text(json.dumps(r,ensure_ascii=False,indent=2))
        (out/(seed+".svg")).write_text(render(r))
