import json,itertools,math
from pathlib import Path
from combat01_v8 import battle,BASE,policies
N=240
# independent seeds beyond V8; mirrored pairs are not independent
out={}
for label,c in [('base',BASE),('arm90',BASE|{'armchance':.9}),('leg95',BASE|{'legchance':.95}),('combo22',BASE|{'combo':2.2}),('noreserve',BASE|{'reserve':False})]:
 rows={}
 for p,q in itertools.combinations(policies,2):
  w=l=d=react=0
  for seed in range(1000,1000+N):
   a,n=battle('C',seed,(p,q),('balanced','balanced'),c)
   b,o=battle('C',seed,(q,p),('balanced','balanced'),c,True)
   assert b==(-1 if a==-1 else 1-a) and n==o
   w+=a==0;l+=a==1;d+=a==-1;react+=n
  rows[p+':'+q]=[w,l,d,react]
 out[label]=rows
 print(label,flush=True)
Path(__file__).with_name('combat01_v9_results.json').write_text(json.dumps({'seeds':N,'results':out},indent=2))
