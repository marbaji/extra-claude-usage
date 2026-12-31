import json,re,math
K=json.load(open('round2/key.json')); g=lambda a,b:(a-b+180)%360-180; E=[]
for n,k in sorted(K.items()):
    try: d=json.loads(re.findall(r'\{"bearing".*\}',open(f'round2/out/{n}-1-astra.txt').read())[-1])
    except Exception: print(n,'no answer'); continue
    if k['answer'] is None: print(n,k['note'],'->',d['subtitle'],d['bearing'],d['confidence'],d['how'][:200]); continue
    e=g(d['bearing'],k['answer']); e=-e if k['mirror'] else e; E.append(e); print(n,'said',d['bearing'],'scientists',k['answer'],'miss',round(e),d['subtitle'],d['confidence'],k['video'][7:-9],'hand runs',k['hand_runs'])
print('within 30:',sum(abs(e)<=30 for e in E),'of',len(E),'| average miss, mirroring undone',round(sum(E)/len(E),1),'| typical size',sorted(abs(round(e)) for e in E))
