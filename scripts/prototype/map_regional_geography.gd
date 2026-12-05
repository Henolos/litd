extends RefCounted
const Region = preload("res://scripts/prototype/map_region_generator.gd")

static func generate_from_world(world: Dictionary, region_id: String, departure: String, quests: Variant) -> Dictionary:
	var matches: Array = []
	for r in world["regions"]:
		if r["id"] == region_id:
			matches.append(r)
	if matches.size() != 1:
		return {}
	var r: Dictionary = matches[0]
	var palette: Array = []
	for biome in r["biomes"]:
		if not palette.has(biome):
			palette.append(biome)
	var dominant: String = r["dominant_biome"]
	if palette.size() < 2 or not palette.has(dominant):
		return {}
	var result := Region.generate(world["seed"],region_id,departure,quests)
	if result.is_empty():
		return {}
	var ranked := func(a,b): return Region.rank(world["seed"],region_id,departure,a) < Region.rank(world["seed"],region_id,departure,b)
	var roles: Array = result["roles"].keys()
	roles.sort_custom(ranked)
	var others := palette.duplicate()
	others.erase(dominant)
	others.sort_custom(ranked)
	var biomes := {}
	for i in range(roles.size()):
		biomes[result["roles"][roles[i]]] = dominant if i < 7 else others[(i-7)%others.size()]
	result["geography"] = {"region_id":region_id,"dominant_biome":dominant,"node_biomes":biomes,"elevation":r["elevation"],"moisture":r["moisture"],"coastal":r["coastal"],"world_position":r["position"].duplicate(true)}
	var names := {"forest":"Forêt","plain":"Plaine","mountain":"Montagne","wetland":"Marais","coast":"Littoral"}
	var labels := {"entry":"Départ de la Guilde","gate":"Porte","forest":"Lieu de collecte","bridge":"Passage","village":"Village","altar":"Autel","crossroads":"Carrefour","marsh":"Lieu de collecte","pagoda":"Ruines","dungeon":"Sanctuaire","tower":"Tour","exit_gate":"Porte ancienne","secret":"Sentier oublié"}
	var display := {}
	for role in result["roles"]:
		var node: String = result["roles"][role]
		display[node] = labels[role]+" — "+names.get(biomes[node],biomes[node])
	result["labels"] = display
	return result
