"""hear2.py MODEL VARIANT PREFIX... : text models without timings; words are timed afterwards by a forced aligner"""
import json,sys,os,time,re,numpy as np,soundfile as sf
sys.path.insert(0,'code')
from prep import prep
from mlx_audio.stt.utils import load_model
model,var=sys.argv[1:3];pre=tuple(sys.argv[3:])
repo={'qwen':'mlx-community/Qwen3-ASR-1.7B-8bit','cohere':'mlx-community/cohere-transcribe-2.0-8bit','granite':'mlx-community/granite-speech-4.1-2b-nar-mlx'}[model]
m=load_model(repo);al=load_model('mlx-community/Qwen3-ForcedAligner-0.6B-8bit')
C=json.load(open('test/clips.json'));out=f'out/hear/{model}-{var}.json';R=json.load(open(out)) if os.path.exists(out) else {}
t=time.time()
for i,c in C.items():
    if not i.startswith(pre) or i in R: continue
    x,sr=sf.read(c['wav']);x,s=prep(x,sr,var)
    kw={'language':'English'} if model=='qwen' else {}
    r=m.generate(x,**kw);txt=r.text.strip();w=[]
    if txt:
        a=al.generate(x,text=txt,language='English');w=[(q.text,q.start_time,q.end_time) for q in a]
    a,b=c['g0']*s-.1,c['g1']*s+.1
    R[i]=dict(gap=' '.join(q[0] for q in w if a<=(q[1]+q[2])/2<=b),all=txt);json.dump(R,open(out,'w'),indent=1)
print(model,var,len(R),'clips',round(time.time()-t),'s')
