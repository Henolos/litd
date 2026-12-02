"""Export one coherent, generated playtest bundle; not a runtime generator."""
import json
from pathlib import Path
from world import generate
from geography import enrich
from regional_geography import generate_from_world
from dungeon import attach_dungeon
from organic_layout import choose_consolidated

def build():
    world=enrich(generate("litd-alpha",8))
    region=attach_dungeon(world["seed"],generate_from_world(world,world["regions"][0]["id"],"dep-01",["q1","q2"]))
    region["positions"]=choose_consolidated(region["graph"],region["geography"]["node_biomes"])
    for dungeon in region["dungeons"].values():
        dungeon["positions"]=choose_consolidated(dungeon["graph"],{})
    return {"version":1,"status":"generated_playtest_fixture","world":world,"region":region}

if __name__=="__main__":
    target=Path("data/prototypes/generated_map_playtest.json")
    target.write_text(json.dumps(build(),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
