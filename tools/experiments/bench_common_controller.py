"""Common persistence pilot across isolated candidate runners.

Each candidate keeps its native runner. The controller requires identical
markers for readback, abort, idempotency, conflicts, revision gaps, and batch atomicity.
This is a parity pilot, not the 40-scenario benchmark.
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPERIMENTS = Path(__file__).resolve().parent
EXPECTED = (
    "BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0",
    "BENCH_COMMON_ABORT_INVISIBLE PASS",
    "BENCH_COMMON_IDEMPOTENT_REPLAY PASS",
    "BENCH_COMMON_CONFLICT_REJECTED PASS",
    "BENCH_COMMON_REVISION_GAP_REJECTED PASS",
    "BENCH_COMMON_MULTI_EVENT_ATOMICITY PASS",
    "BENCH_COMMON_BACKUP_RESTORE PASS",
    "BENCH_COMMON_HISTORY_1000 PASS count=1000",
    "BENCH_COMMON_HISTORY_10000 PASS count=10000",
    "BENCH_COMMON_HISTORY_100000 PASS count=100000",
    "BENCH_COMMON_PERSISTED_REPLAY PASS",
)


def command_for(candidate: str, temp: Path) -> list[str]:
    py = sys.executable
    if candidate == "sqlite-gdextension":
        return [py, str(EXPERIMENTS / "build_sqlite_candidate.py")]
    if candidate == "lmdb":
        return [py, str(EXPERIMENTS / "bench_common_initial.py"), "lmdb"]
    if candidate == "redb":
        return [
            "cargo", "run", "--locked", "--manifest-path",
            str(EXPERIMENTS / "bench_redb" / "Cargo.toml"), "--",
            str(temp / "candidate.redb"),
        ]
    if candidate == "godot-journal":
        return [py, str(EXPERIMENTS / "run_godot_journal_lab.py")]
    raise ValueError(f"unknown candidate: {candidate}")


def run(candidate: str) -> None:
    with tempfile.TemporaryDirectory(prefix=f"litd-common-{candidate}-") as tmp:
        cmd = command_for(candidate, Path(tmp))
        print("BENCH_COMMON_CANDIDATE", candidate, flush=True)
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=3600)
        output = result.stdout + "\n" + result.stderr
        print(output, end="" if output.endswith("\n") else "\n", flush=True)
        if result.returncode:
            raise RuntimeError(f"{candidate} runner exited {result.returncode}")
        lines = set(output.splitlines())
        missing = [marker for marker in EXPECTED if marker not in lines]
        if missing:
            raise RuntimeError(f"{candidate} omitted common results: {missing}")
        print("BENCH_COMMON_CONTROLLER PASS", candidate, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate", choices=["sqlite-gdextension", "lmdb", "redb", "godot-journal"])
    run(parser.parse_args().candidate)
