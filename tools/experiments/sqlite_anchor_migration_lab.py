"""Synthetic model only: no game files, no physical durability claims."""
import hashlib
import json
import sqlite3
import tempfile
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()

def recover(db, anchor):
    rows = db.execute("select rev, tx, body, hash from ledger order by rev").fetchall()
    if not rows or anchor is None:
        return None
    previous = ""
    for i, (rev, tx, body, h) in enumerate(rows):
        if rev != i or h != digest(encode([rev, tx, body, previous])):
            return None
        previous = h
    return rows[-1][2] if anchor == (rows[-1][0], previous) else None

def append(db, rev, tx, body, prev):
    h = digest(encode([rev, tx, body, prev]))
    db.execute("insert into ledger values(?,?,?,?)", (rev,tx,body,h))
    return (rev,h)

def run():
    with tempfile.TemporaryDirectory(prefix="litd-anchor-") as tmp:
        db=sqlite3.connect(Path(tmp)/"ledger.db")
        db.execute("create table ledger(rev integer primary key,tx text unique,body text,hash text)")
        a0=append(db,0,"genesis","alive","")
        db.commit()
        a1=append(db,1,"death","dead",a0[1])
        db.rollback()
        assert recover(db,a0)=="alive"
        print("ANC-01 PASS logical rollback")
        a1=append(db,1,"death","dead",a0[1])
        db.commit()
        assert recover(db,a1)=="dead"
        print("ANC-02 PASS matching confirmed anchor")
        assert recover(db,a0) is None
        print("ANC-03 PASS mismatched confirmation refused")
        assert recover(db,None) is None
        print("ANC-04 PASS missing anchor refused")
        try:
            append(db,2,"death","dead",a1[1])
        except sqlite3.IntegrityError:
            db.rollback()
        else:
            raise AssertionError("duplicate accepted")
        assert recover(db,a1)=="dead"
        print("ANC-06 PASS duplicate refused")
        db.execute("update ledger set rev=3 where rev=1")
        assert recover(db,a1) is None
        db.rollback()
        print("ANC-07 PASS revision gap refused")
        db.execute("update ledger set body='alive' where rev=1")
        assert recover(db,a1) is None
        db.rollback()
        print("ANC-08 PASS altered body refused")
        db.execute("delete from ledger where rev=1")
        assert recover(db,a1) is None
        db.rollback()
        print("ANC-05 PASS old ledger refused")
        db.close()
        # Synthetic envelope only; not a full 0.31 importer.
        payload={"version":"0.31","unknown":{"keep":True},"dead":["fixture"],"gold":4}
        body=encode(payload)
        src=Path(tmp)/"legacy.json"
        src.write_bytes(body)
        before=digest(src.read_bytes())
        out=sqlite3.connect(Path(tmp)/"migration.db")
        out.execute("create table imported(body blob, hash text)")
        out.execute("insert into imported values(?,?)",(body,before))
        out.commit()
        stored,h=out.execute("select body,hash from imported").fetchone()
        assert json.loads(stored)==payload and digest(stored)==h==before
        assert digest(src.read_bytes())==before
        out.close()
        print("MIG-FIXTURE PASS opaque preservation only")
    print("ANCHOR_MIGRATION_MODEL_COMPLETE")
if __name__=="__main__":
    run()
