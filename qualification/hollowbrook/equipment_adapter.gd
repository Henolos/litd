extends Node
## Temporary adapter experiment only; none of these item ids or slot counts are game data.

const SLOT_MAP := {
	&"armor": &"body",
	&"helmet": &"head",
	&"gloves": &"hands",
	&"leggings": &"legs",
	&"boots": &"feet",
	&"necklace": &"amulet",
	&"ring": &"ring",
}
const BENCH_ITERATIONS := 1000
const BENCH_BATCHES := 5

var failed := false


func _ready() -> void:
	_run.call_deferred()


func _run() -> void:
	var database := IKItemDatabase.new()
	var canonical_slot_ids: Array[StringName] = []
	for category: StringName in SLOT_MAP:
		canonical_slot_ids.append(SLOT_MAP[category])
		var definition := IKItemDefinition.new()
		definition.id = StringName("fixture_%s" % category)
		definition.display_name = "Prototype %s" % category
		definition.max_stack = 1
		definition.category = &"fixture"
		definition.equip_slot = SLOT_MAP[category]
		definition.grid_size = Vector2i.ONE
		definition.properties = {} # No LITD numerical combat modifiers are invented.
		database.add_item(definition)
	for i in 5:
		var material := IKItemDefinition.new()
		material.id = StringName("fixture_material_%d" % i)
		material.max_stack = 1
		material.grid_size = Vector2i.ONE
		database.add_item(material)
	_check("fixture item database valid", database.validate().is_empty())

	var bag := IKContainer.create_grid(&"litd_proto_bag", 4, 3, database)
	var equipment := IKEquipment.new()
	equipment.database = database
	equipment.slot_types = canonical_slot_ids
	var equip_container := equipment.container
	_check("12-cell grid and seven mapped slot classes", bag.size() == 12 and equipment.slot_types.size() == 7)
	for category: StringName in SLOT_MAP:
		var id := StringName("fixture_%s" % category)
		_check("add fixture " + String(category), bag.add(id).ok)
	for i in 5:
		_check("fill remaining test cell %d" % i, bag.add(StringName("fixture_material_%d" % i)).ok)
	_check("bag reaches 12 occupied cells", bag.get_free_slot_count() == 0)
	var overflow := bag.add(&"fixture_material_0")
	_check("full bag rejects overflow", not overflow.ok and overflow.code == IKResult.Code.CONTAINER_FULL)

	var before_boots := bag.count(&"fixture_boots")
	var reject := bag.move_to(4, equip_container, 0)
	_check("wrong slot rejects boots without transfer", not reject.ok and bag.count(&"fixture_boots") == before_boots)
	for category: StringName in SLOT_MAP:
		var id := StringName("fixture_%s" % category)
		var slot := _find(bag, id)
		var result := equipment.equip_from(bag, slot) if slot >= 0 else null
		_check("equip mapped category " + String(category), result != null and result.ok)
	_check("all seven classes equipped", _equipped_count(equip_container) == 7)
	_check("moves preserve item totals", bag.count(&"fixture_armor") + equip_container.count(&"fixture_armor") == 1 and bag.count(&"fixture_ring") + equip_container.count(&"fixture_ring") == 1)

	var ring_id := &"fixture_ring"
	var kit_samples: Array[int] = []
	for batch in BENCH_BATCHES:
		var started := Time.get_ticks_usec()
		for i in BENCH_ITERATIONS:
			var unequipped := equipment.unequip(&"ring", bag)
			if not unequipped.ok:
				_check("benchmark unequip succeeds", false)
				break
			var ring_slot := _find(bag, ring_id)
			if ring_slot < 0 or not equipment.equip_from(bag, ring_slot).ok:
				_check("benchmark re-equip succeeds", false)
				break
		kit_samples.append(Time.get_ticks_usec() - started)
	var sorted_samples := kit_samples.duplicate()
	sorted_samples.sort()
	var elapsed_usec: int = sorted_samples[sorted_samples.size() / 2]
	var direct_samples: Array[int] = []
	for batch in BENCH_BATCHES:
		var started := Time.get_ticks_usec()
		for i in BENCH_ITERATIONS:
			if not equip_container.transfer_to(6, bag).ok:
				_check("baseline direct unequip succeeds", false)
				break
			var ring_slot := _find(bag, ring_id)
			if ring_slot < 0 or not bag.move_to(ring_slot, equip_container, 6).ok:
				_check("baseline direct re-equip succeeds", false)
				break
		direct_samples.append(Time.get_ticks_usec() - started)
	direct_samples.sort()
	var direct_elapsed_usec: int = direct_samples[direct_samples.size() / 2]
	_check("benchmark preserves ring count", bag.count(ring_id) + equip_container.count(ring_id) == 1)
	var ops_per_second := (BENCH_ITERATIONS * 2.0 * 1000000.0) / maxf(float(elapsed_usec), 1.0)
	print("INVENTORY_ADAPTER_METRICS batches=%d iterations_per_batch=%d pairs=%d kit_median_us=%d kit_pair_us=%.2f direct_median_us=%d direct_pair_us=%.2f kit_vs_direct=%.3fx kit_ops_per_s=%.0f bag_cells=12 equip_classes=7" % [BENCH_BATCHES, BENCH_ITERATIONS, BENCH_ITERATIONS, elapsed_usec, elapsed_usec / float(BENCH_ITERATIONS), direct_elapsed_usec, direct_elapsed_usec / float(BENCH_ITERATIONS), elapsed_usec / float(maxi(direct_elapsed_usec, 1)), ops_per_second])
	print("INVENTORY_ADAPTER_SCOPE fixture_only=1 canonical_game_data=0 save_manager=0 numeric_stat_rules=0")
	if failed:
		push_error("LITD_INVENTORY_ADAPTER_FAILED")
	else:
		print("LITD_INVENTORY_ADAPTER_OK")
	equipment.free()
	bag = null
	equip_container = null
	database.items.clear()
	database.refresh()
	database = null
	await get_tree().process_frame
	get_tree().quit(1 if failed else 0)


func _find(container: IKContainer, item_id: StringName) -> int:
	for i in container.size():
		var stack := container.get_stack(i)
		if stack != null and stack.item_id == item_id:
			return i
	return -1


func _equipped_count(container: IKContainer) -> int:
	var total := 0
	for i in container.size():
		if container.get_stack(i) != null:
			total += 1
	return total


func _check(name: String, ok: bool) -> void:
	print("%s %s" % ["PASS" if ok else "FAIL", name])
	failed = failed or not ok
