# COM-BENCH — experimental integration contract (draft)

Existing registry entry: COM-BENCH / LAB-01, disabled. No gameplay rule adopted.
Reference: NIST, Raunak and Olsen (2021), https://doi.org/10.1109/MET52542.2021.00015 — metamorphic verification of simulation models.

Keep manifest04.json and its 17 historical sources unchanged. The current runner only reads legacy/ and the historical manifest; introduce an explicitly separate experimental source manifest and source root through the existing runner, with backward-compatible defaults, before enabling COM-BENCH. Do not copy the runner or silently change the historical integrity check.

Candidates: REF (no extra protection), A (progressive resistance), B (diminishing duration/intensity), C (temporary protection). Earlier numerical settings are provisional hypotheses, not rules. Use identical input event schedules and preassigned random draws across candidates; distinguish affliction identity, duration and affected functions. Protection must not erase injuries or act as treatment. Separate damage and affliction immunity.

Scenarios: T01 repeated affliction; T02 two alternating afflictions; T03 three alternating; T04 multiple opponents; T05 damage preservation; T06 anatomical impairment; T07 natural immunity; T08 hero/enemy symmetry; T09 recovery after attacks stop; T10 treatment reset exploit; T11 prolonged boss; T12 adversarial loops.

Independent checker: inspect event traces without calling candidate transition functions; verify symmetry under camp relabeling, immunity, injury persistence, causal ordering and termination. Negative fixtures must demonstrate rejection. Record seeds, event schedules, versions, hashes, per-scenario metrics and failures. Do not select a winner until all required scenarios and invariants have evidence. Existing weights: permanent control 25%, alternation 20%, anatomy/damage/immunity 20%, tactical usefulness 15%, recovery/treatment 10%, simplicity/reproducibility 10%; scoring thresholds remain unspecified.

Status: contract only; no new simulation, no activation, no Godot or SaveManager changes. Research before further design choices. Preserve historical failures.
