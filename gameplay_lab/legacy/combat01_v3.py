import json, tempfile, os, time, statistics, copy, hashlib
from pathlib import Path
# Experimental shared rules, not approved LITD formulas.
def state():
 return dict(parts={'left':{'grip':100,'health':100},'right':{'grip':100,'health':100},'heart':{'vital':True,'health':100}},skill=80,pa=1,hp=100,dead=False,effects={},receipts=[])
def capacities(m,s):
 p=s['parts']; loss=sum(x.get('grip',0)*(100-x['health']) for x in p.values()); base=sum(x.get('grip',0)*100 for x in p.values())
 if m=='A': return (base-loss)//100
 if m=='B': return sum(x.get('grip',0)*x['health'] for x in p.values())//100
 return sum(x.get('grip',0)*x['health'] for x in p.values())//100
# B and C intentionally equivalent here: no invented architectural advantage.
def viable(s):return not s['dead'] and all(x['health']>0 for x in s['parts'].values() if x.get('vital'))
def allowed(m,s,part):return viable(s) and s['pa']==1 and s['parts'].get(part,{}).get('grip',0)*s['parts'].get(part,{}).get('health',0)>=5000 and capacities(m,s)>=50
def intercept(m,s,part,adjacent):
 if not adjacent or not allowed(m,s,part):return False
 s['pa']=0;return True
def effect(s,key,source,parent=None):
 if parent is not None and parent not in s['effects']:return False
 if key in s['effects']:return False
 s['effects'][key]={'source':source,'parent':parent};return True
def damage(s,key,n):
 if key in s['receipts']:return False
 s['hp']=max(0,s['hp']-n);s['dead']=s['hp']==0;s['receipts'].append(key);return True
def save(path,s,interrupt=False):
 payload=json.dumps(s,sort_keys=True,separators=(',',':')).encode(); envelope=json.dumps({'data':payload.decode(),'sha':hashlib.sha256(payload).hexdigest()}).encode(); tmp=path.with_suffix('.tmp')
 with tmp.open('wb') as f:f.write(envelope);f.flush();os.fsync(f.fileno())
 if interrupt:return
 os.replace(tmp,path);fd=os.open(path.parent,os.O_RDONLY);os.fsync(fd);os.close(fd)
def load(path):
 e=json.loads(path.read_bytes());p=e['data'].encode();
 if hashlib.sha256(p).hexdigest()!=e['sha']:raise ValueError('integrity')
 return json.loads(p)
def cases(m):
 r={};s=state();s['parts']['left']['health']=20
 r['local_left']=not allowed(m,s,'left');r['local_right']=allowed(m,s,'right');r['intercept_success']=intercept(m,s,'right',True);r['intercept_repeat']=not intercept(m,s,'right',True)
 s=state();r['intercept_distance']=not intercept(m,s,'right',False) and s['pa']==1
 s['parts']['heart']['health']=0;r['vital_failure']=not allowed(m,s,'right');del s['parts']['heart'];r['nonhuman_no_heart']=allowed(m,s,'right')
 s=state();s['parts']['left']['grip']=40;r['partial_prosthesis']=not allowed(m,s,'left');s['parts']['left']['grip']=100;r['full_prosthesis']=allowed(m,s,'left')
 s['parts'].update({str(i):{'grip':100,'health':100} for i in range(4)});r['six_limbs']=capacities(m,s)==600
 r['effect_root']=effect(s,'a','enemy');r['effect_chain']=effect(s,'b','enemy','a');r['effect_duplicate']=not effect(s,'b','enemy','a');r['effect_missing_parent']=not effect(s,'c','enemy','missing');r['effect_cycle']=not effect(s,'a','enemy','b');r['source_preserved']=s['effects']['b']['source']=='enemy'
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/'save.json';save(p,s);r['disk_roundtrip']=load(p)==s;damage(s,'fatal',100);save(p,s,True);r['prepublish_interruption']=not load(p)['dead'];save(p,s);t=load(p);r['death_persisted']=t['dead'];r['replay_no_duplicate']=not damage(t,'fatal',100) and t['receipts']==['fatal'];r['dead_no_action']=not allowed(m,t,'right');e=json.loads(p.read_bytes());e['data']=e['data'].replace('100','101',1);p.write_text(json.dumps(e));
  try:load(p);r['corruption_rejected']=False
  except ValueError:r['corruption_rejected']=True
 return r
if __name__=='__main__':
 results={m:cases(m) for m in 'ABC'}; bench={}; corpus=[state() for _ in range(1000)]
 for m in 'ABC':
  times=[]
  for _ in range(7):
   t=time.perf_counter();checksum=sum(capacities(m,s) for _ in range(20) for s in corpus);times.append(time.perf_counter()-t)
  bench[m]={'median_ms':statistics.median(times)*1000,'samples_ms':[x*1000 for x in times],'calls_per_sample':20000,'checksum':checksum}
 print(json.dumps({'cases':results,'benchmark':bench},indent=2))
