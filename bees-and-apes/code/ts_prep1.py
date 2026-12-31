import json,random
from ts_lib import *
O=json.load(open('openended-2026-12-31/key.json')); R=json.load(open('response-2026-12-31/key.json')); src=json.load(open('test-2026-12-30b/key.json')); use=sorted({k['old'] for k in R.values()}); L=[n for n in O if O[n]['old'] in use]; assert len(L)==14
r=random.Random(77); paper=lambda n: src[O[n]['old']]['src'].split('_')[0]
while True:
    r.shuffle(L); B=[L[0:3],L[3:6],L[6:9],L[9:12],L[12:14]]
    if all(len({paper(n) for n in b})==len(b) for b in B): break
p=open('openended-2026-12-31/prompt_1.txt').read(); b0=json.load(open('openended-2026-12-31/batches.json'))[0]; lst='\n'.join(f"{n}: {O[n]['species']}" for n in b0)
i=p.index('Judge each recording separately.'); j=p.index(lst); k=p.index('End your answer with')
mid="""Judge each recording separately. For each one give:
- movement: what the signalling animal does with its body, one sentence, with the time, and which animal it is (for example "the one on the left").
- signal: yes, or no if you see no signal.
- gesture: the one gesture form this is, copied exactly from PART 1 of the dictionary, from the list for this species. If no form in that list fits, write: not listed.
- meaning: the most likely meaning here, copied exactly from the meanings PART 1 lists for that form in this species (without the number). If the gesture is not listed, write: not listed.
- confidence: 0 to 100 that the meaning is right.
- recognised: no, or the name of the study, film or individual if you recognise this very footage.
Give your best gesture and meaning even when signal is no.

"""
end="""End your answer with exactly one line of JSON per recording and nothing after them:
{"clip":"x00","movement":"...","signal":"yes","gesture":"...","meaning":"...","confidence":0,"recognised":"no"}
"""
for q,b in enumerate(B,1): open(f'{W}prompt1_{q}.txt','w').write((p[:i]+mid+p[j:k]+end).replace(', '.join(b0),', '.join(b)).replace(lst,'\n'.join(f"{n}: {O[n]['species']}" for n in b)))
json.dump(B,open(W+'batches1.json','w')); print(B)
