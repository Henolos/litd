# Isolated save lock baseline — 2026-12-01

Reference commit `ef7956e1c176f6e15459a23f1bd6320d38feadf3`, PR #678. Ten workflows completed successfully. CI 46603696087: quality and godot-smoke passed; quality-full skipped. Laboratory run 46603696429: Windows job 142490993662 and Linux job 142490994152 passed. Logs inspected after completion.

Windows: 20 Python tests passed (18 schema, 2 lock). Both platforms: native strict compilation, native lock checks, extension compilation against extracted engine API, delayed import, fresh delayed runtime, missing/unregistered extension fail closed, parent symlink rejection and interprocess lock passed. Windows native namespace recovery markers passed. Linux fontconfig warnings observed.

Residual failures: immediate import with empty or class-only registration exits 3221225477 on Windows and -4 on Linux (fatal index out of bounds). Delayed import uses 1000 ms frame delay; this is a workaround, not a root-cause fix. Windows log reports pinned API 4.7.0 vs engine API 4.7.2, API_JSON_EQUAL False. Compilation uses exact extracted engine API; no general ABI guarantee.

LOCK-01 directory replacement: historical experiment reproduces redirected path publication; descriptor-relative Linux prototype is not a production coordinator. LOCK-02 compatibility: isolated success with workaround, unresolved immediate-import crash. LOCK-03 aliases: tested cases only; no adversarial race guarantee. LOCK-04 locking is not durable commit or power-loss proof. LOCK-05 diagnostic environment isolation pending. LOCK-06 bounded process waits pending. LOCK-07 pinned dependency provenance checked by successful workflow; vulnerability audit and full dependency reconciliation pending.

No SaveManager modification, production integration, packaged Windows validation, or MC-007 closure. Do not treat successful diagnostic workflow as absence of crashes.
