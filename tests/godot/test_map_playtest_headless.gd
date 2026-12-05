extends SceneTree
const Loop = preload("res://scripts/prototype/litd1_node_map_loop.gd")
func _initialize() -> void:
	call_deferred("run")
func check(ok: bool, label: String) -> bool:
	if not ok:
		push_error("MAP_FAIL "+label)
		quit(1)
		return false
	print("MAP_PASS "+label)
	return true
func run() -> void:
	var game = Loop.new()
	root.add_child(game)
	if not check(not game.generated.is_empty(),"fixture loaded"): return
	if not check(game.start_expedition() and game.nodes_by_id.size()==13,"regional start"): return
	var start: String = game.current_node_id
	var snapshot: Dictionary = game._map_state()
	var bundle: Dictionary = game.generated.duplicate(true)
	game._toggle_world()
	if not check(game.world_view and game._graph_view.visible_ids.size()==8,"world overview"): return
	if not check(not game.select_node(game.available_node_ids()[0]),"world cannot travel"): return
	game._toggle_world()
	if not check(not game.world_view and game._map_state()==snapshot and game.generated==bundle,"world consultation preserves state"): return
	var allowed: Array = game.available_node_ids()
	var forbidden := ""
	for id in game.nodes_by_id:
		if id != start and not allowed.has(id):
			forbidden = id
			break
	if not check(not forbidden.is_empty() and not game.select_node(forbidden) and game.current_node_id==start,"no teleport"): return
	var secret: String = game.active_map["roles"]["secret"]
	if not check(not game._graph_view.visible_ids.has(secret),"secret hidden"): return
	var next: String = allowed[0]
	if not check(game.select_node(next) and game.current_node_id==next,"adjacent move"): return
	game.free()
	game = Loop.new()
	root.add_child(game)
	if not check(game.start_expedition(),"second start"): return
	var site: String = game.active_map["roles"]["dungeon"]
	var altar: String = game.active_map["roles"]["altar"]
	if not check(walk(game,altar),"reach altar"): return
	if not check(game.discoveries.has("hidden_route"),"secret discovery"): return
	if not check(walk(game,site),"reach dungeon"): return
	game._change_map()
	if not check(game.nodes_by_id.size()==15 and game.active_site==site,"dungeon entry"): return
	var dungeon_snapshot: Dictionary = game._map_state()
	game._toggle_world()
	game._toggle_world()
	if not check(game.active_site==site and game._map_state()==dungeon_snapshot,"world consultation from dungeon"): return
	var entry: String = game.current_node_id
	var before: Dictionary = game.active_map.duplicate(true)
	var dungeon_altar: String = game.active_map["roles"]["altar"]
	if not check(walk(game,dungeon_altar),"dungeon altar"): return
	if not check(game.discoveries.has("dungeon_hidden_route"),"dungeon discovery"): return
	if not check(walk(game,entry),"physical return"): return
	game._change_map()
	if not check(game.current_node_id==site and game.active_site.is_empty(),"regional return"): return
	game._change_map()
	if not check(game.active_map==before and game.visited_node_ids.has(dungeon_altar) and game.discoveries.has("dungeon_hidden_route"),"dungeon state retained"): return
	game.free()
	print("MAP_PLAYTEST_OK")
	quit(0)

func walk(game, target: String) -> bool:
	var queue: Array = [[game.current_node_id]]
	var seen: Dictionary = {game.current_node_id:true}
	var path: Array = []
	while not queue.is_empty():
		var candidate: Array = queue.pop_front()
		if candidate.back()==target:
			path=candidate
			break
		for edge in game.active_map["graph"]["edges"]:
			if edge["from"]!=candidate.back() or edge.has("require_discoveries") or seen.has(edge["to"]):
				continue
			seen[edge["to"]]=true
			queue.append(candidate+[edge["to"]])
	if path.is_empty(): return false
	for id in path.slice(1):
		if not game.select_node(id): return false
		for i in range(40):
			if game.phase!="combat": break
			for j in range(game.enemies.size()):
				if game.select_target(j):
					game.attack()
					break
		if game.phase=="node_complete": game.return_to_map()
		if game.phase!="map": return false
	return true
