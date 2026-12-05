extends SceneTree
const Generator = preload("res://scripts/prototype/map_world_generator.gd")

func _initialize() -> void:
	var cases: Variant = JSON.parse_string(FileAccess.get_file_as_string("res://data/prototypes/world_native_reference.json"))
	if not cases is Array or cases.size() != 100:
		push_error("WORLD_NATIVE_FAIL missing reference corpus")
		quit(1)
		return
	for expected in cases:
		var actual := Generator.generate(expected["seed"], expected["regions"].size())
		# Normalize numeric representation through JSON before structural comparison.
		var normalized: Variant = JSON.parse_string(JSON.stringify(actual))
		if normalized != expected:
			push_error("WORLD_NATIVE_FAIL seed=%s count=%d" % [expected["seed"], expected["regions"].size()])
			for key in expected:
				if normalized.get(key) != expected[key]:
					print("WORLD_DIFF ", key, " expected=", expected[key], " actual=", normalized.get(key))
			quit(1)
			return
		if Generator.generate(expected["seed"], expected["regions"].size()) != actual:
			push_error("WORLD_NATIVE_FAIL nondeterministic")
			quit(1)
			return
	if not Generator.generate("",8).is_empty() or not Generator.generate("x",2).is_empty() or not Generator.generate("x",33).is_empty():
		push_error("WORLD_NATIVE_FAIL invalid input")
		quit(1)
		return
	print("WORLD_NATIVE_OK 100/100")
	quit(0)
