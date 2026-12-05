"""Isolated departure receipt: durable publication precedes in-memory transition."""
from copy import deepcopy
from regional_geography import generate_from_world
from regional_store import save,load
def depart(session,path,campaign,world,region,departure):
    if session.active is not None or departure in session.used:raise ValueError("duplicate departure")
    pending=sorted(session.pending)
    try:
        result=load(path,campaign,departure)
    except FileNotFoundError:
        candidate=generate_from_world(world,region,departure,pending)
        from dungeon import attach_dungeon
        candidate=attach_dungeon(world["seed"],candidate)
        candidate["world_seed"]=world["seed"]
        try:save(path,campaign,candidate)
        except FileExistsError:pass
        result=load(path,campaign,departure)
    if result["graph"]["region_id"]!=region or result.get("world_seed")!=world["seed"] or sorted(result["quest_objectives"])!=pending:raise ValueError("departure receipt conflict")
    from expedition_journal import ExpeditionJournal
    from pathlib import Path
    journal=ExpeditionJournal(Path(str(path)+".journal"),path,campaign,departure)
    if journal.read()["closed"]:raise ValueError("closed expedition")
    session.late_objectives=journal.read()["late_objectives"]
    session.active=deepcopy(result);session.used.add(departure);session.pending.clear();session.discovered.clear()
    return deepcopy(result)
def assign_discovered(session,quest,node):
    if session.active is None:raise ValueError("no active expedition")
    if type(quest) is not str or not quest:raise ValueError("invalid quest")
    # Only ordinary pre-existing objective sites; no topology mutation.
    allowed={session.active["roles"][r] for r in ("pagoda","dungeon","tower")}
    if node not in allowed:raise ValueError("incompatible objective site")
    if quest in session.active["quest_objectives"]:raise ValueError("already accepted at guild")
    assignments=getattr(session,"late_objectives",{})
    if quest in assignments and assignments[quest]!=node:raise ValueError("conflicting assignment")
    session.late_objectives={**assignments,quest:node}
    session.discovered.add(quest)
    return deepcopy(session.late_objectives)
