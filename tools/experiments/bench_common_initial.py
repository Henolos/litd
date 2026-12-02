"""Shared initial contract checks for existing Python ledger adapters.
Not the full 40-scenario benchmark; no production imports.
"""
import argparse
import tempfile
from pathlib import Path
from bench_reference_oracle import verify

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def run(factory):
    first = {"id":"a","base":0,"kind":"death","hero":"h1"}
    reward = {"id":"b","base":1,"kind":"reward","reward":"r1","gold":7}
    with tempfile.TemporaryDirectory(prefix="litd-common-") as tmp:
        path = Path(tmp) / "candidate"
        a = factory(path)
        try:
            a.begin(); a.apply(first); a.abort()
            require(a.recover() == [], "aborted event persisted")
            a.begin(); a.apply(first); a.apply(reward); a.commit()
        finally:
            a.close()
        a = factory(path)
        try:
            actual = a.recover()
            require(actual == [first,reward], "committed ledger mismatch")
            verify(actual, {"revision":2,"dead":["h1"],"rewards":["r1"],"gold":7})
            a.begin(); a.apply(first); a.commit()
            require(a.recover() == [first,reward], "duplicate persisted")
            for bad in [dict(first,hero="h2"),dict(reward,id="c",base=9)]:
                a.begin()
                try:
                    a.apply(bad)
                except ValueError:
                    pass
                else:
                    raise AssertionError("invalid event accepted")
                finally:
                    a.abort()
            require(a.recover() == [first,reward], "rejected event changed ledger")
        finally:
            a.close()

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("candidate", choices=["sqlite","lmdb"])
    name = p.parse_args().candidate
    if name == "sqlite":
        from bench_sqlite_adapter import SQLiteAdapter as factory
    else:
        from bench_lmdb_adapter import LMDBAdapter as factory
    run(factory)
    print("BENCH_COMMON_INITIAL PASS", name)
