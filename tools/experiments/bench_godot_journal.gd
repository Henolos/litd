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
        if f.get_length() - f.get_position() < 4:
            return {"ok": false}
        var n := f.get_32()
        if n == 0 or n > MAX_FRAME or f.get_length() - f.get_position() < n + 32:
            return {"ok": false}
        var payload := f.get_buffer(n)
        if f.get_buffer(32) != digest(payload):
            return {"ok": false}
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
    var path := folder.path_join("journal.bin")
    if FileAccess.file_exists(path):
        quit(1)
        return
    var event := {"id": "a", "kind": "death", "hero": "h1"}
    if append_frame(path, [event]) != OK or recover(path) != {"ok": true, "events": [event]}:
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
    quit(0)
