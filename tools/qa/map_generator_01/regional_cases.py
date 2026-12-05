import json
from pathlib import Path
from region import generate_region
def cases():
    rows=[]
    for i in range(100):
        g=generate_region(str(i),"region-01","dep-"+str(i),["q"+str(j) for j in range(i%4)])
        rows.append({"id":"region-"+str(i),"expected":"valid","graph":g["graph"]})
    return rows
if __name__=="__main__":
    Path("regional-cases.json").write_text(json.dumps({"cases":cases()}))
