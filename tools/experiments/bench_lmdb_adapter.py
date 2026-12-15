"""Experimental LMDB ledger adapter. Requires separately audited python-lmdb.
Not the native Godot candidate; no dependency installed by this module.
"""
import json
class LMDBAdapter:
    def __init__(self,path):
        import lmdb
        self.env=lmdb.open(str(path),map_size=64*1024*1024,sync=True,metasync=True,writemap=False,map_async=False)
        self.tx=None
    def begin(self):
        if self.tx is not None: raise RuntimeError("active transaction")
        self.tx=self.env.begin(write=True)
    def apply(self,event):
        if self.tx is None: raise RuntimeError("no transaction")
        body=json.dumps(event,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
        key=b"tx:"+event["id"].encode()
        old=self.tx.get(key)
        if old is not None:
            if old!=body: raise ValueError("conflicting duplicate")
            return
        rev=int(self.tx.get(b"revision") or b"0")
        if event["base"]!=rev: raise ValueError("revision mismatch")
        self.tx.put(b"event:"+(rev+1).to_bytes(8,"big"),body,overwrite=False)
        self.tx.put(key,body,overwrite=False)
        self.tx.put(b"revision",str(rev+1).encode())
    def commit(self):
        if self.tx is None: raise RuntimeError("no transaction")
        tx,self.tx=self.tx,None
        tx.commit()
    def abort(self):
        if self.tx is None: raise RuntimeError("no transaction")
        tx,self.tx=self.tx,None
        tx.abort()
    def recover(self):
        with self.env.begin() as tx:
            rev=int(tx.get(b"revision") or b"0")
            events=[]
            for i in range(1,rev+1):
                body=tx.get(b"event:"+i.to_bytes(8,"big"))
                if body is None: raise ValueError("missing event")
                e=json.loads(body)
                if e["base"]!=i-1 or tx.get(b"tx:"+e["id"].encode())!=body: raise ValueError("ledger mismatch")
                events.append(e)
            return events
    def close(self):
        if self.tx is not None: self.abort()
        self.env.close()


def run_smoke():
    import tempfile
    from pathlib import Path
    from bench_reference_oracle import expected
    import lmdb

    with tempfile.TemporaryDirectory(prefix="litd-lmdb-bench-") as tmp:
        path = Path(tmp) / "candidate"
        first = {"id": "a", "base": 0, "kind": "death", "hero": "h1", "amount": 0}
        reward = {"id": "b", "base": 1, "kind": "reward", "reward": "r1", "gold": 7}

        adapter = LMDBAdapter(path)
        adapter.begin()
        adapter.apply(first)
        adapter.abort()
        assert adapter.recover() == []
        print("BENCH_COMMON_ABORT_INVISIBLE PASS")

        adapter.begin()
        adapter.apply(first)
        adapter.commit()
        adapter.close()

        adapter = LMDBAdapter(path)
        assert adapter.recover() == [first]
        print("BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0")
        adapter.begin()
        adapter.apply(first)
        adapter.commit()
        assert adapter.recover() == [first]
        print("BENCH_COMMON_IDEMPOTENT_REPLAY PASS")

        adapter.begin()
        try:
            adapter.apply(dict(first, hero="h2"))
        except ValueError:
            adapter.abort()
        else:
            adapter.abort()
            raise AssertionError("conflicting duplicate accepted")
        assert adapter.recover() == [first]
        print("BENCH_COMMON_CONFLICT_REJECTED PASS")

        adapter.begin()
        try:
            adapter.apply(dict(reward, id="c", base=9))
        except ValueError:
            adapter.abort()
        else:
            adapter.abort()
            raise AssertionError("revision gap accepted")
        assert adapter.recover() == [first]
        print("BENCH_COMMON_REVISION_GAP_REJECTED PASS")

        adapter.begin()
        adapter.apply(reward)
        adapter.commit()
        adapter.close()

        adapter = LMDBAdapter(path)
        actual = adapter.recover()
        assert actual == [first, reward]
        assert expected(actual) == {
            "revision": 2, "dead": ["h1"], "rewards": ["r1"], "gold": 7
        }
        adapter.close()
    print("BENCH_LMDB_LEDGER_SMOKE PASS", lmdb.__version__)


if __name__ == "__main__":
    run_smoke()
