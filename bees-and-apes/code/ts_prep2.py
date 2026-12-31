"""ts_prep2.py <repeat> <model>: builds step 2 from the saved step 1 answers. Lists come from the data file by code, alphabetical, no counts."""
import json,sys,glob,random
from ts_lib import *
k,m=sys.argv[1:]; O=json.load(open('openended-2026-12-31/key.json')); R=json.load(open('response-2026-12-31/key.json')); end={v['old']:n for n,v in R.items() if v['mode']=='after'}; T=table(); L=[]; S={}
for f in sorted(glob.glob(f'{W}out/1_*-{k}-{m}.txt')):
    for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()):
        d=json.loads(l); o=O[d['clip']]; forms={norm(x):x for x in T[o['species']]}; g=forms.get(norm(d['gesture'])); ms=sorted(T[o['species']][g]) if g else []; S[o['old']]=dict(d,form=g,list=ms)
        if o['category']!='NONE' and g: L.append((end[o['old']],o,d,g,ms))
assert len(S)==14,len(S); json.dump(S,open(f'{W}step1-{k}-{m}.json','w'),indent=1); random.Random(int(k)*7+len(m)).shuffle(L); B=[L[i:i+3] for i in range(0,len(L),3)]
dic=open('dictionary-2026-12-31/dictionary-apes.txt').read(); gl=dic[dic.index('PART 4. GOALS'):]
for q,b in enumerate(B,1):
    items='\n\n'.join(f"{n} ({o['species']})\nThe gesture, seen just before this recording starts: {d['movement']}\nPublished name of the gesture: {g}\nMeanings published for it: "+'; '.join(ms) for n,o,d,g,ms in b)
    open(f'{W}prompt2_{q}_{k}_{m}.txt','w').write(f"""You are working out what an ape's gesture meant from what happened next. A gesture's meaning is the change in the other animal's behaviour that satisfied the signaller.

In the current folder there is one subfolder per recording: {', '.join(x[0] for x in b)}. Each holds clip.mp4 (sound removed), still frames named by their time in the clip, and sheet.jpg, an overview of the frames in order. Look at sheet.jpg first, then open the frames that matter at full size. You may use Python (python3, with Pillow and numpy) and ffmpeg (ffmpeg) to crop, enlarge, or pull more frames. Work only in the current folder. Do not search the web.

Each recording starts just AFTER a gesture. The gesture was described and named by someone who did not see this part, and may be wrong. For each recording, watch what happens and pick the ONE published meaning from its list that fits what happens, copied exactly, or: none of these. You may not use a meaning that is not on that recording's list.

{items}

For reference, the scientists' definitions of goals (names may differ slightly; only the lists above may be used as answers):
{gl}

End your answer with exactly one line of JSON per recording and nothing after them:
{{"clip":"x00","happens":"what happens, one sentence","meaning":"...","confidence":0}}
""")
json.dump([[x[0] for x in b] for b in B],open(f'{W}batches2_{k}_{m}.json','w')); print(k,m,'with a listed gesture:',len(L),'lists',[len(x[4]) for x in L])
