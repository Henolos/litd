"""Single-writer experimental expedition journal. Immutable map receipt remains authoritative."""
import hashlib,json,os,tempfile
from pathlib import Path
from copy import deepcopy
from world_store import encode
from regional_store import load
class ExpeditionJournal:
    def __init__(self,path,receipt,campaign,departure):
        self.path=Path(path);self.map=load(receipt,campaign,departure)
        self.identity={"campaign":campaign,"departure":departure,"map_hash":hashlib.sha256(encode(self.map)).hexdigest()}
    def read(self):
        try:d=json.loads(self.path.read_bytes())
        except FileNotFoundError:return {"revision":0,"closed":False,"late_objectives":{},"position":self.map["graph"]["entry_id"]}
        p=d["payload"]
        if d["sha256"]!=hashlib.sha256(encode(p)).hexdigest() or p["identity"]!=self.identity:raise ValueError("invalid journal")
        return p["state"]
    def commit(self,revision,*,quest=None,node=None,close=False,action=None):
        s=self.read()
        if s["revision"]!=revision or s["closed"]:raise ValueError("stale or closed expedition")
        if action is not None and (close or quest is not None):raise ValueError("ambiguous operation")
        if close and quest is not None:raise ValueError("ambiguous operation")
        if quest is not None:
            allowed={self.map["roles"][r] for r in ("pagoda","dungeon","tower")}
            if type(quest) is not str or not quest or quest in self.map["quest_objectives"] or node not in allowed:raise ValueError("invalid assignment")
            if quest in s["late_objectives"] and s["late_objectives"][quest]!=node:raise ValueError("conflicting assignment")
            s["late_objectives"][quest]=node
        elif action is not None:
            self.transition(s,action,node)
        elif not close:raise ValueError("empty operation")
        if close:
            if s.get("dungeon") is not None:raise ValueError("still in dungeon")
            s["closed"]=True
        s["revision"]+=1
        p={"identity":self.identity,"state":s}
        data=encode({"payload":p,"sha256":hashlib.sha256(encode(p)).hexdigest()})
        fd,tmp=tempfile.mkstemp(dir=self.path.parent)
        try:
            with os.fdopen(fd,"wb") as f:f.write(data);f.flush();os.fsync(f.fileno())
            os.replace(tmp,self.path)
            if os.name=="posix":
                d=os.open(self.path.parent,os.O_RDONLY)
                try:os.fsync(d)
                finally:os.close(d)
        finally:
            if os.path.exists(tmp):os.unlink(tmp)
        return deepcopy(s)

    def transition(self,s,action,node):
        from dungeon import exit_dungeon
        active=s.get("dungeon")
        progress=s.setdefault("dungeon_progress",{})
        if action=="enter":
            if active is not None or node!=s["position"] or node not in self.map.get("dungeons",{}):raise ValueError("invalid entry")
            d=self.map["dungeons"][node]
            s["dungeon"]=node
            p=progress.setdefault(node,{"visited":[],"discoveries":[]})
            s["position"]=d["graph"]["entry_id"]
            if s["position"] not in p["visited"]:p["visited"].append(s["position"])
        elif action=="exit":
            if active is None or node!=s["position"]:raise ValueError("invalid exit")
            s["position"]=exit_dungeon(self.map["dungeons"][active],node)
            s["dungeon"]=None
        elif action=="move":
            g=self.map["graph"] if active is None else self.map["dungeons"][active]["graph"]
            p=s.setdefault("regional_progress",{"visited":[],"discoveries":[]}) if active is None else progress[active]
            edges=[e for e in g["edges"] if e["from"]==s["position"] and e["to"]==node]
            if not any(set(e)<= {"from","to","require_discoveries"} and set(e.get("require_discoveries",[]))<=set(p["discoveries"]) for e in edges):raise ValueError("blocked move")
            dest=next(n for n in g["nodes"] if n["id"]==node)
            if set(dest)-{"id","exit","add_discoveries"}:raise ValueError("unsupported node effect")
            s["position"]=node
            if node not in p["visited"]:p["visited"].append(node)
            p["discoveries"]=sorted(set(p["discoveries"])|set(dest.get("add_discoveries",[])))
        else:raise ValueError("unknown action")
