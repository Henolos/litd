"""Five independent timing repetitions of the existing differential benchmark."""
import json,sys,subprocess,tempfile,statistics
from pathlib import Path
here=Path(__file__).resolve().parent
ref=Path(sys.argv[1]).resolve()
runs=[]
with tempfile.TemporaryDirectory() as td:
    for i in range(5):
        out=Path(td)/f"run-{i}.json"
        p=subprocess.run([sys.executable,str(here/"combined.py"),str(ref),str(here/"fixtures.json"),str(out)],capture_output=True,text=True,timeout=900)
        if not out.exists():raise RuntimeError(p.stderr or p.stdout)
        data=json.loads(out.read_text());runs.append({"returncode":p.returncode,**data})
summary=[]
for mode in ("reference","sector","combined"):
    for j,row in enumerate(runs[0]["results"][mode]):
        rows=[r["results"][mode][j] for r in runs]
        summary.append({"mode":mode,"id":row["id"],"seconds_median":statistics.median(x["seconds"] for x in rows),"seconds_min":min(x["seconds"] for x in rows),"seconds_max":max(x["seconds"] for x in rows),"states": [x["states"] for x in rows],"statuses":[x["status"] for x in rows],"memory_statuses":[x["memory_status"] for x in rows],"peak_bytes":[x["peak"] for x in rows],"stable":all(all(x[k]==row[k] for k in ("id","status","reason","states","exits","abandoned")) for x in rows)})
Path("map-bench-repeat.json").write_text(json.dumps({"runs":runs,"summary":summary},indent=2)+"\n")
for row in summary:print(json.dumps(row),flush=True)
sys.exit(int(any(r["returncode"] for r in runs) or any(not x["stable"] for x in summary)))
