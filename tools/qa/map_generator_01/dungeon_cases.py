import json
from pathlib import Path
from region import generate_region
from dungeon import attach_dungeon
def cases():
    rows=[]
    for i in range(100):
        r=attach_dungeon(str(i),generate_region(str(i),"region-01","dep-"+str(i),["q"+str(j) for j in range(i%4)]))
        d=r["dungeons"][r["roles"]["dungeon"]]
        rows.append({"id":"dungeon-"+str(i),"expected":"valid","graph":d["graph"]})
    return rows
if __name__=="__main__":
    Path("dungeon-cases.json").write_text(json.dumps({"cases":cases()}))
