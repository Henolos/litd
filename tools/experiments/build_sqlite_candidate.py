import hashlib, pathlib, subprocess, tempfile, urllib.request, zipfile, sys, shutil
ROOT="9cbdb225823ee111342ce32fe451e066eb92cc6e"
CPP="5ffd70e34d0ab87009a9f0ffa3361bc8f4b09731"
EXPECTED="32d5424f97e0a7fc5ed2f6335afbb58be4e0298bd7117a34e39d345ff13d859e"
def call(*args,cwd=None): subprocess.run(args,cwd=cwd,check=True)
with tempfile.TemporaryDirectory(prefix="litd-extension-") as tmp:
    root=pathlib.Path(tmp)/"source"
    call("git","clone","--no-checkout","https://github.com/2shady4u/godot-sqlite.git",str(root))
    call("git","checkout","--detach",ROOT,cwd=root)
    call("git","submodule","update","--init","--recursive",cwd=root)
    assert subprocess.check_output(["git","rev-parse","HEAD"],cwd=root/"godot-cpp",text=True).strip()==CPP
    archive=pathlib.Path(tmp)/"sqlite.zip"
    urllib.request.urlretrieve("https://sqlite.org/2026/sqlite-amalgamation-3510300.zip",archive)
    with zipfile.ZipFile(archive) as z:
        prefix="sqlite-amalgamation-3510300/"
        c=z.read(prefix+"sqlite3.c")
        assert hashlib.sha3_256(c).hexdigest()==EXPECTED
        h=z.read(prefix+"sqlite3.h")
        print("sqlite3.h SHA256",hashlib.sha256(h).hexdigest(),flush=True)
        for name,data in [("sqlite3.c",c),("sqlite3.h",h)]: (root/"src/sqlite"/name).write_bytes(data)
    cpp=root/"src/gdsqlite.cpp"
    source=cpp.read_text(encoding="utf-8")
    for name in ("enable_load_extension","load_extension"):
        start=source.index("int SQLite::"+name+"(")
        end=source.index("\n}",start)+2
        body=source[start:end]
        assert "sqlite3_"+name in body
        source=source[:start]+body.split("{",1)[0]+"{ return SQLITE_ERROR; }"+source[end:]
    cpp.write_text(source,encoding="utf-8")
    sc=root/"SConstruct"
    source=sc.read_text()
    marker='env.Append(CPPPATH=["src/"])'
    assert source.count(marker)==1
    sc.write_text(source.replace(marker,marker+'\nenv.Append(CPPDEFINES=["SQLITE_OMIT_LOAD_EXTENSION"])'))
    call(sys.executable,"-m","SCons","platform="+("windows" if sys.platform=="win32" else "linux"),"target=template_debug","arch=x86_64","-j2",cwd=root)
    for p in (root/"demo/addons/godot-sqlite/bin").glob("*"):
        if p.is_file(): print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
    project=pathlib.Path(tmp)/"project"
    project.mkdir()
    (project/"project.godot").write_text('config_version=5\n[application]\nconfig/name="DEV02 isolated SQLite"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
    addon=project/"addons/godot-sqlite"
    shutil.copytree(root/"demo/addons/godot-sqlite",addon)
    shutil.copyfile(pathlib.Path(__file__).with_name("godot_sqlite_smoke.gd"),project/"smoke.gd")
    binaries=list((addon/"bin").glob("*.dll" if sys.platform=="win32" else "*.so"))
    assert binaries, "missing compiled library"
    asset="Godot_v4.7.2-stable_"+("win64.exe.zip" if sys.platform=="win32" else "linux.x86_64.zip")
    digest="731980f9608d61333e5baf54a2ef17210acc7a538446c0cb9969f002aca1e953" if sys.platform=="win32" else "cadd3204e728a35d3f13adb7fd0d7902636b79f6b95c40c265eb73b6c35329e4"
    engine=pathlib.Path(tmp)/"engine.zip"
    urllib.request.urlretrieve("https://github.com/godotengine/godot-builds/releases/download/4.7.2-stable/"+asset,engine)
    assert hashlib.sha256(engine.read_bytes()).hexdigest()==digest
    with zipfile.ZipFile(engine) as z: z.extractall(pathlib.Path(tmp)/"engine")
    exe=next((pathlib.Path(tmp)/"engine").rglob("*console.exe" if sys.platform=="win32" else "Godot_v4.7.2-stable_linux.x86_64"))
    exe.chmod(0o755)
    import os
    env=dict(os.environ,LITD_SQLITE_LAB_DIR=str(project))
    # Differential control: identical engine, empty project, no extension.
    control=pathlib.Path(tmp)/"control"
    control.mkdir()
    shutil.copyfile(project/"project.godot",control/"project.godot")
    result=subprocess.run([str(exe),"--headless","--editor","--path",str(control),"--import","--quit"],env=env,capture_output=True,text=True,timeout=180)
    print(result.stdout+"\n"+result.stderr,flush=True)
    print("GODOT_CONTROL_EXIT",result.returncode,flush=True)
    assert result.returncode==0, "engine-only control failed"
    immediate=pathlib.Path(tmp)/"immediate"
    shutil.copytree(project,immediate)
    immediate_env=dict(env,LITD_SQLITE_LAB_DIR=str(immediate))
    diagnostic=subprocess.run([str(exe),"--headless","--editor","--path",str(immediate),"--import","--quit"],env=immediate_env,capture_output=True,text=True,timeout=180)
    print(diagnostic.stdout+"\n"+diagnostic.stderr,flush=True)
    print("GODOT_IMMEDIATE_IMPORT_EXIT",diagnostic.returncode,flush=True)
    if diagnostic.returncode != 0:
        print("GODOT_IMMEDIATE_IMPORT_UNRESOLVED",flush=True)
    # Upstream reports a cold-start GDExtension documentation race on Godot 4.7.2.
    # Pre-register the extension to test the documented CI containment separately.
    prepared=pathlib.Path(tmp)/"prepared"
    shutil.copytree(project,prepared)
    cache=prepared/".godot"
    cache.mkdir()
    (cache/"extension_list.cfg").write_text("res://addons/godot-sqlite/gdsqlite.gdextension\n",encoding="utf-8")
    prepared_env=dict(env,LITD_SQLITE_LAB_DIR=str(prepared))
    prepared_result=subprocess.run([str(exe),"--headless","--path",str(prepared),"--import","--quit"],env=prepared_env,capture_output=True,text=True,timeout=180)
    prepared_log=prepared_result.stdout+"\n"+prepared_result.stderr
    print(prepared_log,flush=True)
    print("GODOT_PRESEEDED_IMPORT_EXIT",prepared_result.returncode,flush=True)
    assert prepared_result.returncode==0 and "SCRIPT ERROR:" not in prepared_log, "pre-seeded extension import failed"
    for args in [ ["--headless","--editor","--path",str(project),"--import","--frame-delay","1000","--quit"], ["--headless","--path",str(project),"--script","res://smoke.gd"] ]:
        result=subprocess.run([str(exe),*args],env=env,capture_output=True,text=True,timeout=180)
        log=result.stdout+"\n"+result.stderr
        print(log,flush=True)
        print("GODOT_STAGE", args, "exit", result.returncode, flush=True)
        assert result.returncode==0 and "SCRIPT ERROR:" not in log, f"Godot stage failed: {args}, exit={result.returncode}"
        if "--script" in args: assert "SQL_LAB_SMOKE_COMPLETE" in log

    # Quiescent backup snapshot: close_db() has completed and WAL sidecars must be gone.
    live_db = project / "smoke.db"
    if not live_db.is_file():
        raise RuntimeError("SQLite source database missing after smoke")
    if pathlib.Path(str(live_db) + "-wal").exists() or pathlib.Path(str(live_db) + "-shm").exists():
        raise RuntimeError("SQLite sidecars remain after close; refusing a main-file-only snapshot")
    snapshot_dir = pathlib.Path(tmp) / "backup-snapshot"
    snapshot_dir.mkdir()
    snapshot_db = snapshot_dir / "smoke.db"
    shutil.copy2(live_db, snapshot_db)
    append_env = dict(env, LITD_SQLITE_LAB_DIR=str(project), LITD_SQLITE_BACKUP_MODE="append")
    append_result = subprocess.run([str(exe), "--headless", "--path", str(project), "--script", "res://smoke.gd"], env=append_env, capture_output=True, text=True, timeout=120)
    append_log = append_result.stdout + "\n" + append_result.stderr
    print(append_log, flush=True)
    assert append_result.returncode == 0 and "BENCH_SQLITE_BACKUP_SOURCE_MUTATION PASS" in append_log
    restored_dir = pathlib.Path(tmp) / "backup-restored"
    restored_dir.mkdir()
    shutil.copy2(snapshot_db, restored_dir / "smoke.db")
    restore_env = dict(env, LITD_SQLITE_LAB_DIR=str(restored_dir), LITD_SQLITE_BACKUP_MODE="verify")
    restore_result = subprocess.run([str(exe), "--headless", "--path", str(project), "--script", "res://smoke.gd"], env=restore_env, capture_output=True, text=True, timeout=120)
    restore_log = restore_result.stdout + "\n" + restore_result.stderr
    print(restore_log, flush=True)
    assert restore_result.returncode == 0 and "BENCH_COMMON_BACKUP_RESTORE PASS" in restore_log

    # Kill the actual engine process at a synchronized checkpoint.
    import json, queue, threading
    command = [str(exe), "--headless", "--path", str(project), "--script", "res://smoke.gd"]
    def stage_env(folder, stage):
        return dict(env, LITD_SQLITE_LAB_DIR=str(folder), LITD_SQLITE_INTERRUPT=stage)
    first = {"id":"a","base":0,"kind":"death","hero":"h1","amount":0}
    batch = [{"id":"b","base":1,"kind":"reward","hero":"r1","amount":7}, {"id":"c","base":2,"kind":"reward","hero":"r2","amount":8}]
    repetitions = int(os.environ.get("LITD_SQLITE_INTERRUPT_REPETITIONS", "1"))
    if not 1 <= repetitions <= 100:
        raise ValueError("LITD_SQLITE_INTERRUPT_REPETITIONS must be 1..100")
    for stage in ("before", "after"):
        for repetition in range(repetitions):
            folder = pathlib.Path(tmp) / f"interrupt-{stage}-{repetition:03d}"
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
            if len(rows) != 1 or rows[0] != expected:
                raise RuntimeError(f"SQLite interruption readback mismatch: {rows}")
        print("BENCH_SQLITE_GDEXTENSION_INTERRUPTION PASS", stage, "repetitions=", repetitions, flush=True)
