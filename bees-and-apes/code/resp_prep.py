import json,random
W='response-2026-12-31'; K=json.load(open(W+'/key.json')); r=random.Random(12); src=json.load(open('test-2026-12-30b/key.json')); paper=lambda n: src[K[n]['old']]['src'].split('_')[0]; B=[]
for m,z in (('whole',(3,3,3,3,2)),('after',(3,3,3,2))):
    L=[n for n in K if K[n]['mode']==m]
    while True:
        r.shuffle(L); b=[]; i=0
        for q in z: b.append(L[i:i+q]); i+=q
        if all(len({paper(n) for n in x})==len(x) for x in b): break
    B+=b
p=open('openended-2026-12-31/prompt_1.txt').read(); old=json.load(open('openended-2026-12-31/batches.json'))[0]; OK=json.load(open('openended-2026-12-31/key.json')); a='- Each recording was cut before the other animal responds.\n- Some recordings may contain no signal at all.\n'; assert a in p
p=p.replace(a,"- A recording may show a gesture, what the other animal does next, or both. In published studies, a gesture's meaning is set by what the other animal does next that satisfies the signaller.\n- Some recordings may contain no signal at all.\n")
lst='\n'.join(f"{n}: {OK[n]['species']}" for n in old); assert lst in p and ', '.join(old) in p
for i,b in enumerate(B,1): open(f'{W}/prompt_{i}.txt','w').write(p.replace(', '.join(old),', '.join(b)).replace(lst,'\n'.join(f"{n}: {K[n]['species']}" for n in b)))
json.dump(B,open(W+'/batches.json','w')); print([len(b) for b in B])
