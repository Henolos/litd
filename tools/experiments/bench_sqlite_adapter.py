"""Isolated BENCH prototype. Python SQLite is not the Godot candidate.
No production imports. Only committed event ledger, no recovery anchor yet.
"""
import sqlite3
import tempfile
from pathlib import Path
import json
from bench_reference_oracle import expected

class SQLiteAdapter:
    def __init__(self,path):
        self.db=sqlite3.connect(path,isolation_level=None)
        if self.db.execute("PRAGMA journal_mode=WAL").fetchone()[0]!="wal":
            raise RuntimeError("WAL unavailable")
        self.db.execute("PRAGMA synchronous=FULL")
        if self.db.execute("PRAGMA synchronous").fetchone()[0]!=2:
            raise RuntimeError("FULL unavailable")
        self.db.execute("CREATE TABLE IF NOT EXISTS ledger(rev INTEGER PRIMARY KEY, tx TEXT UNIQUE NOT NULL, body TEXT NOT NULL)")
    def begin(self):
        self.db.execute("BEGIN IMMEDIATE")
    def apply(self,event):
        body=json.dumps(event,sort_keys=True,separators=(",",":"),allow_nan=False)
        old=self.db.execute("SELECT body FROM ledger WHERE tx=?",(event["id"],)).fetchone()
        if old:
            if old[0]!=body: raise ValueError("conflicting duplicate")
            return
        rev=self.db.execute("SELECT COALESCE(MAX(rev),0) FROM ledger").fetchone()[0]
        if event["base"]!=rev: raise ValueError("revision mismatch")
        self.db.execute("INSERT INTO ledger VALUES(?,?,?)",(rev+1,event["id"],body))
    def commit(self): self.db.execute("COMMIT")
    def abort(self): self.db.execute("ROLLBACK")
    def recover(self):
        if self.db.execute("PRAGMA integrity_check").fetchone()[0]!="ok": raise ValueError("integrity")
        return [json.loads(row[0]) for row in self.db.execute("SELECT body FROM ledger ORDER BY rev")]
    def close(self): self.db.close()

def main():
    with tempfile.TemporaryDirectory(prefix="litd-bench-") as tmp:
        path=Path(tmp)/"candidate.db"
        a=SQLiteAdapter(path)
        event={"id":"a","base":0,"kind":"death","hero":"h1"}
        a.begin(); a.apply(event); a.abort()
        assert a.recover()==[]
        a.begin(); a.apply(event); a.commit(); a.close()
        a=SQLiteAdapter(path)
        assert a.recover()==[event]
        a.begin(); a.apply(event); a.commit()
        assert a.recover()==[event]
        reward={"id":"b","base":1,"kind":"reward","reward":"r1","gold":7}
        a.begin(); a.apply(reward); a.abort()
        assert expected(a.recover())=={"revision":1,"dead":["h1"],"rewards":[],"gold":0}
        a.begin(); a.apply(reward); a.commit(); a.close()
        a=SQLiteAdapter(path)
        assert a.recover()==[event,reward]
        assert expected(a.recover())=={"revision":2,"dead":["h1"],"rewards":["r1"],"gold":7}
        a.close()
        print("BENCH_SQLITE_LEDGER_SMOKE PASS",sqlite3.sqlite_version)
if __name__=="__main__": main()
