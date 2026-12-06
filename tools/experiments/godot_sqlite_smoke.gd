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
    var backup_mode := OS.get_environment("LITD_SQLITE_BACKUP_MODE")
    if not backup_mode.is_empty():
        backup_probe(folder, backup_mode)
        return
    var stage := OS.get_environment("LITD_SQLITE_INTERRUPT")
    if not stage.is_empty():
        interruption(folder, stage)
        return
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
    if not require(db.query("CREATE TABLE events(id TEXT PRIMARY KEY, base INTEGER NOT NULL, kind TEXT NOT NULL, hero TEXT NOT NULL, amount INTEGER NOT NULL)"), "schema"): return
    if not require(db.query("CREATE TRIGGER validate_revision BEFORE INSERT ON events WHEN NOT EXISTS (SELECT 1 FROM events WHERE id=NEW.id) AND NEW.base != (SELECT COUNT(*) FROM events) BEGIN SELECT RAISE(ABORT, 'revision mismatch'); END"), "revision trigger"): return
    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES('a',0,'death','h1',0)") and db.query("COMMIT"), "commit"): return
    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES('b',1,'reward','r1',7)") and db.query("ROLLBACK"), "rollback"): return
    if not require(db.query("SELECT COUNT(*) AS n FROM events") and int(db.query_result[0].n)==1, "abort invisible"): return
    print("BENCH_COMMON_ABORT_INVISIBLE PASS")
    if not require(db.close_db(), "close"): return
    if not require(db.open_db(), "reopen"): return
    if not require(db.query("SELECT id,base,kind,hero,amount FROM events ORDER BY id") and db.query_result.size()==1, "persistent fixture"): return
    var row = db.query_result[0]
    if not require(row.id=="a" and int(row.base)==0 and row.kind=="death" and row.hero=="h1" and int(row.amount)==0, "normalized readback"): return
    print("BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0")
    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT OR IGNORE INTO events VALUES('a',0,'death','h1',0)") and db.query("COMMIT"), "idempotent replay"): return
    if not require(db.query("SELECT COUNT(*) AS n FROM events") and int(db.query_result[0].n)==1, "idempotency preserved"): return
    print("BENCH_COMMON_IDEMPOTENT_REPLAY PASS")
    if not require(db.query("SELECT id,base,kind,hero,amount FROM events WHERE id='a'") and db.query_result.size()==1, "persisted replay row"): return
    var replay_row = db.query_result[0]
    if not require(replay_row.id=="a" and int(replay_row.base)==0 and replay_row.kind=="death" and replay_row.hero=="h1" and int(replay_row.amount)==0, "persisted replay exact state"): return
    print("BENCH_COMMON_PERSISTED_REPLAY PASS")
    if not require(db.query("BEGIN IMMEDIATE"), "conflict begin"): return
    var conflict_inserted: bool = db.query("INSERT INTO events VALUES('a',0,'death','h2',0)")
    if conflict_inserted:
        db.query("ROLLBACK")
        require(false, "conflicting duplicate rejected")
        return
    if not require(db.query("ROLLBACK"), "conflict rollback"): return
    if not require(db.query("SELECT hero FROM events WHERE id='a'") and db.query_result.size()==1 and db.query_result[0].hero=="h1", "conflict preserved"): return
    print("BENCH_COMMON_CONFLICT_REJECTED PASS")
    if not require(db.query("BEGIN IMMEDIATE"), "gap begin"): return
    var gap_inserted: bool = db.query("INSERT INTO events VALUES('c',9,'reward','h1',7)")
    if gap_inserted:
        db.query("ROLLBACK")
        require(false, "revision gap rejected")
        return
    if not require(db.query("ROLLBACK"), "gap rollback"): return
    if not require(db.query("SELECT COUNT(*) AS n FROM events") and int(db.query_result[0].n)==1, "gap preserved"): return
    print("BENCH_COMMON_REVISION_GAP_REJECTED PASS")
    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES('b',1,'batch','h1',1)"), "invalid batch first event staged"): return
    var invalid_second: bool = db.query("INSERT INTO events VALUES('c',99,'batch','h1',1)")
    if not require(not invalid_second, "invalid batch second event rejected"): return
    if not require(db.query("ROLLBACK") and db.query("SELECT COUNT(*) AS n FROM events") and int(db.query_result[0].n)==1, "invalid batch fully rolled back"): return

    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES('b',1,'batch','h1',1)") and db.query("INSERT INTO events VALUES('c',2,'batch','h1',1)"), "valid batch staged"): return
    if not require(db.query("ROLLBACK") and db.query("SELECT COUNT(*) AS n FROM events") and int(db.query_result[0].n)==1, "valid batch abort invisible"): return

    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES('b',1,'batch','h1',1)") and db.query("INSERT INTO events VALUES('c',2,'batch','h1',1)") and db.query("COMMIT"), "valid batch commit"): return
    if not require(db.close_db() and db.open_db(), "batch close and reopen"): return
    if not require(db.query("SELECT id,base FROM events ORDER BY id") and db.query_result.size()==3, "batch readback count"): return
    if not require(db.query_result[1].id=="b" and int(db.query_result[1].base)==1 and db.query_result[2].id=="c" and int(db.query_result[2].base)==2, "batch readback exact"): return
    print("BENCH_COMMON_MULTI_EVENT_ATOMICITY PASS")

    if not run_history(db): return
    if not require(db.query("PRAGMA integrity_check") and db.query_result[0].integrity_check=="ok", "integrity"): return
    db.close_db()
    print("BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0")
    print("SQL_LAB_SMOKE_COMPLETE")
    quit(0)


func run_history(db) -> bool:
    if not require(db.query("CREATE TABLE history(id TEXT PRIMARY KEY, base INTEGER NOT NULL, kind TEXT NOT NULL, hero TEXT NOT NULL, amount INTEGER NOT NULL)"), "history schema"):
        return false
    var previous := 0
    for target in [1000, 10000, 100000]:
        for start in range(previous, target, 1000):
            if not require(db.query("BEGIN IMMEDIATE"), "history begin"):
                return false
            for index in range(start, start + 1000):
                var event_id := "history-%06d" % index
                var insert_sql := "INSERT INTO history VALUES('%s',%d,'history','h1',%d)" % [event_id, index, index]
                if not db.query(insert_sql):
                    db.query("ROLLBACK")
                    require(false, "history insert")
                    return false
            if not require(db.query("COMMIT"), "history commit"):
                return false
        if not require(db.close_db() and db.open_db(), "history close and reopen"):
            return false
        if not require(db.query("SELECT id,base,kind,hero,amount FROM history ORDER BY base") and db.query_result.size() == target, "history row count"):
            return false
        var rows = db.query_result
        for index in range(target):
            var expected_id := "history-%06d" % index
            var row = rows[index]
            if row.id != expected_id or int(row.base) != index or row.kind != "history" or row.hero != "h1" or int(row.amount) != index:
                require(false, "history exact readback at " + str(index))
                return false
        print("BENCH_COMMON_HISTORY_%d PASS count=%d" % [target, target])
        previous = target
    return true

func backup_probe(folder: String, mode: String) -> void:
    var db = ClassDB.instantiate("SQLite")
    db.path = folder.path_join("smoke.db")
    db.read_only = false
    if mode == "append":
        if not require(db.open_db(), "backup source open"): return
        if not require(db.query("PRAGMA synchronous=FULL"), "backup source FULL"): return
        if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES('d',3,'reward','h1',8)") and db.query("COMMIT"), "backup source mutation"): return
        if not require(db.query("SELECT COUNT(*) AS n FROM events") and int(db.query_result[0].n) == 4, "backup mutated source count"): return
        if not require(db.query("SELECT base FROM events WHERE id='d'") and db.query_result.size() == 1 and int(db.query_result[0].base) == 3, "backup mutated source row"): return
        if not require(db.close_db(), "backup source close"): return
        print("BENCH_SQLITE_BACKUP_SOURCE_MUTATION PASS")
        quit(0)
        return
    if mode == "verify":
        if not require(db.open_db(), "backup restore open"): return
        if not require(db.query("PRAGMA integrity_check") and db.query_result[0].integrity_check == "ok", "backup restore integrity"): return
        if not require(db.query("SELECT id,base,kind,hero,amount FROM events ORDER BY base") and db.query_result.size() == 3, "backup restore rows"): return
        var rows = db.query_result
        if not require(rows[0].id == "a" and int(rows[0].base) == 0 and rows[0].kind == "death" and rows[0].hero == "h1" and int(rows[0].amount) == 0, "backup restore row a"): return
        if not require(rows[1].id == "b" and int(rows[1].base) == 1 and rows[1].kind == "batch" and rows[1].hero == "h1" and int(rows[1].amount) == 1, "backup restore row b"): return
        if not require(rows[2].id == "c" and int(rows[2].base) == 2 and rows[2].kind == "batch" and rows[2].hero == "h1" and int(rows[2].amount) == 1, "backup restore row c"): return
        if not require(db.close_db(), "backup restore close"): return
        print("BENCH_COMMON_BACKUP_RESTORE PASS")
        quit(0)
        return
    quit(1)


func interruption(folder: String, stage: String) -> void:
    var db = ClassDB.instantiate("SQLite")
    db.path = folder.path_join("interrupt.db")
    if not require(db.open_db(), "interrupt open"): return
    if not require(db.query("PRAGMA journal_mode=WAL") and str(db.query_result[0].journal_mode).to_lower() == "wal", "interrupt WAL"): return
    if not require(db.query("PRAGMA synchronous=FULL") and db.query("PRAGMA synchronous") and int(db.query_result[0].synchronous) == 2, "interrupt FULL"): return
    if stage == "seed":
        if not require(db.query("CREATE TABLE events(id TEXT PRIMARY KEY, base INTEGER NOT NULL, kind TEXT NOT NULL, hero TEXT NOT NULL, amount INTEGER NOT NULL)") and db.query("INSERT INTO events VALUES('a',0,'death','h1',0)") and db.close_db(), "interrupt seed"): return
        quit(0)
        return
    if stage == "recover":
        if not require(db.query("PRAGMA integrity_check") and db.query_result[0].integrity_check == "ok", "interrupt integrity"): return
        if not require(db.query("SELECT id,base,kind,hero,amount FROM events ORDER BY base"), "interrupt readback"): return
        print("BENCH_INTERRUPT_READBACK " + JSON.stringify(db.query_result))
        db.close_db()
        quit(0)
        return
    if not require(stage == "before" or stage == "after", "interrupt stage"): return
    if not require(db.query("BEGIN IMMEDIATE") and db.query("INSERT INTO events VALUES('b',1,'reward','r1',7)") and db.query("INSERT INTO events VALUES('c',2,'reward','r2',8)"), "interrupt batch"): return
    if stage == "after":
        if not require(db.query("COMMIT"), "interrupt commit"): return
    print("BENCH_INTERRUPT_READY " + stage)
    OS.delay_msec(30000)
    quit(2)
