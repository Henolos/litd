import hashlib, json, os, pathlib, sqlite3, subprocess, sys, tempfile, time, statistics
def child(path, mode, sync, stage):
    db=sqlite3.connect(path)
    db.execute("PRAGMA journal_mode="+mode)
    db.execute("PRAGMA synchronous="+sync)
    db.execute("BEGIN IMMEDIATE")
    db.execute("INSERT INTO events VALUES (1)")
    if stage=="after": db.commit()
    os._exit(17)
def run():
    report={"sqlite":sqlite3.sqlite_version,"platform":sys.platform,"modes":{}}
    with tempfile.TemporaryDirectory(prefix="litd-exp-") as tmp:
        for mode,sync in [("WAL","FULL"),("DELETE","EXTRA")]:
            passed=0
            for stage in ("before","after"):
                for i in range(10):
                    path=str(pathlib.Path(tmp)/f"{mode}-{stage}-{i}.db")
                    with sqlite3.connect(path) as db: db.execute("CREATE TABLE events(id INTEGER PRIMARY KEY)")
                    db.close()
                    p=subprocess.run([sys.executable,__file__,"child",path,mode,sync,stage],timeout=30)
                    assert p.returncode==17
                    with sqlite3.connect(path) as db:
                        assert db.execute("SELECT COUNT(*) FROM events").fetchone()[0]==int(stage=="after")
                        assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
                    db.close()
                    passed+=1
            db=sqlite3.connect(str(pathlib.Path(tmp)/(mode+"-bench.db")))
            assert db.execute("PRAGMA journal_mode="+mode).fetchone()[0].upper()==mode
            db.execute("PRAGMA synchronous="+sync)
            assert db.execute("PRAGMA synchronous").fetchone()[0]==({"FULL":2,"EXTRA":3}[sync])
            db.execute("CREATE TABLE events(id INTEGER PRIMARY KEY, payload TEXT)")
            samples=[]
            for i in range(300):
                start=time.perf_counter_ns()
                db.execute("INSERT INTO events VALUES (?,?)",(i,"x"*4096))
                db.commit()
                samples.append((time.perf_counter_ns()-start)/1e6)
            db.close()
            samples.sort()
            report["modes"][mode]={"interruption_pass":passed,"median_ms":statistics.median(samples),"p95_ms":samples[284],"p99_ms":samples[296]}
        bad=pathlib.Path(tmp)/"bad.db"
        bad.write_bytes(b"not a database"*500)
        db=sqlite3.connect(bad)
        try:
            db.execute("PRAGMA integrity_check").fetchall()
        except sqlite3.DatabaseError: report["invalid_file_rejected"]=True
        else: raise AssertionError("invalid file accepted")
        finally: db.close()
        def digest(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()
        assert digest({"a":1,"b":2})==digest({"b":2,"a":1})
        assert digest([1,2])!=digest([2,1])
        report["canonical_subset"]=True
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    if len(sys.argv)>1: child(*sys.argv[2:])
    else: run()
