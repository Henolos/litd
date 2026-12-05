"""Experimental immutable world snapshot store, not the game SaveManager."""
import hashlib,json,os,tempfile
from pathlib import Path
from world import generate
from geography import enrich
def encode(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode("utf-8")
def load(path,campaign):
    data=json.loads(Path(path).read_bytes())
    payload=data["payload"]
    if data["sha256"]!=hashlib.sha256(encode(payload)).hexdigest():raise ValueError("snapshot checksum mismatch")
    if payload["campaign"]!=campaign or payload["format"]!=1:raise ValueError("snapshot identity or format mismatch")
    return payload["world"]
def initialize(path,campaign,seed,region_count=8):
    if type(campaign) is not str or not campaign:raise ValueError("invalid campaign")
    path=Path(path)
    if path.exists():raise FileExistsError(path)
    world=enrich(generate(seed,region_count))
    payload={"format":1,"campaign":campaign,"world":world}
    data=encode({"payload":payload,"sha256":hashlib.sha256(encode(payload)).hexdigest()})
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as f:
            f.write(data);f.flush();os.fsync(f.fileno())
        os.link(tmp,path)
        if os.name=="posix":
            d=os.open(path.parent,os.O_RDONLY)
            try:os.fsync(d)
            finally:os.close(d)
    finally:
        os.unlink(tmp)
    return world
