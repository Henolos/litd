use redb::{Database, TableDefinition, ReadableTable, ReadableDatabase};
const LEDGER: TableDefinition<u64, &[u8]> = TableDefinition::new("ledger");
fn main() -> Result<(), Box<dyn std::error::Error>> {
    let path = std::env::args_os().nth(1).ok_or("explicit isolated path required")?;
    if std::path::Path::new(&path).exists() { return Err("path already exists".into()); }
    let db = Database::create(&path)?;
    let tx = db.begin_write()?;
    { let mut t = tx.open_table(LEDGER)?; t.insert(1, &b"a|0|death|h1|0"[..])?; }
    tx.commit()?;
    let tx = db.begin_write()?;
    { let mut t = tx.open_table(LEDGER)?; t.insert(2, &b"reward:r1"[..])?; }
    tx.abort()?;
    drop(db);
    let db = Database::open(&path)?;
    let tx = db.begin_read()?;
    let t = tx.open_table(LEDGER)?;
    if t.get(1)?.ok_or("missing confirmed event")?.value() != b"a|0|death|h1|0" || t.get(2)?.is_some() {
        return Err("ledger mismatch".into());
    }
    println!("BENCH_REDB_SMOKE PASS");
    println!("BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0");
    Ok(())
}
