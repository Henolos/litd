import itertools,json,statistics
# Synthetic dependency experiment, not a combat engine.
attrs=['force','endurance','dexterite','agilite','perception','intelligence','volonte']
roles={'melee':['force','endurance','dexterite','agilite','perception','volonte'],'distance':['endurance','dexterite','agilite','perception','volonte'],'magie':['endurance','agilite','perception','intelligence','volonte']}
# Marginal utility under three explicit alternative assumptions.
out={}
for scheme in ['specialise','force_double','mental_transversal']:
 rows=[]
 for role,used in roles.items():
  for a in attrs:
   weights={x:int(x in used) for x in attrs}
   if scheme=='force_double' and role=='melee': weights['force']=2
   if scheme=='mental_transversal': weights['intelligence']=1
   for base in [0.25,.5,.75]:
    before=sum(weights.values())*base
    after=before+weights[a]*.1
    rows.append({'role':role,'attribute':a,'base':base,'gain':round(after-before,8)})
 out[scheme]={'n':len(rows),'zero':sum(r['gain']==0 for r in rows),'max_gain':max(r['gain'] for r in rows),'rows':rows}
assert out['force_double']['max_gain']==.2
assert out['specialise']['max_gain']==.1
assert out['mental_transversal']['zero']<out['specialise']['zero']
with open('/mnt/data/combat01_v13_results.json','w') as f:json.dump(out,f,indent=2)
print({k:{x:y for x,y in v.items() if x!='rows'} for k,v in out.items()})
