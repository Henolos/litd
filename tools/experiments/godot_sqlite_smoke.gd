extends SceneTree

func _initialize() -> void:
    call_deferred("_run")

func require(ok: bool, label: String) -> bool:
    print("SQL_LAB ", label, " ", "PASS" if ok else "FAIL")
    if not ok:
        quit(1)
    return ok

func _run() -> void:
    var version := Engine.get_version_info()
    print("SQL_LAB Godot version info ", version)
    if not require(version.get("major", -1) == 4 and version.get("minor", -1) == 7 and version.get("patch", -1) == 2 and version.get("status", "") == "stable", "Godot version"): return
    if not require(ClassDB.class_exists("SQLite"), "SQL-06 extension loaded"): return
    var folder := OS.get_environment("LITD_SQLITE_LAB_DIR")
    if not require(not folder.is_empty() and DirAccess.dir_exists_absolute(folder), "isolated path"): return
    var db = ClassDB.instantiate("SQLite")
    db.path = folder.path_join("smoke.db")
    db.read_only = false
    if not require(db.open_db(), "native read-write open"): return
    if not require(db.query("SELECT sqlite_version() AS v, sqlite_source_id() AS s"), "identity query"): return
    if not require(db.query_result[0].v == "3.51.3", "SQL-01"): return
    if not require(str(db.query_result[0].s).contains("737ae4a34738ffa0c3ff7f9bb18df914dd1cad163f28fd6b6e114a344fe6d618"), "SQL-02"): return
    if not require(db.query("SELECT sqlite_compileoption_used('OMIT_LOAD_EXTENSION') AS omitted") and int(db.query_result[0].omitted)==1, "SQL-04 compile option"): return
    if not require(db.enable_load_extension(true)!=0 and db.load_extension(folder.path_join("nonexistent"))!=0, "SQL-04 API refusal"): return
    if not require(not db.query("SELECT load_extension('nonexistent')"), "SQL-04 SQL refusal"): return
    if not require(db.query("PRAGMA journal_mode=WAL"), "WAL query"): return
    if not require(str(db.query_result[0].journal_mode).to_lower() == "wal", "SQL-03 WAL available"): return
    if not require(db.query("PRAGMA synchronous=FULL"), "FULL set"): return
    if not require(db.query("PRAGMA synchronous") and int(db.query_result[0].synchronous) == 2, "FULL readback"): return
    if not require(db.query("CREATE TABLE events(id INTEGER PRIMARY KEY, dead INTEGER NOT NULL)"), "schema"): return
    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES(1,1)") and db.query("COMMIT"), "commit"): return
    if not require(db.query("BEGIN IMMEDIATE") and db.query("UPDATE events SET dead=0") and db.query("ROLLBACK"), "rollback"): return
    if not require(db.close_db(), "close"): return
    if not require(db.open_db(), "reopen"): return
    if not require(db.query("SELECT dead FROM events WHERE id=1") and int(db.query_result[0].dead)==1, "persistent fixture"): return
    if not require(db.query("PRAGMA integrity_check") and db.query_result[0].integrity_check=="ok", "integrity"): return
    db.close_db()
    print("SQL_LAB_SMOKE_COMPLETE")
    quit(0)
