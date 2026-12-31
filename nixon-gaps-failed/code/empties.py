import json,sys,random,difflib;sys.path.insert(0,'code')
from gaps import toks;from pairs import P;from locate import words,MAP
src={p[0]:p[1:] for p in P};c=[]
for conv in MAP:
    W=words(MAP[conv]);ok=None
    for t in src[conv]:
        X=[q[0] for q in toks(f'transcripts/{t}.txt')];good=set()
        for a,b,n in difflib.SequenceMatcher(None,X,[w[0] for w in W],autojunk=False).get_matching_blocks():
            if n>=3: good|={b+q for q in range(0,n-1)}
        ok=good if ok is None else ok&good
    for j in ok:
        if W[j][3]==W[j+1][3] and 1.5<=W[j+1][1]-W[j][2]<=9: c.append(dict(conv=conv,file=W[j][3],t0=W[j][2],t1=W[j+1][1],ctx=' '.join(w[0] for w in W[j-3:j+1])+' <> '+' '.join(w[0] for w in W[j+1:j+4])))
import subprocess,numpy as np
from locate_map import path
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',path(f),'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
au={f:pcm(f) for f in {x['file'] for x in c}};db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
def rel(x):
    a,b=int(x['t0']*8000),int(x['t1']*8000);y=au[x['file']];return db(y[a+1200:b-1200])-db(np.r_[y[max(0,a-32000):a],y[b:b+32000]])
for x in c: x['rel_db']=round(float(rel(x)),1)
print(len(c),'before loudness');c=[x for x in c if x['rel_db']<=-6];c.sort(key=lambda x:(x['file'],x['t0']))
random.Random(11).shuffle(c);print(len(c),'candidates')
c=[x for x in c if not (x['file']=='ex04' and abs(x['t0']-1179.2)<.2)]  # printed words 'That's right' sit here
o={}
for i,x in enumerate(c[:30]): o[f"{'EDEV' if i<10 else 'ETEST'}-{i:02d}"]=x
json.dump(o,open('test/empties.json','w'),indent=1)
for k,v in o.items(): print(k,v['file'],round(v['t0'],1),round(v['t1']-v['t0'],1),v['ctx'])
