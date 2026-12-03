use redb::{Database, ReadableDatabase, ReadableTable, ReadableTableMetadata, TableDefinition};
use std::error::Error;

const LEDGER: TableDefinition<u64, &[u8]> = TableDefinition::new("ledger");
const TRANSACTIONS: TableDefinition<&str, &[u8]> = TableDefinition::new("transactions");
const META: TableDefinition<&str, u64> = TableDefinition::new("meta");

fn revision(db: &Database) -> Result<u64, Box<dyn Error>> {
    let tx = db.begin_read()?;
    let table = tx.open_table(META)?;
    let value = match table.get("revision")? {
        Some(value) => value.value(),
        None => 0,
    };
    Ok(value)
}

fn apply_batch(db: &Database, events: &[(&str, u64, &[u8])], commit: bool) -> Result<(), String> {
    apply_batch_inner(db, events, commit, false)
}

fn apply_batch_inner(db: &Database, events: &[(&str, u64, &[u8])], commit: bool, interrupt_before: bool) -> Result<(), String> {
    let tx = db.begin_write().map_err(|e| e.to_string())?;
    for &(id, base, event) in events {
        let existing = {
            let table = tx.open_table(TRANSACTIONS).map_err(|e| e.to_string())?;
            let value = table.get(id).map_err(|e| e.to_string())?;
            value.map(|v| v.value().to_vec())
        };
        if let Some(old) = existing {
            if old != event {
                tx.abort().map_err(|e| e.to_string())?;
                return Err("conflict".into());
            }
            continue;
        }
        let current = {
            let table = tx.open_table(META).map_err(|e| e.to_string())?;
            let value = table.get("revision").map_err(|e| e.to_string())?;
            value.map(|v| v.value()).unwrap_or(0)
        };
        if base != current {
            tx.abort().map_err(|e| e.to_string())?;
            return Err("revision".into());
        }
        let next = current.checked_add(1).ok_or("revision overflow")?;
        tx.open_table(LEDGER).map_err(|e| e.to_string())?.insert(next, event).map_err(|e| e.to_string())?;
        tx.open_table(TRANSACTIONS).map_err(|e| e.to_string())?.insert(id, event).map_err(|e| e.to_string())?;
        tx.open_table(META).map_err(|e| e.to_string())?.insert("revision", next).map_err(|e| e.to_string())?;
    }
    if interrupt_before { std::process::exit(17); }
    if commit { tx.commit() } else { return tx.abort().map_err(|e| e.to_string()); }
        .map_err(|e| e.to_string())
}

fn apply(db: &Database, id: &str, base: u64, event: &[u8]) -> Result<(), String> {
    apply_batch(db, &[(id, base, event)], true)
}

fn interruption_child(path: &std::path::Path, stage: &str) -> Result<(), Box<dyn Error>> {
    if !matches!(stage, "before" | "after") { return Err("invalid stage".into()); }
    let db = Database::open(path)?;
    apply_batch_inner(&db, &[("b", 1, b"b|1|reward|r1|7"), ("c", 2, b"c|2|reward|r2|8")], true, stage == "before")?;
    std::process::exit(18);
}

fn interruption_test(path: &std::path::Path, stage: &str) -> Result<(), Box<dyn Error>> {
    if path.exists() { return Err("interruption path already exists".into()); }
    let db = Database::create(path)?;
    apply(&db, "a", 0, b"a|0|death|h1|0")?;
    drop(db);
    let status = std::process::Command::new(std::env::current_exe()?)
        .arg(path).arg(stage).status()?;
    let after = stage == "after";
    if status.code() != Some(if after { 18 } else { 17 }) {
        return Err("unexpected child exit".into());
    }
    let db = Database::open(path)?;
    if revision(&db)? != if after { 3 } else { 1 } { return Err("interruption revision mismatch".into()); }
    let tx = db.begin_read()?;
    let ledger = tx.open_table(LEDGER)?;
    let ids = tx.open_table(TRANSACTIONS)?;
    if ledger.len()? != if after { 3 } else { 1 } { return Err("ledger length mismatch".into()); }
    if ids.len()? != if after { 3 } else { 1 } { return Err("index length mismatch".into()); }
    for (n, id, bytes) in [(1, "a", &b"a|0|death|h1|0"[..]), (2, "b", &b"b|1|reward|r1|7"[..]), (3, "c", &b"c|2|reward|r2|8"[..])] {
        let expected = if n == 1 || after { Some(bytes) } else { None };
        if ledger.get(n)?.as_ref().map(|v| v.value()) != expected || ids.get(id)?.as_ref().map(|v| v.value()) != expected {
            return Err("interruption readback mismatch".into());
        }
    }
    println!("BENCH_REDB_INTERRUPTION PASS {stage}");
    Ok(())
}


fn backup_restore_test(base: &std::path::Path) -> Result<(), Box<dyn Error>> {
    let parent = base.parent().ok_or("redb test path has no parent")?;
    let source = parent.join("backup-source.redb");
    let snapshot = parent.join("backup-snapshot.redb");
    let restored = parent.join("backup-restored.redb");
    if source.exists() || snapshot.exists() || restored.exists() {
        return Err("backup fixture path already exists".into());
    }
    let first = &b"a|0|death|h1|0"[..];
    let second = &b"b|1|reward|r1|7"[..];
    let third = &b"c|2|reward|r2|8"[..];
    {
        let db = Database::create(&source)?;
        apply(&db, "a", 0, first).map_err(|e| format!("backup seed a: {e}"))?;
        apply(&db, "b", 1, second).map_err(|e| format!("backup seed b: {e}"))?;
    }
    std::fs::copy(&source, &snapshot)?;
    {
        let db = Database::open(&source)?;
        apply(&db, "c", 2, third).map_err(|e| format!("backup source mutation: {e}"))?;
        if revision(&db)? != 3 {
            return Err("mutated source revision mismatch".into());
        }
    }
    std::fs::copy(&snapshot, &restored)?;
    {
        let db = Database::open(&restored)?;
        if revision(&db)? != 2 {
            return Err("restored snapshot revision mismatch".into());
        }
        let tx = db.begin_read()?;
        let ledger = tx.open_table(LEDGER)?;
        let ids = tx.open_table(TRANSACTIONS)?;
        if ledger.len()? != 2 || ids.len()? != 2
            || ledger.get(1)?.as_ref().map(|v| v.value()) != Some(first)
            || ledger.get(2)?.as_ref().map(|v| v.value()) != Some(second)
            || ledger.get(3)?.is_some()
        {
            return Err("restored snapshot content mismatch".into());
        }
    }
    println!("BENCH_COMMON_BACKUP_RESTORE PASS");
    Ok(())
}

fn history_scale_test(candidate_path: &std::path::Path) -> Result<(), Box<dyn Error>> {
    let path = candidate_path.with_file_name("history.redb");
    if path.exists() {
        return Err("history fixture path already exists".into());
    }
    let mut db = Database::create(&path)?;
    let mut previous = 0u64;
    for target in [1000u64, 10000, 100000] {
        for start in (previous..target).step_by(1000) {
            let owned: Vec<(String, u64, Vec<u8>)> = (start..start + 1000)
                .map(|index| {
                    let id = format!("history-{index:06}");
                    let value = format!("{id}|{index}|history|h1|{index}").into_bytes();
                    (id, index, value)
                })
                .collect();
            let batch: Vec<(&str, u64, &[u8])> = owned
                .iter()
                .map(|(id, base, value)| (id.as_str(), *base, value.as_slice()))
                .collect();
            apply_batch(&db, &batch, true)
                .map_err(|error| format!("{target}-event history batch at {start}: {error}"))?;
        }
        drop(db);
        db = Database::open(&path)?;
        if revision(&db)? != target {
            return Err(format!("{target}-event history revision mismatch").into());
        }
        {
            let tx = db.begin_read()?;
            let ledger = tx.open_table(LEDGER)?;
            let transactions = tx.open_table(TRANSACTIONS)?;
            if ledger.len()? != target || transactions.len()? != target {
                return Err(format!("{target}-event history cardinality mismatch").into());
            }
            for index in 0u64..target {
                let id = format!("history-{index:06}");
                let expected = format!("{id}|{index}|history|h1|{index}");
                if ledger.get(index + 1)?.as_ref().map(|value| value.value()) != Some(expected.as_bytes())
                    || transactions.get(id.as_str())?.as_ref().map(|value| value.value()) != Some(expected.as_bytes())
                {
                    return Err(format!("{target}-event history mismatch at {index}").into());
                }
            }
        }
        println!("BENCH_COMMON_HISTORY_{target} PASS count={target}");
        if target == 100000 {
            let replay = b"history-000000|0|history|h1|0";
            apply_batch(&db, &[("history-000000", 0, replay)], true)
                .map_err(|error| format!("persisted replay failed: {error}"))?;
            if revision(&db)? != target {
                return Err("persisted duplicate changed redb revision".into());
            }
            println!("BENCH_COMMON_PERSISTED_REPLAY PASS");
        }
        previous = target;
    }
    Ok(())
}

fn main() -> Result<(), Box<dyn Error>> {
    let path = std::env::args_os().nth(1).ok_or("explicit isolated path required")?;
    if let Some(stage) = std::env::args().nth(2) { return interruption_child(std::path::Path::new(&path), &stage); }
    if std::path::Path::new(&path).exists() {
        return Err("path already exists".into());
    }
    let first = b"a|0|death|h1|0";
    let aborted = b"b|1|reward|r1|7";
    let db = Database::create(&path)?;
    apply(&db, "a", 0, first).map_err(|e| format!("initial commit failed: {e}"))?;

    // Stage event b and its revision inside one write transaction, then abort.
    let tx = db.begin_write()?;
    {
        let mut table = tx.open_table(LEDGER)?;
        table.insert(2, &aborted[..])?;
    }
    {
        let mut table = tx.open_table(TRANSACTIONS)?;
        table.insert("b", &aborted[..])?;
    }
    {
        let mut table = tx.open_table(META)?;
        table.insert("revision", 2)?;
    }
    tx.abort()?;
    drop(db);

    // Reopen to check persistence of a and invisibility of aborted b.
    let db = Database::open(&path)?;
    if revision(&db)? != 1 {
        return Err("abort changed revision".into());
    }
    {
        let tx = db.begin_read()?;
        let ledger = tx.open_table(LEDGER)?;
        let transactions = tx.open_table(TRANSACTIONS)?;
        if ledger.get(1)?.ok_or("missing committed event")?.value() != first
            || ledger.get(2)?.is_some()
            || transactions.get("b")?.is_some()
        {
            return Err("abort/readback mismatch".into());
        }
    }
    println!("BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0");
    println!("BENCH_COMMON_ABORT_INVISIBLE PASS");

    apply(&db, "a", 0, first).map_err(|e| format!("idempotent replay failed: {e}"))?;
    if revision(&db)? != 1 {
        return Err("idempotent replay incremented revision".into());
    }
    println!("BENCH_COMMON_IDEMPOTENT_REPLAY PASS");

    let conflict = b"a|0|death|h2|0";
    if apply(&db, "a", 0, conflict).is_ok() || revision(&db)? != 1 {
        return Err("conflicting duplicate was not rejected cleanly".into());
    }
    println!("BENCH_COMMON_CONFLICT_REJECTED PASS");

    let gap = b"c|9|reward|r2|7";
    if apply(&db, "c", 9, gap).is_ok() || revision(&db)? != 1 {
        return Err("revision gap was not rejected cleanly".into());
    }
    {
        let tx = db.begin_read()?;
        let ledger = tx.open_table(LEDGER)?;
        if ledger.get(1)?.ok_or("missing committed event")?.value() != first
            || ledger.get(2)?.is_some()
        {
            return Err("rejection changed confirmed data".into());
        }
    }
    println!("BENCH_COMMON_REVISION_GAP_REJECTED PASS");
    let b = &b"b|1|reward|r1|7"[..];
    let c = &b"c|2|reward|r2|8"[..];
    if apply_batch(&db, &[("b", 1, b), ("c", 9, c)], true).is_ok() || revision(&db)? != 1 {
        return Err("invalid batch was not rolled back".into());
    }
    apply_batch(&db, &[("b", 1, b), ("c", 2, c)], false)?;
    if revision(&db)? != 1 { return Err("aborted batch persisted".into()); }
    apply_batch(&db, &[("b", 1, b), ("c", 2, c)], true)?;
    drop(db);
    let db = Database::open(&path)?;
    if revision(&db)? != 3 { return Err("batch revision mismatch".into()); }
    let tx = db.begin_read()?;
    let ledger = tx.open_table(LEDGER)?;
    if ledger.get(2)?.ok_or("missing b")?.value() != b || ledger.get(3)?.ok_or("missing c")?.value() != c {
        return Err("batch readback mismatch".into());
    }
    println!("BENCH_COMMON_MULTI_EVENT_ATOMICITY PASS");
    backup_restore_test(std::path::Path::new(&path))?;
    history_scale_test(std::path::Path::new(&path))?;
    let repetitions = std::env::var("LITD_REDB_INTERRUPT_REPETITIONS")
        .unwrap_or_else(|_| "1".to_string())
        .parse::<u32>()?;
    if !(1..=100).contains(&repetitions) {
        return Err("LITD_REDB_INTERRUPT_REPETITIONS must be 1..=100".into());
    }
    for stage in ["before", "after"] {
        for repetition in 0..repetitions {
            let interrupt_path = std::path::Path::new(&path)
                .with_extension(format!("{stage}-{repetition:03}.redb"));
            interruption_test(&interrupt_path, stage)?;
        }
        println!("BENCH_REDB_INTERRUPTION_STAGE PASS {stage} repetitions={repetitions}");
    }
    println!("BENCH_REDB_SMOKE PASS");
    Ok(())
}
