use redb::{Database, ReadableDatabase, ReadableTable, TableDefinition};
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
    if commit { tx.commit() } else { return tx.abort().map_err(|e| e.to_string()); }
        .map_err(|e| e.to_string())
}

fn apply(db: &Database, id: &str, base: u64, event: &[u8]) -> Result<(), String> {
    apply_batch(db, &[(id, base, event)], true)
}

fn main() -> Result<(), Box<dyn Error>> {
    let path = std::env::args_os().nth(1).ok_or("explicit isolated path required")?;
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
    println!("BENCH_REDB_SMOKE PASS");
    Ok(())
}
