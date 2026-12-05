extends RefCounted
const Region = preload("res://scripts/prototype/map_region_generator.gd")
const Geography = preload("res://scripts/prototype/map_regional_geography.gd")
var active: Variant = null
var used := {}
var pending := {}
var discovered := {}
var late_objectives := {}

func accept_at_guild(quest: Variant) -> bool:
	if active != null or not quest is String or quest.is_empty():
		return false
	pending[quest] = true
	return true

func depart(seed: String, region: String, departure: String, attach_dungeon: Callable, world: Variant = null) -> Dictionary:
	if active != null or used.has(departure) or not attach_dungeon.is_valid():
		return {}
	var quests := pending.keys()
	quests.sort()
	var result: Dictionary
	if world == null:
		result = Region.generate(seed,region,departure,quests)
	else:
		if not world is Dictionary or world.get("seed") != seed:
			return {}
		result = Geography.generate_from_world(world,region,departure,quests)
	if result.is_empty():
		return {}
	var attached: Variant = attach_dungeon.call(seed,result.duplicate(true))
	if not attached is Dictionary or attached.is_empty() or not attached.has("dungeons"):
		return {}
	active = attached.duplicate(true)
	used[departure] = true
	pending.clear()
	discovered.clear()
	late_objectives.clear()
	return active.duplicate(true)

func discover_quest(quest: String) -> Dictionary:
	if active == null:
		return {}
	discovered[quest] = true
	return active.duplicate(true)

func return_to_guild() -> bool:
	if active == null:
		return false
	active = null
	return true
