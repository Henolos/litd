"""Read-only qualification of the historical map integration."""
import subprocess
import tempfile
from pathlib import Path

BASE = "7378f5aad6b07a7ad41cf640144d45dd782b1167"
SOURCE = "12c6a772b1ae0664f20e114d37baafff61e2c37b"
DOC = "docs/conception/LITD1_DOCUMENT_MAITRE.md"

def git(*args, cwd=None, check=True):
    return subprocess.run(["git", *args], cwd=cwd, check=check,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)

def paths(a, b):
    return set(git("diff", "--name-only", "-z", a, b).stdout.decode().rstrip("\0").split("\0")) - {""}

def blob(ref, path, cwd=None):
    return git("rev-parse", f"{ref}:{path}", cwd=cwd).stdout.strip()

def main():
    common = git("merge-base", BASE, SOURCE).stdout.decode().strip()
    changed = paths(common, SOURCE)
    if len(changed) != 68 or paths(common, BASE) & changed != {DOC}:
        raise RuntimeError("Unexpected scope or overlap")
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp) / "work"
        git("worktree", "add", "--detach", str(work), BASE)
        try:
            result = git("merge", "--no-commit", "--no-ff", SOURCE, cwd=work, check=False)
            conflicts = set(git("diff", "--name-only", "--diff-filter=U", "-z", cwd=work).stdout.decode().rstrip("\0").split("\0")) - {""}
            if result.returncode != 1 or conflicts != {DOC}:
                raise RuntimeError(f"Unexpected merge outcome: {conflicts}")
            for path in sorted(changed - {DOC}):
                if blob("", path, work) != blob(SOURCE, path):
                    raise RuntimeError(f"Blob mismatch: {path}")
            print("MAP_RECONCILE_TECHNICAL_OK 67/67; document conflict pending")
        finally:
            git("worktree", "remove", "--force", str(work))
if __name__ == "__main__":
    main()
