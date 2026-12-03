import json, copy, itertools, unittest
# Three representations with equal functional requirements; illustrative, not LITD runtime.
def encode(model, limbs):
    if model=='A': return {'base_grip':sum(g for g,h in limbs),'loss':sum(g*(1-h) for g,h in limbs)}
    if model=='B': return {'effective_grip':sum(g*h for g,h in limbs)}
    return {'limbs':[list(x) for x in limbs]}
def grip(model,s):
    if model=='A': return s['base_grip']-s['loss']
    if model=='B': return s['effective_grip']
    return sum(g*h for g,h in s['limbs'])
def state(model, limbs=((1,1),(1,1)),pa=1):
    return dict(body=encode(model,limbs),pa=pa,skill=80,hp=100,effects={},receipts=[],dead=False)
def apply(s,eid,damage):
    if eid in s['receipts']: return
    s['hp']=max(0,s['hp']-damage);s['dead']=s['hp']==0;s['receipts'].append(eid)
def allowed(m,s,need=1): return not s['dead'] and s['pa']>=1 and grip(m,s['body'])+1e-9>=need
def act(m,s,need=1):
    if not allowed(m,s,need):return False
    s['pa']-=1;return True
def combo(m,a,b):
    if not all(allowed(m,s) for s in (a,b)) or a is b:return False
    a['pa']-=1;b['pa']-=1;return True
def score(s):return s['skill']*max(0,1-sum(s['effects'].values()))
def cases(m):
    out={}
    for name,limbs,need,want in [('intact',[(1,1),(1,1)],2,True),('amputation',[(1,0),(1,1)],2,False),('one_hand',[(1,0),(1,1)],1,True),('partial_prosthesis',[(.4,1),(1,1)],2,False),('full_prosthesis',[(1,1),(1,1)],2,True),('six_arms',[(1,1)]*6,3,True),('no_grip',[(0,1)]*2,1,False),('injury',[(1,.5)]*2,2,False)]:out[name]=allowed(m,state(m,limbs),need)==want
    s=state(m);out['single_pa']=act(m,s) and not act(m,s)
    a,b=state(m),state(m,pa=0);out['combo_atomic_failure']=not combo(m,a,b) and a['pa']==1
    a,b=state(m),state(m);out['combo_success']=combo(m,a,b) and a['pa']==b['pa']==0
    a=state(m);out['combo_self']=not combo(m,a,a) and a['pa']==1
    s=state(m);s['effects']['fatigue']=.2;s['effects']['poison']=.1;out['stack']=abs(score(s)-56)<1e-9
    s['effects']['fatigue']=.2;out['refresh']=abs(score(s)-56)<1e-9
    del s['effects']['poison'];out['remove']=abs(score(s)-64)<1e-9
    out['recalc']=score(s)==score(s)==64
    apply(s,'death',100);r=json.loads(json.dumps(s));apply(r,'death',100);out['replay']=r['hp']==0 and r['receipts']==['death'];out['dead_no_action']=not act(m,r)
    out['roundtrip']=json.loads(json.dumps(s))==s
    # Aggregate representations cannot recover local state without extra storage.
    x=encode(m,[(1,.2),(1,.8)]);y=encode(m,[(1,.8),(1,.2)]);out['local_identity']=x!=y
    return out
if __name__=='__main__':
    results={m:cases(m) for m in 'ABC'}
    print(json.dumps(results,indent=2))
