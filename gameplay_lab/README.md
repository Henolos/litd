# GAMEPLAY-LAB-01

## Current status — 2026-12-03

The laboratory runner and its integrity workflow are merged into `main` by PR [#682](https://github.com/Henolos/litd/pull/682), merge commit `c257be2b865aff4a01dc02538a7d90f46be3112a`.

The latest recorded successful remote `LAB-CHECK` is run [47065545388](https://github.com/Henolos/litd/actions/runs/47065545388), job `144111491159`. It ran before the merge against PR #682's test-merge ref. Its logs confirm:

- `LAB_INTEGRITY_OK`: all 17 historical-source hashes matched.
- `LAB_BASELINE_OK 28/28`: every protected baseline test was present exactly once.
- `LAB_UNITTESTS_OK 77/77`: all 77 unit and fixture tests passed under Python 3.13 on Ubuntu 24.04.
- Locked dependency installation succeeded; pip-audit reported no known vulnerabilities in its current advisory source.

A subsequent manual LAB-CHECK on main at c257be2 succeeded: run [47175971666](https://github.com/Henolos/litd/actions/runs/47175971666), job 144501787734, 17/17 hashes, 28/28 baseline, 77/77 tests. PR #683 was closed without merging because the workflow is already present on main. PR #687 adds five synthetic AFF fixtures; its separate 82-test evidence does not establish a full campaign.

## What the lab contains

The lab preserves historical combat scripts and provides a campaign runner, explicit registry, and separate experimental source area. Historical scenarios remain disabled by default. A preliminary COM-BENCH simulator and trace checker exist as experimental prototypes; `manifest_experimental.json` is empty and COM-BENCH remains disabled. No gameplay rule or candidate has been adopted.

## Remaining gameplay evidence

The 77 passing tests verify the harness and unit fixtures. They do **not** mean that COM-BENCH scenarios T01–T12 have been executed. The contract now records what each existing fixture covers and what is missing before a scenario can be considered executed and scored.

The full historical scenario corpus has not been run as a campaign. The COM-BENCH prototype has not been run against the Godot game. Windows support is unverified, and the runner is not an operating-system sandbox: do not run untrusted scenario scripts.

See the master-document register and `registry/com-bench-contract.md` for evidence, per-scenario gaps, and the next validation gates.
