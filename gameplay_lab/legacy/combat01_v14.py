import json, hashlib
from pathlib import Path
# Synthetic, independent functional model; not copied from upstream.
def score(parts, function):
    return sum(p['integrity']*p['functions'].get(function,0) for p in parts)
def part(integrity=1, **functions): return dict(integrity=integrity,functions=functions)
def resolve(parts, mastery, fatigue=0):
    grip=score(parts,'grip'); lift=score(parts,'lift')
    allowed=grip>=1 and lift>=1
    return dict(allowed=allowed, effectiveness=mastery*min(1,grip,lift)*(1-fatigue) if allowed else 0, mastery=mastery)
def recompute(base,effects):
    unique={e[0]:e[1] for e in effects}
    return base*__import__('math').prod(unique.values())
rows=[]
def check(name,actual,expected): rows.append(dict(name=name,actual=actual,expected=expected,passed=actual==expected))
hand=part(grip=1,lift=1); lost=part(0,grip=1,lift=1); shield=part(block=1)
check('intact',resolve([hand],80)['effectiveness'],80)
check('amputated',resolve([lost],80)['allowed'],False)
check('mastery preserved',resolve([lost],80)['mastery'],80)
check('partial prosthesis',resolve([part(grip=.5,lift=.5)],80)['allowed'],False)
check('full prosthesis',resolve([hand],80)['effectiveness'],80)
check('extra shield limb cannot grip',resolve([lost,shield],80)['allowed'],False)
check('extra shield limb can block',score([lost,shield],'block'),1)
check('six functional limbs',score([hand]*6,'grip'),6)
check('one injured limb does not impair separate shield',score([lost,shield],'block'),1)
check('fatigue reduces effectiveness',resolve([hand],80,.25)['effectiveness'],60)
check('no effect duplication',recompute(100,[('wound',.8),('wound',.8)]),80)
check('effect removal',recompute(100,[]),100)
check('recalculation stable',len(set(recompute(100,[('wound',.8)]) for _ in range(100))),1)
check('roundtrip',resolve(json.loads(json.dumps([hand,shield])),80),resolve([hand,shield],80))
# Compare dependency structure, not gameplay value: V13 linear gains invariant to base.
old=json.loads(Path('/mnt/data/combat01_v13_results.json').read_text())
linear=all(len({r['gain'] for r in s['rows'] if r['role']==role and r['attribute']==a})==1 for s in old.values() for role in ['melee','distance','magie'] for a in ['force','endurance','dexterite','agilite','perception','intelligence','volonte'])
check('V13 gains invariant to base',linear,True)
result=dict(tests=rows,passed=sum(r['passed'] for r in rows),total=len(rows),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
Path('/mnt/data/combat01_v14_results.json').write_text(json.dumps(result,indent=2)); print(result['passed'],result['total']); assert all(r['passed'] for r in rows)
