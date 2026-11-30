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
    call(sys.executable,"-m","SCons","platform="+("windows" if sys.platform=="win32" else "linux"),"target=template_debug","arch=x86_64","-j2",cwd=root)
    for p in (root/"demo/addons/godot-sqlite/bin").glob("*"):
        if p.is_file(): print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
