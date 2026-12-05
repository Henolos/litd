import hashlib,json,os,sys,subprocess,uuid,shutil,re,platform,importlib.metadata
from pathlib import Path
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from contextlib import contextmanager

@contextmanager
def campaign_lock(root):
 import fcntl
 p=root/"campaign.lockfile"
 fd=os.open(p,os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
 try:
  try: fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError: raise FileExistsError("campaign already active")
  yield
 finally: os.close(fd)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,data):
 t=p.with_name(p.name+'.'+uuid.uuid4().hex+'.tmp');t.write_text(json.dumps(data,indent=2));t.replace(p)
def name(n):
 if not isinstance(n,str) or not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*',n) or n in ('.','..'):raise ValueError('unsafe filename')
 return n
def environment():
 return {**{k:os.environ[k] for k in ('SYSTEMROOT','WINDIR') if k in os.environ},'PYTHONHASHSEED':'0','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONNOUSERSITE':'1'}
def runtime():
 return [sys.version,platform.platform(),sha(Path(__file__)),sorted((d.metadata['Name'],d.version) for d in importlib.metadata.distributions() if d.metadata['Name'])]
def execute(root,registry,manifest,*,source_kind='legacy'):
 if source_kind not in ('legacy','experimental'):raise ValueError('unknown source kind')
 root=Path(root).resolve();source=root/source_kind;runs=root/'runs';runs.mkdir(exist_ok=True)
 if runs.is_symlink() or source.is_symlink():raise ValueError('symlink directory')
 for n in manifest:name(n)
 for spec in registry:
  for n in [spec['script'],spec['output'],*spec['dependencies']]:name(n)
  if spec['output'] in [spec['script'],*spec['dependencies']]:raise ValueError('output collision')
  Draft202012Validator.check_schema(spec['schema'])
 with campaign_lock(root):
  results=[];rt=runtime()
  for spec in registry:
   fingerprint=hashlib.sha256(json.dumps([spec,manifest,rt,source_kind],sort_keys=True).encode()).hexdigest()
   d=runs/uuid.uuid4().hex;d.mkdir();w=d/'work';w.mkdir();s={'id':d.name,'scenario':spec['id'],'fingerprint':fingerprint,'status':'running'};save(d/'state.json',s)
   try:
    for n,h in manifest.items():
     p=source/n
     if p.is_symlink() or not p.is_file() or sha(p)!=h:raise ValueError('missing or modified source: '+n)
    for p in runs.glob('*/state.json'):
     try:
      old=json.loads(p.read_text());o=p.parent/'work'/spec['output']
      if old.get('fingerprint')==fingerprint and old.get('status')=='completed' and not o.is_symlink() and o.is_file() and sha(o)==old.get('output_sha256'):
       Draft202012Validator(spec['schema']).validate(json.loads(o.read_text()));s.update(status='reused',previous=old['id']);break
     except (OSError,ValueError,ValidationError):continue
    if s['status']=='reused':continue
    for n in spec['dependencies']+[spec['script']]:
     if n not in manifest:raise ValueError('unregistered dependency: '+n)
     shutil.copy2(source/n,w/n)
    with (d/'stdout').open('wb') as out,(d/'stderr').open('wb') as err:
     r=subprocess.run([sys.executable,'-s',spec['script']],cwd=w,stdout=out,stderr=err,timeout=spec['timeout'],env=environment())
    s['exit_code']=r.returncode;p=w/spec['output']
    if p.is_symlink():raise ValueError('symlink output')
    data=json.loads(p.read_text());s['output_sha256']=sha(p)
    if r.returncode:raise ValueError('nonzero exit')
    Draft202012Validator(spec['schema']).validate(data);s['status']='completed'
   except subprocess.TimeoutExpired:s['status']='timeout'
   except Exception as e:s.update(status='failed',error=str(e))
   finally:save(d/'state.json',s);results.append(s)
  reports=root/'reports';reports.mkdir(exist_ok=True);
  if reports.is_symlink():raise ValueError('symlink reports')
  save(reports/(uuid.uuid4().hex+'.json'),results);return results

