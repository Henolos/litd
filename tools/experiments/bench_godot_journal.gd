extends SceneTree
# Isolated experimental journal. No SaveManager dependency.
# One frame per transaction; flush is NOT proof of physical durability.
const MAX_FRAME = 1048576

func digest(payload: PackedByteArray) -> PackedByteArray:
    var ctx := HashingContext.new()
    if ctx.start(HashingContext.HASH_SHA256) != OK or ctx.update(payload) != OK:
        return PackedByteArray()
    return ctx.finish()

func append_frame(path: String, events: Array) -> Error:
    var payload := JSON.stringify(events).to_utf8_buffer()
    if payload.is_empty() or payload.size() > MAX_FRAME:
        return ERR_INVALID_DATA
    var f := FileAccess.open(path, FileAccess.READ_WRITE if FileAccess.file_exists(path) else FileAccess.WRITE_READ)
    if f == null:
        return FileAccess.get_open_error()
    f.seek_end()
    var checksum := digest(payload)
    if checksum.size() != 32:
        f.close()
        return ERR_INVALID_DATA
    f.store_32(payload.size())
    f.store_buffer(payload)
    f.store_buffer(checksum)
    f.flush()
    var err := f.get_error()
    f.close()
    return err

func recover(path: String) -> Dictionary:
    var f := FileAccess.open(path, FileAccess.READ)
    if f == null:
        return {"ok": false}
    var events: Array = []
    while f.get_position() < f.get_length():
        var frame_start := f.get_position()
        if f.get_length() - f.get_position() < 4:
            return {"ok": false, "error": "truncated_tail", "verified_prefix": events, "valid_bytes": frame_start}
        var n := f.get_32()
        if n == 0 or n > MAX_FRAME:
            return {"ok": false, "error": "invalid_length"}
        if f.get_length() - f.get_position() < n + 32:
            return {"ok": false, "error": "truncated_tail", "verified_prefix": events, "valid_bytes": frame_start}
        var payload := f.get_buffer(n)
        if f.get_buffer(32) != digest(payload):
            return {"ok": false, "error": "checksum"}
        var parsed = JSON.parse_string(payload.get_string_from_utf8())
        if not parsed is Array:
            return {"ok": false}
        events.append_array(parsed)
    return {"ok": true, "events": events}

func _initialize() -> void:
    var folder := OS.get_environment("LITD_JOURNAL_LAB_DIR")
    if folder.is_empty() or not DirAccess.dir_exists_absolute(folder):
        quit(1)
        return
    var stage := OS.get_environment("LITD_JOURNAL_INTERRUPT")
    if not stage.is_empty():
        interruption_entry(folder, stage)
        return
    var request_path := OS.get_environment("LITD_JOURNAL_REQUEST")
    if not request_path.is_empty():
        common_entry(folder, request_path)
        return
    var path := folder.path_join("journal.bin")
    if FileAccess.file_exists(path):
        quit(1)
        return
    var event := {"id": "a", "base": 0, "kind": "death", "hero": "h1", "amount": 0}
    var append_err := append_frame(path, [event])
    var recovered := recover(path)
    var events = recovered.get("events", [])
    var row: Dictionary = events[0] if events.size() == 1 else {}
    var exact_record: bool = row.get("id", "") == "a" and int(row.get("base", -1)) == 0 and row.get("kind", "") == "death" and row.get("hero", "") == "h1" and int(row.get("amount", -1)) == 0
    if append_err != OK or not recovered.get("ok", false) or not exact_record:
        quit(1)
        return
    var f := FileAccess.open(path, FileAccess.READ_WRITE)
    if f == null:
        quit(1)
        return
    f.seek_end()
    f.store_8(1)
    f.close()
    if recover(path).get("ok", true):
        quit(1)
        return
    print("BENCH_GODOT_JOURNAL_SMOKE PASS")
    print("BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0")
    quit(0)

# Batch interface for the common Python driver. Each invocation reopens storage.
func common_batch(path: String, request: Dictionary) -> Dictionary:
    var recovered := recover(path) if FileAccess.file_exists(path) else {"ok": true, "events": []}
    if not recovered.get("ok", false):
        return {"ok": false, "error": "integrity"}
    var ledger: Array = recovered["events"]
    if not normalize_integer_fields(ledger):
        return {"ok": false, "error": "numeric"}
    if request.get("op") == "recover":
        return {"ok": true, "events": ledger}
    if request.get("op") != "commit" and request.get("op") != "abort":
        return {"ok": false, "error": "operation"}
    var pending: Array = []
    var known_ids := {}
    for old in ledger:
        known_ids[old["id"]] = old
    for event in request.get("events", []):
        var event_id = event["id"]
        if known_ids.has(event_id):
            if known_ids[event_id] != event:
                return {"ok": false, "error": "conflict"}
            continue
        if int(event["base"]) != ledger.size():
            return {"ok": false, "error": "revision"}
        ledger.append(event)
        known_ids[event_id] = event
        pending.append(event)
    if request["op"] == "commit" and not pending.is_empty():
        if append_frame(path, pending) != OK:
            return {"ok": false, "error": "write"}
    return {"ok": true}

func normalize_integer_fields(events: Array) -> bool:
    for event in events:
        if not event is Dictionary:
            return false
        for key in ["base", "amount", "gold"]:
            if event.has(key):
                var number := float(event[key])
                if number != floor(number):
                    return false
                event[key] = int(number)
    return true

func common_entry(folder: String, request_path: String) -> void:
    var request = JSON.parse_string(FileAccess.get_file_as_string(request_path))
    if not request is Dictionary:
        quit(1)
        return
    var events = request.get("events", [])
    if not events is Array or not normalize_integer_fields(events):
        quit(1)
        return
    request["events"] = events
    var result := common_batch(folder.path_join("journal.bin"), request)
    if result.get("ok", false) and result.has("events"):
        var recovered_events = result["events"]
        if not recovered_events is Array or not normalize_integer_fields(recovered_events):
            quit(1)
            return
        result["events"] = recovered_events
    print("BENCH_COMMON_RESULT " + JSON.stringify(result))
    quit(0)

# Experimental process kill checkpoints; no claim of physical durability.
func interruption_entry(folder: String, stage: String) -> void:
    var path := folder.path_join("journal.bin")
    var first := {"id":"a","base":0,"kind":"death","hero":"h1"}
    var batch := [{"id":"b","base":1,"kind":"reward","reward":"r1","gold":7}, {"id":"c","base":2,"kind":"reward","reward":"r2","gold":8}]
    if stage == "seed":
        quit(0 if not FileAccess.file_exists(path) and append_frame(path, [first]) == OK else 1)
        return
    if stage == "recover":
        print("BENCH_INTERRUPT_READBACK " + JSON.stringify(recover(path)))
        quit(0)
        return
    if stage != "before" and stage != "after":
        quit(1)
        return
    if stage == "after" and append_frame(path, batch) != OK:
        quit(1)
        return
    # Before: batch staged in memory, no frame appended.
    print("BENCH_INTERRUPT_READY " + stage)
    OS.delay_msec(30000)
    quit(2)
