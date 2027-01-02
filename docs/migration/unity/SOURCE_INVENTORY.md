# MIG-UNITY-01 — inventaire résiduel, 2 janvier 2027
Comparaison des chemins modifiés #639/#669/#685/#678/#690/#692/#672/#616 avec #703 cbb5f64d6ee260131ce04aadd461e3b9dd4dc630. 36 archives existantes. Inventaire par chemin, non preuve d'équivalence de toutes variantes. Classification préliminaire par fonction/nom ; dépendances à lire avant réutilisation.

## Candidats réutilisables (6)
- `tools/experiments/bench_common_initial.py`
- `tools/experiments/bench_lmdb_adapter.py`
- `tools/experiments/bench_redb/Cargo.toml`
- `tools/experiments/bench_redb/src/main.rs`
- `tests/python/test_reconstruction_audit.py`
- `tools/qa/reconstruction_audit.py`

## Références mixtes à examiner (6)
- `pyproject.toml`
- `requirements-dev.txt`
- `scripts/core/save_manager.gd`
- `tests/native/save_lock_lab/GDEXTENSION_INTEGRATION.md`
- `tools/experiments/build_sqlite_candidate.py`
- `docs/research/BIBLIOTHEQUE_CREATION_JEU_VIDEO.md`

## Dépendances et recettes historiques Godot (22)
- `.github/workflows/godot-save-canonical.yml`
- `tests/native/save_lock_lab/check_godot.py`
- `tests/native/save_lock_lab/godot-cpp.lock.json`
- `tests/native/save_lock_lab/godot_lock.cpp`
- `tests/native/save_lock_lab/project/probe.gd`
- `tests/native/save_lock_lab/project/project.godot`
- `tests/native/save_lock_lab/project/save_lock_lab.gdextension`
- `.github/workflows/dev02-sqlite-lab.yml`
- `tests/python/test_godot_domain_selector.py`
- `tools/build/run_godot_ci.sh`
- `tools/experiments/bench_godot_journal.gd`
- `tools/experiments/godot_sqlite_smoke.gd`
- `tools/experiments/run_godot_journal_lab.py`
- `.github/workflows/save-laboratory-isolated.yml`
- `.github/workflows/equipment-rig-integrity.yml`
- `.github/workflows/hollowbrook-windows-qualification.yml`
- `qualification/hollowbrook/equipment_adapter.gd`
- `qualification/hollowbrook/equipment_adapter.tscn`
- `qualification/hollowbrook/session_runner.gd`
- `qualification/hollowbrook/session_runner.tscn`
- `.github/workflows/combat-a-playtest.yml`
- `tests/python/test_ci_shared_godot_runner_contract.py`

## Documents à comparer sans duplication (3)
- `docs/reconstruction/SAVE_IRREVERSIBLE_TRANSACTION_CONTRACT_V0.md`
- `docs/reconstruction/SAVE_PERSISTENT_STATE_CONTRACT_DRAFT.md`
- `docs/conception/LITD1_DOCUMENT_MAITRE.md`

Les sources originales restent dans leurs branches ; aucune suppression. Les chemins Godot ne sont pas à porter automatiquement ; conserver les recettes utiles et références de provenance. Les candidats réutilisables ne sont pas qualifiés. Vérifier variantes de blobs entre PR, documents sur main et dépendances avant clôture. CI du SHA inventorié : 9/9 succès, qualification Unity NOT_RUN. Recherche Internet avant prochain choix important.
