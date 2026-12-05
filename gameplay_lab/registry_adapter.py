"""Fail-closed registry adapter; historical entries are never auto-run."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from campaign import execute, name

def select(registry, manifest, mode="validated"):
    if mode not in ("validated", "experimental"):
        raise ValueError("unknown mode")
    if registry.get("version") != 1:
        raise ValueError("unknown registry version")
    modules = [m["id"] for m in registry["modules"]]
    if len(set(modules)) != len(modules):
        raise ValueError("duplicate module")
    seen = set()
    selected = []
    for s in registry["scenarios"]:
        sid = s["id"]
        if sid in seen or s["module"] not in modules:
            raise ValueError("duplicate scenario or unknown module")
        seen.add(sid)
        if type(s.get("enabled")) is not bool:
            raise ValueError("explicit activation required")
        if not s["enabled"]:
            continue
        allowed = {"validated", "critical"} if mode == "validated" else {"experimental", "in_validation"}
        if s["status"] not in allowed:
            raise ValueError("scenario maturity incompatible with mode")
        if not isinstance(s["dependencies"], list):
            raise ValueError("dependencies must be a list")
        for n in [s["script"], *s["dependencies"]]:
            if name(n) not in manifest:
                raise ValueError("unregistered source")
        name(s["output"])
        if s["output"] in [s["script"], *s["dependencies"]]:
            raise ValueError("output collision")
        if type(s["timeout"]) is not int or not 1 <= s["timeout"] <= 3600:
            raise ValueError("invalid timeout")
        Draft202012Validator.check_schema(s["schema"])
        selected.append({k:s[k] for k in ("id","script","dependencies","output","timeout","schema")})
    return selected

def run(root, mode="validated"):
    root = Path(root)
    registry = json.loads((root/"registry/modules.json").read_text())
    source_kind = "experimental" if mode == "experimental" else "legacy"
    manifest_path = "manifest_experimental.json" if source_kind == "experimental" else "manifest04.json"
    manifest = json.loads((root/manifest_path).read_text())
    specs = select(registry, manifest, mode)
    if not specs:
        return {"status":"no_enabled_scenarios","results":[]}
    results = execute(root, specs, manifest, source_kind=source_kind)
    return {"status":"completed" if all(r["status"] in ("completed","reused") for r in results) else "failed","results":results}
