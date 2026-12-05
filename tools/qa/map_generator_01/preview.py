import json
from pathlib import Path
from world import generate
from geography import enrich
def render(g):
    rs=g["regions"]; xs=[r["position"][0] for r in rs];ys=[r["position"][1] for r in rs]
    pos={r["id"]:((r["position"][0]-min(xs))*64+40,(r["position"][1]-min(ys))*64+40) for r in rs}
    w=(max(xs)-min(xs)+1)*64+16;h=(max(ys)-min(ys)+1)*64+16
    colors={"forest":"#49654c","plain":"#8a805d","mountain":"#777c80","wetland":"#4c6860"}
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#263e4b"/>']
    for r in rs:
        x,y=pos[r["id"]];s.append(f'<rect x="{x-32}" y="{y-32}" width="64" height="64" fill="{colors[r["dominant_biome"]]}" stroke="#b1ae9c"/>')
    for a,b in g["connections"]:
        x,y=pos[a];u,v=pos[b];s.append(f'<path d="M{x} {y}L{u} {v}" stroke="#d4c9a9" stroke-width="2"/>')
    for route in g["rivers"]:
        points=" ".join(f"{pos[a][0]},{pos[a][1]}" for a in route)
        s.append(f'<polyline points="{points}" fill="none" stroke="#81c5e0" stroke-width="5"/>')
    for r in rs:
        x,y=pos[r["id"]];s.append(f'<text x="{x}" y="{y-8}" text-anchor="middle" fill="white" font-size="10">{r["id"][-2:]}</text>')
    return "".join(s)+"</svg>"
if __name__=="__main__":
    out=Path("world-previews");out.mkdir(exist_ok=True)
    for seed in ("litd-alpha","litd-beta","litd-gamma"):
        g=enrich(generate(seed,32))
        (out/(seed+".json")).write_text(json.dumps(g,indent=2))
        (out/(seed+".svg")).write_text(render(g))
        print(seed,len(g["regions"]),len(g["connections"]),len(g["rivers"]))
