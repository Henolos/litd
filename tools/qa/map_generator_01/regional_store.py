"""Experimental immutable departure snapshot; no SaveManager integration."""
import hashlib,json,os,tempfile
from pathlib import Path
from world_store import encode
def save(path,campaign,result):
    if type(campaign) is not str or not campaign:raise ValueError("invalid campaign")
    path=Path(path)
    payload={"format":1,"campaign":campaign,"departure":result["graph"]["expedition_id"],"map":result}
    data=encode({"payload":payload,"sha256":hashlib.sha256(encode(payload)).hexdigest()})
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        os.link(tmp,path)
        if os.name=="posix":
            d=os.open(path.parent,os.O_RDONLY)
            try:os.fsync(d)
            finally:os.close(d)
    finally:os.unlink(tmp)
def load(path,campaign,departure):
    data=json.loads(Path(path).read_bytes());p=data["payload"]
    if data["sha256"]!=hashlib.sha256(encode(p)).hexdigest():raise ValueError("checksum mismatch")
    if p["format"]!=1 or p["campaign"]!=campaign or p["departure"]!=departure or p["map"]["graph"]["expedition_id"]!=departure:raise ValueError("identity mismatch")
    return p["map"]
