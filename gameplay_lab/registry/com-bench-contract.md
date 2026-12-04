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


## T01–T12 execution readiness — 2026-12-03

This matrix separates existing unit fixtures from an executed COM-BENCH scenario. No T01–T12 scenario is currently declared executed or scored. The prototype is synthetic and is not connected to Godot.

| ID | Contracted scenario | Existing fixture coverage | Missing before scenario execution |
|---|---|---|---|
| T01 | Repeated affliction | Deterministic schedules and a short repeated-control fixture exist. | A scenario dataset, duration/metric definitions, and acceptance oracle are not specified. |
| T02 | Two alternating afflictions | Affliction identity and shared draws have unit tests. | A full alternating schedule and evaluation metrics are not specified. |
| T03 | Three alternating afflictions | The engine accepts ordered schedules; no T03 fixture is registered. | A three-affliction dataset and evaluation metrics are not specified. |
| T04 | Multiple opponents | Camp relabeling is tested on a small checker fixture. | The candidate engine has no multi-actor/opponent combat model or scenario dataset. |
| T05 | Damage preservation | The independent checker has synthetic expected-damage fixtures. | Candidate simulation does not model damage; no end-to-end scenario is registered. |
| T06 | Anatomical impairment | The checker tests synthetic capacity ceilings and injury persistence. | Candidate simulation does not model anatomical state; no scenario dataset or oracle is registered. |
| T07 | Natural immunity | The checker rejects an immunity bypass in a synthetic trace. | The candidate engine does not model natural-immunity inputs; no scenario run exists. |
| T08 | Hero/enemy symmetry | Actor relabeling is tested by a synthetic checker fixture. | Candidate simulation has not been run as matched hero/enemy traces. |
| T09 | Recovery after attacks stop | A short one-turn recovery unit test exists. | No scenario-level recovery window, outcome metrics, or repeated schedule is specified. |
| T10 | Treatment reset exploit | The checker has a synthetic treatment expectation fixture. | Candidate simulation has no treatment operation/state; no exploit sequence is registered. |
| T11 | Prolonged boss | No boss scenario is registered. | Target state, run length, metrics, and acceptance oracle are unspecified. |
| T12 | Adversarial loops | The runner has a per-scenario timeout; the engine iterates over a finite supplied schedule. | No adversarial scenario or model-level termination test is defined; the runner timeout alone does not prove model termination. |

### Execution rule

Before recording a T01–T12 result, define and version its input schedule, seed(s), initial state, expected invariants, measured metrics, and failure criteria. Keep candidate parameters labeled as hypotheses. Do not infer missing gameplay rules or thresholds from these fixtures, and do not select a candidate from unit-test success.

The method is consistent with the cited NIST/IEEE work on metamorphic testing for simulation verification and validation: relations can test consistency when a complete output oracle is unavailable, but they do not establish that the simulation represents the intended gameplay. Source: Raunak and Olsen, *Metamorphic Testing on the Continuum of Verification and Validation of Simulation Models* (2021), https://doi.org/10.1109/MET52542.2021.00015; [NIST publication page](https://csrc.nist.gov/pubs/conference/2021/06/02/metamorphic-testing-on-the-continuum-of-verificati/final).

**Status:** T01–T12 execution and scoring remain pending. No candidate selected; no gameplay rule adopted.


## AFF core — synthetic parameterized probe (2026-12-03)

- Isolated code: `gameplay_lab/experimental/com_bench_affliction_model.py`; fixtures: `gameplay_lab/test_com_bench_affliction_model.py`.
- Purpose: exercise selected T01–T03 invariants with caller-supplied values, without modifying Godot, the SaveManager, historical sources, the candidate engine, or the experimental manifest.
- T01 covers active-control reapplication without extending its expiry, a synthetic instance cap, and a negative fixture for refresh. The stack mode and numeric fixture values are test inputs, not adopted gameplay values.
- T02 covers the sufficient-fire branch, a caller-supplied sub-threshold reduction, separate optional burn state, and injury persistence. The fire threshold and reduction curve remain unresolved parameters; the helper does not choose them.
- T03 checks independent expiry/intensity tracking for synthetic gel, poison, and control effects. It asserts no general three-effect interaction.
- Remote proof: LAB-CHECK run 47077607125, job 144152818607, succeeded for PR #687 head `9191d8104dac6a16e01263e4c3310e275a96864f` (test merge commit `f08c4d04fc255fe1dca4a121684fc785dc60f99a`): `LAB_INTEGRITY_OK`, baseline 28/28, all 82 unit tests passed, including these five fixtures. Dependency audit, locked install, source/syntax checks succeeded. General CI run 47077607111 also passed, including Godot smoke; this does not validate gameplay in Godot.
- Local verification: five new unittest fixtures passed under Python 3.12.16; syntax compilation passed.
- Scope limit: these are unit-level transition fixtures, not a COM-BENCH campaign, gameplay balance, Godot integration, or candidate score. `manifest_experimental.json` remains empty and COM-BENCH remains disabled.


## Consolidation 2026-12-04
The readiness matrix above predates the five AFF fixtures; T01–T03 now have the additional unit coverage described in AFF core, but still lack complete scenario datasets and campaign evidence. Manual main LAB-CHECK run 47175971666 passed 77/77. No scenario enabled or scored.
