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
	print("MAP_PLAYTEST_OK")
	quit(0)
