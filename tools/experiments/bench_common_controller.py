"""One controller for the first common persistence-readback case.

Each candidate keeps its native runner. The controller launches it, requires a
successful process exit, and checks the same canonical record marker in every
runner's output. This is a parity pilot, not the 40-scenario benchmark.
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPERIMENTS = Path(__file__).resolve().parent
EXPECTED = "BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0"


def command_for(candidate: str, temp: Path) -> list[str]:
    py = sys.executable
    if candidate == "sqlite-gdextension":
        return [py, str(EXPERIMENTS / "build_sqlite_candidate.py")]
    if candidate == "lmdb":
        return [py, str(EXPERIMENTS / "bench_lmdb_adapter.py")]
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
        if EXPECTED not in output.splitlines():
            raise RuntimeError(f"{candidate} did not emit the common readback result")
        print("BENCH_COMMON_CONTROLLER PASS", candidate, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate", choices=["sqlite-gdextension", "lmdb", "redb", "godot-journal"])
    run(parser.parse_args().candidate)
