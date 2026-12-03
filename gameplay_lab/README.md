# GAMEPLAY-LAB-01

## Current status — 2026-12-03

The laboratory runner and its integrity checks are on branch `dev/gameplay-lab-01`, PR #682 (open, draft, not merged). A recorded passing remote `LAB-CHECK` run on that PR is [run 47065209113](https://github.com/Henolos/litd/actions/runs/47065209113).

Verified in that run:

- `LAB_INTEGRITY_OK`: all 17 historical-source hashes matched.
- `LAB_BASELINE_OK 28/28`: every protected baseline test was present exactly once.
- `LAB_UNITTESTS_OK 77/77`: all 77 discovered unit and fixture tests passed under Python 3.13 on Ubuntu 24.04.
- The locked dependency installation succeeded and pip-audit reported no known vulnerabilities in its current advisory source.

The earlier `tests.log` is a historical local run (19 tests); it is not the latest CI result. The current result is recorded in the master document and in PR #682.

## What the lab contains

The lab preserves the historical combat scripts and provides a campaign runner, explicit registry, and separate experimental source area. Historical scenarios remain disabled by default. A preliminary COM-BENCH simulator and trace checker exist as experimental prototypes; `manifest_experimental.json` is empty and the COM-BENCH registry entry remains disabled. No gameplay rule has been adopted or changed.

## Limits and safe use

- The runner imports Linux `fcntl`; Windows has not been validated.
- The runner launches Python subprocesses but has no operating-system sandbox. Do not execute untrusted scenario scripts.
- The full historical scenario corpus has not been executed as a complete campaign. The 77 passing tests exercise the harness and fixtures; they do not prove full gameplay correctness.
- The COM-BENCH prototype has not been run against the Godot game or through the required T01–T12 scenario set. No candidate has been selected.
- Godot integration and a Windows run remain unverified. Historical V11 failure evidence is retained.

The code and workflow are still in PRs #682 and #683 and are not merged to `main`. Review the master-document register for the exact commits, evidence, and remaining gates.
