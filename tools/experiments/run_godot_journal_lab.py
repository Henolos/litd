"""Run native journal independently of SQLite extension compilation."""
import hashlib, json, os, pathlib, queue, subprocess, sys, tempfile, threading, time, urllib.request, zipfile, shutil


def run_interrupt_case(exe, project, root, stage):
    data = root / f"interrupt-{stage}"
    data.mkdir()
    command = [str(exe), "--headless", "--path", str(project), "--script", "res://journal.gd"]
    base_env = dict(os.environ, XDG_DATA_HOME=str(root / "xdg"), LITD_JOURNAL_LAB_DIR=str(data))

    seed_env = dict(base_env, LITD_JOURNAL_INTERRUPT="seed")
    seeded = subprocess.run(command, env=seed_env, capture_output=True, text=True, timeout=30)
    seed_log = seeded.stdout + "\n" + seeded.stderr
    if seeded.returncode or "SCRIPT ERROR:" in seed_log:
        raise RuntimeError(f"journal interruption seed failed: {seed_log}")

    child_env = dict(base_env, LITD_JOURNAL_INTERRUPT=stage)
    child = subprocess.Popen(command, env=child_env, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, bufsize=1)
    output = queue.Queue()
    def read_output():
        for line in child.stdout:
            output.put(line)
        output.put(None)
    reader = threading.Thread(target=read_output, daemon=True)
    reader.start()
    observed = []
    ready = False
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        try:
            line = output.get(timeout=0.25)
        except queue.Empty:
            if child.poll() is not None:
                break
            continue
        if line is None:
            break
        observed.append(line)
        if f"BENCH_INTERRUPT_READY {stage}" in line:
            ready = True
            child.terminate()
            break
    if not ready:
        if child.poll() is None:
            child.kill()
        child.wait(timeout=10)
        reader.join(timeout=2)
        raise RuntimeError(f"journal did not reach kill checkpoint {stage}: {''.join(observed)}")
    try:
        child.wait(timeout=10)
    except subprocess.TimeoutExpired:
        child.kill()
        child.wait(timeout=10)
        raise RuntimeError(f"journal process did not terminate at {stage}")
    reader.join(timeout=2)

    recover_env = dict(base_env, LITD_JOURNAL_INTERRUPT="recover")
    recovered = subprocess.run(command, env=recover_env, capture_output=True, text=True, timeout=30)
    recover_log = recovered.stdout + "\n" + recovered.stderr
    prefix = "BENCH_INTERRUPT_READBACK "
    rows = [line[len(prefix):] for line in recover_log.splitlines() if line.startswith(prefix)]
    expected = [
        {"id":"a","base":0,"kind":"death","hero":"h1"}
    ]
    if stage == "after":
        expected.extend([
            {"id":"b","base":1,"kind":"reward","reward":"r1","gold":7},
            {"id":"c","base":2,"kind":"reward","reward":"r2","gold":8},
        ])
    if recovered.returncode or "SCRIPT ERROR:" in recover_log or len(rows) != 1:
        raise RuntimeError(f"journal interruption recovery failed: {recover_log}")
    result = json.loads(rows[0])
    if result != {"ok": True, "events": expected}:
        raise AssertionError(f"journal interruption readback mismatch at {stage}: {result}")
    print(f"BENCH_GODOT_JOURNAL_INTERRUPTION PASS {stage}", flush=True)

with tempfile.TemporaryDirectory(prefix="litd-journal-") as tmp:
    root=pathlib.Path(tmp)
    win=sys.platform=="win32"
    asset="Godot_v4.7.2-stable_"+("win64.exe.zip" if win else "linux.x86_64.zip")
    digest="731980f9608d61333e5baf54a2ef17210acc7a538446c0cb9969f002aca1e953" if win else "cadd3204e728a35d3f13adb7fd0d7902636b79f6b95c40c265eb73b6c35329e4"
    archive=root/"engine.zip"
    urllib.request.urlretrieve("https://github.com/godotengine/godot-builds/releases/download/4.7.2-stable/"+asset,archive)
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=digest: raise RuntimeError("engine digest mismatch")
    with zipfile.ZipFile(archive) as z: z.extractall(root/"engine")
    exe=next((root/"engine").rglob("*console.exe" if win else "Godot_v4.7.2-stable_linux.x86_64"))
    exe.chmod(0o755)
    project=root/"project"; project.mkdir()
    data=root/"data"; data.mkdir()
    (project/"project.godot").write_text('config_version=5\n[application]\nconfig/name="DEV02 journal lab"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
    shutil.copyfile(pathlib.Path(__file__).with_name("bench_godot_journal.gd"),project/"journal.gd")
    env=dict(os.environ,LITD_JOURNAL_LAB_DIR=str(data),XDG_DATA_HOME=str(root/"xdg"))
    result=subprocess.run([str(exe),"--headless","--path",str(project),"--script","res://journal.gd"],env=env,capture_output=True,text=True,timeout=120)
    log=result.stdout+"\n"+result.stderr
    print(log,flush=True)
    if result.returncode or "SCRIPT ERROR:" in log or "BENCH_GODOT_JOURNAL_SMOKE PASS" not in log: raise RuntimeError(f"journal failed: {result.returncode}")

    # Keep the transaction driver away from the damaged smoke journal above.
    common_data = root / "common-data"
    common_data.mkdir()
    common_env = dict(env, LITD_JOURNAL_LAB_DIR=str(common_data))
    subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("bench_common_initial.py")), "godot", "--command", str(exe), "--headless", "--path", str(project), "--script", "res://journal.gd"], env=common_env, check=True, timeout=600)

    for stage in ("before", "after"):
        run_interrupt_case(exe, project, root, stage)

    # Kill the actual engine process at a synchronized checkpoint.
    import json, queue, threading
    command = [str(exe), "--headless", "--path", str(project), "--script", "res://journal.gd"]
    def stage_env(folder, stage):
        return dict(env, LITD_JOURNAL_LAB_DIR=str(folder), LITD_JOURNAL_INTERRUPT=stage, LITD_JOURNAL_REQUEST="")
    first = {"id":"a","base":0,"kind":"death","hero":"h1"}
    batch = [{"id":"b","base":1,"kind":"reward","reward":"r1","gold":7}, {"id":"c","base":2,"kind":"reward","reward":"r2","gold":8}]
    for stage in ("before", "after"):
        folder = root / ("interrupt-" + stage)
        folder.mkdir()
        subprocess.run(command, env=stage_env(folder,"seed"), check=True, timeout=30)
        child = subprocess.Popen(command, env=stage_env(folder,stage), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        lines = queue.Queue()
        def drain():
            for line in child.stdout:
                lines.put(line.strip())
            lines.put(None)
        reader = threading.Thread(target=drain, daemon=True)
        reader.start()
        import time
        deadline = time.monotonic() + 20
        try:
            while True:
                line = lines.get(timeout=max(0.01, deadline-time.monotonic()))
                if line is None or time.monotonic() >= deadline:
                    raise RuntimeError("interruption checkpoint not reached")
                if "SCRIPT ERROR:" in line:
                    raise RuntimeError(line)
                if line == "BENCH_INTERRUPT_READY " + stage:
                    break
            if child.poll() is not None:
                raise RuntimeError("child exited before kill")
            child.kill()
            child.wait(timeout=10)
        finally:
            if child.poll() is None:
                child.kill()
                child.wait(timeout=10)
            reader.join(timeout=5)
        recovered = subprocess.run(command, env=stage_env(folder,"recover"), capture_output=True, text=True, check=True, timeout=30)
        if "SCRIPT ERROR:" in recovered.stdout + recovered.stderr:
            raise RuntimeError(recovered.stdout + recovered.stderr)
        rows = [json.loads(line.removeprefix("BENCH_INTERRUPT_READBACK ")) for line in recovered.stdout.splitlines() if line.startswith("BENCH_INTERRUPT_READBACK ")]
        expected = [first] + (batch if stage == "after" else [])
        if len(rows) != 1 or rows[0] != {"ok":True,"events":expected}:
            raise RuntimeError(f"journal interruption readback mismatch: {rows}")
        print("BENCH_GODOT_INTERRUPTION PASS", stage, flush=True)

    # Deterministic torn-tail fixtures: corruption injection, not a physical crash.
    import struct
    folder = root / "torn-tail"
    folder.mkdir()
    subprocess.run(command, env=stage_env(folder,"seed"), check=True, timeout=30)
    journal = folder / "journal.bin"
    baseline = journal.read_bytes()
    payload = json.dumps(batch, separators=(",",":")).encode()
    frame = struct.pack("<I", len(payload)) + payload + hashlib.sha256(payload).digest()
    for cut in (1, 3, 4, 5, 4+len(payload)-1, 4+len(payload), len(frame)-1):
        journal.write_bytes(baseline + frame[:cut])
        result = subprocess.run(command, env=stage_env(folder,"recover"), capture_output=True, text=True, check=True, timeout=30)
        if "SCRIPT ERROR:" in result.stdout + result.stderr:
            raise RuntimeError(result.stdout + result.stderr)
        rows = [json.loads(line.removeprefix("BENCH_INTERRUPT_READBACK ")) for line in result.stdout.splitlines() if line.startswith("BENCH_INTERRUPT_READBACK ")]
        if len(rows) != 1 or rows[0].get("ok") is not False:
            raise RuntimeError(f"torn frame not rejected at {cut}: {rows}")
        if journal.read_bytes() != baseline + frame[:cut]:
            raise RuntimeError("recovery unexpectedly modified fixture")
        print("BENCH_GODOT_TORN_TAIL_REJECTED", cut, flush=True)
    journal.write_bytes(baseline + frame)
    result = subprocess.run(command, env=stage_env(folder,"recover"), capture_output=True, text=True, check=True, timeout=30)
    rows = [json.loads(line.removeprefix("BENCH_INTERRUPT_READBACK ")) for line in result.stdout.splitlines() if line.startswith("BENCH_INTERRUPT_READBACK ")]
    if "SCRIPT ERROR:" in result.stdout + result.stderr or rows != [{"ok":True,"events":[first]+batch}]:
        raise RuntimeError("complete frame positive control failed")
    print("BENCH_GODOT_TORN_TAIL_POSITIVE_CONTROL PASS", flush=True)
