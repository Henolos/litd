extends SceneTree

var failures := 0

func _initialize() -> void:
    call_deferred("_run")

func check(ok: bool, label: String) -> void:
    print("DEV01 ", label, " ", "OBSERVED" if ok else "NOT_OBSERVED")
    if not ok:
        failures += 1

func _run() -> void:
    var sandbox := OS.get_environment("LITD_SAVE_TEST_SANDBOX")
    if sandbox.is_empty() or sandbox != OS.get_environment("XDG_DATA_HOME") or not OS.get_user_data_dir().begins_with(sandbox + "/"):
        quit(2)
        return
    var m := root.get_node("SaveManager")
    var slot := 2
    m.delete_slot(slot)
    m.delete_qa_snapshot()
    m.set_snapshot({"campaign_id":"fixture", "revision":1, "party":[{"id":"hero", "dead":false}]})
    if not m.save_game(slot) or not m.save_qa_snapshot():
        quit(2)
        return
    m.set_snapshot({"campaign_id":"fixture", "revision":2, "party":[{"id":"hero", "dead":true}]})
    if not m.save_game(slot):
        quit(2)
        return
    var file := FileAccess.open(m._path(slot), FileAccess.WRITE)
    if file == null:
        quit(2)
        return
    file.store_string("{broken")
    file.close()
    var loaded: bool = m.load_game(slot)
    var state: Dictionary = m.get_snapshot()
    check(loaded and int(state.get("revision", -1)) == 1 and not bool(state.get("party", [{}])[0].get("dead", true)), "SAV-T04/T07/T14 rollback")
    m.set_snapshot({"revision":2, "party":[{"id":"hero","dead":true}]})
    check(m.load_qa_snapshot() and int(m.get_snapshot().get("revision",-1)) == 1, "SAV-009 QA rollback")
    var raw := JSON.stringify({"version":"0.31","revision":99})
    check(m._atomic_write(m._path(slot), raw) and m.load_game(slot) and int(m.get_snapshot().get("revision",-1)) == 99, "SAV-003 raw format accepted")
    var before := FileAccess.get_file_as_string(m._path(slot))
    check(not m._atomic_write(m._path(slot), JSON.stringify({"version":"999"})) and FileAccess.get_file_as_string(m._path(slot)) == before, "SAV-T12 incompatible version preserves source")
    m.delete_slot(slot)
    m.set_snapshot({"revision":1,"position":"a","time":10,"owner":"hero","roll":42})
    if not m.save_game(slot):
        quit(2)
        return
    m.set_snapshot({"revision":2,"position":"b","time":11,"owner":"enemy","roll":17})
    check(m.load_game(slot) and int(m.get_snapshot().get("revision",-1)) == 1, "SAV-T01 unsaved state not persisted")
    var pending := FileAccess.open(m._temp_path(slot), FileAccess.WRITE)
    if pending == null:
        quit(2)
        return
    pending.store_string("{partial")
    pending.close()
    check(m.load_game(slot) and int(m.get_snapshot().get("revision",-1)) == 1, "SAV-T02 partial temp ignored")
    m.set_snapshot({"revision":2,"position":"b","time":11,"owner":"enemy","roll":17,"successor":"new"})
    if not m.save_game(slot):
        quit(2)
        return
    m.set_snapshot({})
    var restored: bool = m.load_game(slot)
    var confirmed: Dictionary = m.get_snapshot()
    check(restored and int(confirmed.get("revision",-1)) == 2, "SAV-T03 completed save reload")
    check(confirmed.get("position") == "b" and int(confirmed.get("time",-1)) == 11, "SAV-T13 opaque position time roundtrip")
    check(confirmed.get("owner") == "enemy" and int(confirmed.get("roll",-1)) == 17 and confirmed.get("successor") == "new", "SAV-T08/T09/T10 opaque fields roundtrip")
    m.delete_slot(slot)
    check(not m.load_game(slot), "SAV-T14 missing generations refused")
    m.set_snapshot({"veilleurs_vs001":{"fixture":true}})
    if not m.save_game(slot):
        quit(2)
        return
    check(m.load_game(slot) and m.get_snapshot().get("veilleurs",{}).get("legacy_vs001",{}).get("fixture",false), "SAV-T11 legacy field migration")
    m.delete_slot(slot)
    m.delete_qa_snapshot()
    print("DEV01_CHARACTERIZATION_COMPLETE failures=", failures)
    quit(1 if failures else 0)
