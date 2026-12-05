"""Diagnostic exports of actual dungeon graphs, not production artwork."""
import json
from pathlib import Path
from region import generate_region
from dungeon import attach_dungeon
from regional_preview import render_organic
LABELS=["Entrée","Galerie","Salle de garde","Ossuaire","Autel","Citerne","Archives","Carrefour","Prison","Sanctuaire","Pont","Gardien","Reliquaire","Issue potentielle","Secret"]
def preview(seed):
    r=attach_dungeon(seed,generate_region(seed,"region-01","dep-01",["q1","q2"]))
    d=r["dungeons"][r["roles"]["dungeon"]]
    result={**d,"labels":dict(zip(d["roles"].values(),LABELS)),"geography":{"node_biomes":{n["id"]:"mountain" for n in d["graph"]["nodes"]}}}
    # Regional renderer assumes 13 roles for V1 metrics, so use its organic
    # renderer only after supplying a generic baseline in that function.
    return result
if __name__=="__main__":
    out=Path("dungeon-previews");out.mkdir(exist_ok=True)
    for seed in ("litd-alpha","litd-beta","litd-gamma"):
        r=preview(seed)
        svg,m=render_organic(r,consolidated=True)
        (out/(seed+".svg")).write_text(svg)
        (out/(seed+".json")).write_text(json.dumps(r,ensure_ascii=False,indent=2))
        (out/(seed+"-metrics.json")).write_text(json.dumps(m))
