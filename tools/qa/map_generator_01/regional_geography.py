"""Attach regional presentation metadata to an existing world snapshot."""
from copy import deepcopy
import hashlib
from region import generate_region
def generate_from_world(world,region_id,departure,quests):
    matches=[r for r in world["regions"] if r["id"]==region_id]
    if len(matches)!=1:raise ValueError("unknown or ambiguous region")
    r=matches[0]
    palette=list(dict.fromkeys(r["biomes"]))
    dominant=r["dominant_biome"]
    if len(palette)<2 or dominant not in palette:raise ValueError("invalid regional palette")
    result=generate_region(world["seed"],region_id,departure,quests)
    def rank(s):return hashlib.sha256((world["seed"]+"\0"+region_id+"\0"+departure+"\0"+s).encode()).hexdigest()
    roles=sorted(result["roles"],key=rank)
    others=sorted(set(palette)-{dominant},key=rank)
    # Strict majority for the playtest only, not a production biome ratio.
    biomes={result["roles"][role]:dominant if i<7 else others[(i-7)%len(others)] for i,role in enumerate(roles)}
    result["geography"]={"region_id":region_id,"dominant_biome":dominant,"node_biomes":biomes,"elevation":r["elevation"],"moisture":r["moisture"],"coastal":r["coastal"],"world_position":deepcopy(r["position"])}
    # Functional role stays independent of biome-specific display names.
    names={"forest":"Forêt","plain":"Plaine","mountain":"Montagne","wetland":"Marais","coast":"Littoral"}
    labels={"entry":"Départ de la Guilde","gate":"Porte","forest":"Lieu de collecte","bridge":"Passage","village":"Village","altar":"Autel","crossroads":"Carrefour","marsh":"Lieu de collecte","pagoda":"Ruines","dungeon":"Sanctuaire","tower":"Tour","exit_gate":"Porte ancienne","secret":"Sentier oublié"}
    result["labels"]={node:labels[role]+" — "+names.get(biomes[node],biomes[node]) for role,node in result["roles"].items()}
    return result
