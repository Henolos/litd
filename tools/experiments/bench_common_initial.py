"""Shared initial contract checks for existing Python ledger adapters.
Not the full 40-scenario benchmark; no production imports.
"""
import argparse
import tempfile
from pathlib import Path
from bench_reference_oracle import verify

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def run(factory):
    first = {"id":"a","base":0,"kind":"death","hero":"h1"}
    reward = {"id":"b","base":1,"kind":"reward","reward":"r1","gold":7}
    with tempfile.TemporaryDirectory(prefix="litd-common-") as tmp:
        path = Path(tmp) / "candidate"
        a = factory(path)
        try:
            a.begin(); a.apply(first); a.abort()
            require(a.recover() == [], "aborted event persisted")
            print("BENCH_COMMON_ABORT_INVISIBLE PASS")
            a.begin(); a.apply(first); a.apply(reward); a.commit()
        finally:
            a.close()
        a = factory(path)
        try:
            actual = a.recover()
            require(actual == [first,reward], "committed ledger mismatch")
            verify(actual, {"revision":2,"dead":["h1"],"rewards":["r1"],"gold":7})
            print("BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0")
            a.begin(); a.apply(first); a.commit()
            require(a.recover() == [first,reward], "duplicate persisted")
            print("BENCH_COMMON_IDEMPOTENT_REPLAY PASS")
            for bad, marker in [
                (dict(first,hero="h2"), "BENCH_COMMON_CONFLICT_REJECTED PASS"),
                (dict(reward,id="c",base=9), "BENCH_COMMON_REVISION_GAP_REJECTED PASS"),
            ]:
                a.begin()
                try:
                    a.apply(bad)
                except ValueError:
                    pass
                else:
                    raise AssertionError("invalid event accepted")
                finally:
                    a.abort()
                require(a.recover() == [first,reward], "rejected event changed ledger")
                print(marker)

            batch_one = {"id":"c","base":2,"kind":"batch_probe","value":"one"}
            batch_two = {"id":"d","base":3,"kind":"batch_probe","value":"two"}
            baseline = [first, reward]

            a.begin()
            a.apply(batch_one)
            try:
                a.apply(dict(batch_two, base=99))
            except ValueError:
                pass
            else:
                raise AssertionError("invalid second batch event accepted")
            finally:
                a.abort()
            require(a.recover() == baseline, "invalid batch partially persisted")

            a.begin(); a.apply(batch_one); a.apply(batch_two); a.abort()
            require(a.recover() == baseline, "aborted valid batch persisted")

            a.begin(); a.apply(batch_one); a.apply(batch_two); a.commit()
            a.close()
            a = factory(path)
            expected_batch = baseline + [batch_one, batch_two]
            require(a.recover() == expected_batch, "committed batch readback mismatch")
            print("BENCH_COMMON_MULTI_EVENT_ATOMICITY PASS")
        finally:
            a.close()


class BatchAdapter:
    """Single-writer experimental bridge; backend validates each pending batch."""
    def __init__(self, path, command):
        self.path = path
        self.command = command
        self.pending = None
    def call(self, op, events=()):
        import json, subprocess, os
        self.path.mkdir(exist_ok=True)
        request = self.path / "request.json"
        request.write_text(json.dumps({"op":op,"events":list(events)}), encoding="utf-8")
        env = dict(os.environ, LITD_JOURNAL_LAB_DIR=str(self.path), LITD_JOURNAL_REQUEST=str(request))
        result = subprocess.run(self.command, env=env, capture_output=True, text=True, timeout=120, check=True)
        if "SCRIPT ERROR:" in result.stdout + result.stderr:
            raise RuntimeError(result.stdout + result.stderr)
        rows = [line.removeprefix("BENCH_COMMON_RESULT ") for line in result.stdout.splitlines() if line.startswith("BENCH_COMMON_RESULT ")]
        if len(rows) != 1:
            raise RuntimeError("missing or ambiguous backend result")
        response = json.loads(rows[0])
        if not response.get("ok"):
            if response.get("error") in ("conflict","revision"):
                raise ValueError(response["error"])
            raise RuntimeError(response)
        return response
    def begin(self):
        if self.pending is not None:
            raise RuntimeError("transaction active")
        self.pending = []
    def apply(self, event):
        if self.pending is None:
            raise RuntimeError("no transaction")
        self.call("abort", self.pending + [event])
        self.pending.append(event)
    def commit(self):
        if self.pending is None:
            raise RuntimeError("no transaction")
        self.call("commit", self.pending)
        self.pending = None
    def abort(self):
        self.pending = None
    def recover(self):
        return self.call("recover")["events"]
    def close(self):
        self.abort()



def run_backup_restore(factory, name):
    """Quiescent snapshot/restore; not a live backup or power-loss test."""
    import shutil
    first = {"id":"a","base":0,"kind":"death","hero":"h1"}
    second = {"id":"b","base":1,"kind":"reward","reward":"r1","gold":7}
    third = {"id":"c","base":2,"kind":"reward","reward":"r2","gold":8}
    directory_store = name in ("lmdb", "godot")
    with tempfile.TemporaryDirectory(prefix=f"litd-backup-{name}-") as tmp:
        root = Path(tmp)
        source = root / ("source" if directory_store else "source.db")
        snapshot = root / ("snapshot" if directory_store else "snapshot.db")
        restored = root / ("restored" if directory_store else "restored.db")
        a = factory(source)
        try:
            a.begin(); a.apply(first); a.apply(second); a.commit()
            if name == "sqlite":
                checkpoint = a.db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
                require(checkpoint is not None and checkpoint[0] == 0, "SQLite snapshot checkpoint")
        finally:
            a.close()
        if name == "sqlite":
            require(not Path(str(source) + "-wal").exists() and not Path(str(source) + "-shm").exists(), "SQLite snapshot has no live sidecars")
        if source.is_dir():
            shutil.copytree(source, snapshot)
        else:
            shutil.copy2(source, snapshot)
        a = factory(source)
        try:
            a.begin(); a.apply(third); a.commit()
            require(a.recover() == [first, second, third], "source mutation after snapshot")
        finally:
            a.close()
        if snapshot.is_dir():
            shutil.copytree(snapshot, restored)
        else:
            shutil.copy2(snapshot, restored)
        b = factory(restored)
        try:
            actual = b.recover()
            require(actual == [first, second], "restored snapshot differs")
            verify(actual, {"revision":2,"dead":["h1"],"rewards":["r1"],"gold":7})
        finally:
            b.close()
    print("BENCH_COMMON_BACKUP_RESTORE PASS", flush=True)

def run_history(factory):
    """Persist deterministic history prefixes at the contract's approved scale thresholds."""
    events = [
        {"id": f"history-{i:06d}", "base": i, "kind": "history", "hero": "h1", "amount": i}
        for i in range(100000)
    ]
    milestones = (1000, 10000, 100000)
    with tempfile.TemporaryDirectory(prefix="litd-history-") as tmp:
        path = Path(tmp) / "candidate"
        a = factory(path)
        previous = 0
        for target in milestones:
            try:
                for offset in range(previous, target, 1000):
                    batch = events[offset:offset + 1000]
                    if isinstance(a, BatchAdapter):
                        # External native runners accept one normalized batch per process.
                        a.call("commit", batch)
                    else:
                        a.begin()
                        for event in batch:
                            a.apply(event)
                        a.commit()
            finally:
                a.close()
            a = factory(path)
            try:
                actual = a.recover()
                require(actual == events[:target], f"{target}-event history changed after reopen")
            finally:
                a.close()
            print(f"BENCH_COMMON_HISTORY_{target} PASS count={target}", flush=True)
            previous = target
            if target != milestones[-1]:
                a = factory(path)



        # Reopen the confirmed ledger, replay an identical transaction ID, and
        # require the recovered state to remain unchanged.
        a = factory(path)
        try:
            if isinstance(a, BatchAdapter):
                a.call("commit", [events[0]])
            else:
                a.begin()
                a.apply(events[0])
                a.commit()
            require(a.recover() == events, "persisted duplicate changed recovered history")
        finally:
            a.close()
        print("BENCH_COMMON_PERSISTED_REPLAY PASS", flush=True)

def interruption_events():
    return [
        {"id":"a","base":0,"kind":"death","hero":"h1"},
        {"id":"b","base":1,"kind":"reward","reward":"r1","gold":7},
        {"id":"c","base":2,"kind":"reward","reward":"r2","gold":8},
    ]

def interruption_child(factory, path, stage):
    import os
    a = factory(path)
    a.begin()
    for event in interruption_events()[1:]:
        a.apply(event)
    if stage == "after":
        a.commit()
    os._exit(18 if stage == "after" else 17)

def run_interruptions(factory, name, repetitions):
    import subprocess, sys
    events = interruption_events()
    with tempfile.TemporaryDirectory(prefix="litd-interrupt-") as tmp:
        for stage in ("before", "after"):
            for i in range(repetitions):
                path = Path(tmp) / f"{stage}-{i}"
                a = factory(path)
                try:
                    a.begin(); a.apply(events[0]); a.commit()
                finally:
                    a.close()
                result = subprocess.run([sys.executable, __file__, name,
                    "--interrupt-child", str(path), stage], timeout=30)
                require(result.returncode == (18 if stage == "after" else 17),
                        "unexpected interruption exit")
                a = factory(path)
                try:
                    actual = a.recover()
                    require(actual == (events if stage == "after" else events[:1]),
                            "interruption readback mismatch")
                    verify(actual, {"revision":3 if stage == "after" else 1,
                        "dead":["h1"], "rewards":["r1","r2"] if stage == "after" else [],
                        "gold":15 if stage == "after" else 0})
                finally:
                    a.close()
            print(f"BENCH_{name.upper()}_INTERRUPTION PASS {stage} repetitions={repetitions}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("candidate", choices=["sqlite","lmdb","godot","redb"])
    p.add_argument("--interrupt-child", nargs=2)
    p.add_argument("--interrupt-repetitions", type=int, default=None)
    p.add_argument("--command", nargs=argparse.REMAINDER)
    args = p.parse_args()
    name = args.candidate
    if name == "sqlite":
        from bench_sqlite_adapter import SQLiteAdapter as factory
    elif name == "lmdb":
        from bench_lmdb_adapter import LMDBAdapter as factory
    else:
        if not args.command:
            p.error("--command required for external candidate")
        factory = lambda path: BatchAdapter(path, args.command)
    if args.interrupt_child:
        if name not in ("sqlite","lmdb") or args.interrupt_child[1] not in ("before","after"):
            p.error("invalid interruption child")
        interruption_child(factory, Path(args.interrupt_child[0]), args.interrupt_child[1])
    run(factory)
    run_history(factory)
    run_backup_restore(factory, name)
    if name in ("sqlite","lmdb"):
        repetitions = args.interrupt_repetitions if args.interrupt_repetitions is not None else int(__import__("os").environ.get("LITD_BENCH_INTERRUPT_REPETITIONS", "10"))
        if not 1 <= repetitions <= 100:
            p.error("repetitions must be 1..100")
        run_interruptions(factory, name, repetitions)
    print("BENCH_COMMON_INITIAL PASS", name)
