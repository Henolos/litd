import json
from pathlib import Path
from world import generate
from geography import enrich

cases = [enrich(generate(seed, count))
         for seed in ["litd-alpha", "litd-beta", "litd-gamma", "世界", "épreuve"] + [f"world-{i}" for i in range(20)]
         for count in (3, 8, 16, 32)]
Path("data/prototypes/world_native_reference.json").write_text(json.dumps(cases, ensure_ascii=False), encoding="utf-8")
