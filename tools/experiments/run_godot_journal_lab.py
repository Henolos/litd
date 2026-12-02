"""Run native journal independently of SQLite extension compilation."""
import hashlib, os, pathlib, subprocess, sys, tempfile, urllib.request, zipfile, shutil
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
