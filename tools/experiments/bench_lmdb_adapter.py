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
