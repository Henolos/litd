extends Control
## Presentation only: the owning prototype decides whether travel is allowed.
signal node_selected(node_id: String)
var graph: Dictionary = {}
var positions: Dictionary = {}
var labels: Dictionary = {}
var visible_ids: Array = []
var allowed_ids: Array = []
var discoveries: Array = []
var current_id := ""
var zoom := 1.0
var pan := Vector2.ZERO

func configure(data: Dictionary, coords: Dictionary, names: Dictionary, shown: Array, allowed: Array, found: Array, current: String) -> void:
	graph = data.duplicate(true)
	positions = coords.duplicate(true)
	labels = names.duplicate(true)
	visible_ids = shown.duplicate()
	allowed_ids = allowed.duplicate()
	discoveries = found.duplicate()
	current_id = current
	clip_contents = true
	queue_redraw()

func point(id: String) -> Vector2:
	var p: Array = positions[id]
	return (Vector2(float(p[0]), float(p[1])) - Vector2(450,310)) * zoom * minf(size.x / 900.0,size.y / 620.0) + size / 2.0 + pan

func edge_visible(edge: Dictionary) -> bool:
	if not visible_ids.has(edge["from"]) or not visible_ids.has(edge["to"]):
		return false
	for requirement in edge.get("require_discoveries", []):
		if not discoveries.has(requirement):
			return false
	return true

func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO,size),Color("191b1d"))
	for edge in graph.get("edges", []):
		if edge_visible(edge) and positions.has(edge["from"]) and positions.has(edge["to"]):
			draw_line(point(edge["from"]),point(edge["to"]),Color("9e9786"),2.0,true)
	for id in visible_ids:
		if not positions.has(id):
			continue
		var p := point(id)
		var color := Color("b5a16d") if id == current_id else Color("8c9b83") if allowed_ids.has(id) else Color("66686a")
		draw_circle(p,9.0,color)
		draw_arc(p,11.0,0.0,TAU,32,Color("d4cbb6"),1.5,true)
		var font := get_theme_default_font()
		var label := String(labels.get(id,id))
		var width := font.get_string_size(label,HORIZONTAL_ALIGNMENT_LEFT,-1,12).x
		draw_string(font,p+Vector2(-width/2.0,25),label,HORIZONTAL_ALIGNMENT_LEFT,-1,12,Color("e8dfc9"))

func _gui_input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.pressed:
		if event.button_index == MOUSE_BUTTON_WHEEL_UP or event.button_index == MOUSE_BUTTON_WHEEL_DOWN:
			var old := zoom
			zoom = clampf(zoom * (1.15 if event.button_index == MOUSE_BUTTON_WHEEL_UP else 1.0/1.15),0.6,3.0)
			pan = event.position-size/2.0-(event.position-size/2.0-pan)*zoom/old
			queue_redraw()
			accept_event()
		elif event.button_index == MOUSE_BUTTON_LEFT:
			var nearest := ""
			var distance := 16.0
			for id in visible_ids:
				if positions.has(id) and allowed_ids.has(id):
					var d := point(id).distance_to(event.position)
					if d < distance:
						distance = d
						nearest = id
			if not nearest.is_empty():
				node_selected.emit(nearest)
				accept_event()
	elif event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_MIDDLE:
		pan += event.relative
		queue_redraw()
		accept_event()
