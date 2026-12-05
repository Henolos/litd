extends Node
## Temporary qualification runner: new game -> contact battle -> victory -> save ->
## return to title -> continue -> verify restored state -> title Quit button.

var main_game: Node
var battle_view: RpgBattleView
var battle: BKBattle
var failed := false


func _ready() -> void:
	_run.call_deferred()


func _run() -> void:
	main_game = load("res://game/main.tscn").instantiate()
	add_child(main_game)
	await _frames(3)
	_button(main_game.ui.title_screen, "New game").pressed.emit()
	await _until(func() -> bool: return main_game.map != null and main_game.player != null, 180)
	_check("new game opened through title UI", main_game.map != null and main_game.player != null)
	if failed:
		_close_process()
		return

	main_game._enter_map("forest", "west")
	var monster: RpgMonster = main_game.map.get_objects().get_node("minions_2")
	Game.hero.bonuses[&"max_hp"] = 400.0
	Game.hero.hp = Game.hero.get_max_hp()
	Game.hero.bonuses[&"attack"] = 300.0
	main_game.player.global_position = monster.global_position + Vector3(-2.4, 0, 0)
	var wait_frames := 0
	while not main_game.ui.battle.visible and wait_frames < 500:
		main_game.player.walk((monster.global_position - main_game.player.global_position).normalized(), 4.0)
		await get_tree().process_frame
		wait_frames += 1
	_check("battle started by map contact", main_game.ui.battle.visible)
	if failed:
		_close_process()
		return

	battle_view = main_game.ui.battle.view
	battle = main_game.ui.battle.battle
	battle_view.enemy_delay = 0.0
	var rounds := 0
	while not battle.is_over() and rounds < 30:
		rounds += 1
		await _until_hero_turn()
		if battle.is_over():
			break
		_button(battle_view, "Attack").pressed.emit()
		await _frames(1)
		var target: BKBattler = battle.get_alive(BKBattler.ENEMIES)[0]
		battle_view.get_card(target).button.pressed.emit()
		await _until(func() -> bool: return not battle_view.is_playing(), 900)
	_check("battle won", battle.outcome == BKBattle.Outcome.VICTORY)
	_check("battle granted XP", Game.xp > 0)
	if failed:
		_close_process()
		return

	_button(battle_view, "Continue").pressed.emit()
	await _until(func() -> bool: return not main_game.ui.battle.visible, 300)
	_check("map restored after victory", main_game.world.visible and not Game.busy)
	var saved_xp: int = Game.xp
	var saved_map: String = Game.map_id
	var saved_gold: int = Game.bag.container.count(&"gold_coins")

	main_game.ui.open_window("pause")
	_button(main_game.ui.windows.pause, "Save game").pressed.emit()
	await _frames(2)
	_button(main_game.ui.windows.slots, "Slot 1").pressed.emit()
	await _frames(2)
	_check("save slot 1 created", not Game.slot_info(0).empty)
	main_game.ui.open_window("pause")
	await _frames(2)
	_button(main_game.ui.windows.pause, "Quit to title").pressed.emit()
	await _until(func() -> bool: return main_game.ui.title_screen.visible, 180)
	_check("returned to title via game UI", main_game.ui.title_screen.visible)
	if failed:
		_close_process()
		return

	_button(main_game.ui.title_screen, "Continue").pressed.emit()
	await _until(func() -> bool: return main_game.map != null and main_game.player != null and not main_game.ui.title_screen.visible, 180)
	_check("continued saved session", main_game.player != null and not main_game.ui.title_screen.visible)
	_check("XP persisted across title/load", Game.xp == saved_xp)
	_check("map persisted across title/load", Game.map_id == saved_map)
	_check("bag contents persisted across title/load", Game.bag.container.count(&"gold_coins") == saved_gold)
	var equipped_count := 0
	var restored_equipment := PackedStringArray()
	for i in Game.equipment.container.size():
		var definition := Game.equipment.container.get_definition(i)
		if definition != null:
			equipped_count += 1
			restored_equipment.append(String(definition.id))
	_check("equipment persisted across title/load", equipped_count > 0)
	print("SESSION_EQUIPMENT restored=%s" % ",".join(restored_equipment))
	print("SESSION_METRICS rounds=%d xp=%d gold=%d map=%s elapsed_s=%.2f" % [rounds, saved_xp, saved_gold, saved_map, Time.get_ticks_msec() / 1000.0])
	main_game.ui.show_title()
	await _frames(2)
	print("HOLLOWBROOK_NORMAL_CLOSE_BUTTON")
	var quit_button := _button(main_game.ui.title_screen, "Quit")
	if failed or not quit_button.is_inside_tree():
		push_error("HOLLOWBROOK_SESSION_FAILED_BEFORE_NORMAL_CLOSE")
		get_tree().quit(1)
		return
	quit_button.pressed.emit()


func _until_hero_turn() -> void:
	for i in 1500:
		if battle.is_over() or (battle_view.mode == BKBattleView.Mode.COMMAND and not battle_view.is_playing()):
			return
		await get_tree().process_frame
	_check("hero turn reached", battle.is_over() or battle_view.mode == BKBattleView.Mode.COMMAND)


func _button(root: Node, text: String) -> Button:
	for button: Button in root.find_children("*", "Button", true, false):
		if (button.text == text or button.text.begins_with(text)) and button.is_visible_in_tree() and not button.disabled:
			return button
	_check("button available: " + text, false)
	return Button.new()


func _until(condition: Callable, max_frames: int) -> void:
	for i in max_frames:
		if condition.call():
			return
		await get_tree().process_frame
	_check("condition reached within %d frames" % max_frames, condition.call())


func _frames(count: int) -> void:
	for i in count:
		await get_tree().process_frame


func _check(name: String, ok: bool) -> void:
	print("%s %s" % ["PASS" if ok else "FAIL", name])
	failed = failed or not ok


func _close_process() -> void:
	get_tree().quit(1)
