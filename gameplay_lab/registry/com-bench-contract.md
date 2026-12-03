# COM-BENCH — experimental integration contract (draft)

Existing registry entry: COM-BENCH / LAB-01, disabled. No gameplay rule adopted.
Reference: NIST, Raunak and Olsen (2021), https://doi.org/10.1109/MET52542.2021.00015 — metamorphic verification of simulation models.

Keep manifest04.json and its 17 historical sources unchanged. The runner now supports separate legacy and experimental source roots and manifests through its existing `source_kind` parameter, with legacy as the default. Keep the historical manifest and sources unchanged; do not copy the runner or silently change the historical integrity check. Keep COM-BENCH disabled until its experimental manifest, scenarios, and validations are complete.

Candidates: REF (no extra protection), A (progressive resistance), B (diminishing duration/intensity), C (temporary protection). Earlier numerical settings are provisional hypotheses, not rules. Use identical input event schedules and preassigned random draws across candidates; distinguish affliction identity, duration and affected functions. Protection must not erase injuries or act as treatment. Separate damage and affliction immunity.

Scenarios: T01 repeated affliction; T02 two alternating afflictions; T03 three alternating; T04 multiple opponents; T05 damage preservation; T06 anatomical impairment; T07 natural immunity; T08 hero/enemy symmetry; T09 recovery after attacks stop; T10 treatment reset exploit; T11 prolonged boss; T12 adversarial loops.

Independent checker: inspect event traces without calling candidate transition functions; verify symmetry under camp relabeling, immunity, injury persistence, causal ordering and termination. Negative fixtures must demonstrate rejection. Record seeds, event schedules, versions, hashes, per-scenario metrics and failures. Do not select a winner until all required scenarios and invariants have evidence. Existing weights: permanent control 25%, alternation 20%, anatomy/damage/immunity 20%, tactical usefulness 15%, recovery/treatment 10%, simplicity/reproducibility 10%; scoring thresholds remain unspecified.

## Implementation and evidence status — 2026-12-03

A preliminary, synthetic prototype now exists in `gameplay_lab/experimental/com_bench_engine.py` and `gameplay_lab/experimental/com_bench_checker.py`, with unit fixtures in `test_com_bench_engine.py` and `test_com_bench_checker.py`. The current CI run passed the complete 77-test suite. This validates those unit tests and fixtures only; it is not a full COM-BENCH experiment or a Godot gameplay test.

The checker is explicitly preliminary, not a complete gameplay oracle. The engine is not registered as an enabled scenario: `manifest_experimental.json` is empty and COM-BENCH remains disabled in `registry/modules.json`. The prototype’s candidate parameters are hypotheses and have not been adopted as rules. The required T01–T12 set has not been executed or scored, and there is no selected candidate.

Status: prototype implemented; experiment and gameplay validation pending. No new simulation result, candidate selection, Godot integration, SaveManager change, or gameplay rule adoption is claimed here. Preserve historical failures and the Linux-only/no-OS-sandbox limitations of the runner.


## AFF core — synthetic parameterized probe (2026-12-03)

- Isolated code: `gameplay_lab/experimental/com_bench_affliction_model.py`; fixtures: `gameplay_lab/test_com_bench_affliction_model.py`.
- Purpose: exercise selected T01–T03 invariants with caller-supplied values, without modifying Godot, the SaveManager, historical sources, the candidate engine, or the experimental manifest.
- T01 covers active-control reapplication without extending its expiry, a synthetic instance cap, and a negative fixture for refresh. The stack mode and numeric fixture values are test inputs, not adopted gameplay values.
- T02 covers the sufficient-fire branch, a caller-supplied sub-threshold reduction, separate optional burn state, and injury persistence. The fire threshold and reduction curve remain unresolved parameters; the helper does not choose them.
- T03 checks independent expiry/intensity tracking for synthetic gel, poison, and control effects. It asserts no general three-effect interaction.
- Remote proof: LAB-CHECK run 47077607125, job 144152818607, succeeded for PR #687 head `9191d8104dac6a16e01263e4c3310e275a96864f` (test merge commit `f08c4d04fc255fe1dca4a121684fc785dc60f99a`): `LAB_INTEGRITY_OK`, baseline 28/28, all 82 unit tests passed, including these five fixtures. Dependency audit, locked install, source/syntax checks succeeded. General CI run 47077607111 also passed, including Godot smoke; this does not validate gameplay in Godot.
- Local verification: five new unittest fixtures passed under Python 3.12.16; syntax compilation passed.
- Scope limit: these are unit-level transition fixtures, not a COM-BENCH campaign, gameplay balance, Godot integration, or candidate score. `manifest_experimental.json` remains empty and COM-BENCH remains disabled.
