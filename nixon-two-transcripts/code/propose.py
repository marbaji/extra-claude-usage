"""propose.py OUT PREFIX... : sample candidate fills from the sound given the printed words before the gap; score each by real minus silenced sound"""
import json,sys,re,os,time,numpy as np,soundfile as sf,mlx.core as mx
sys.path.insert(0,'code');out=sys.argv[1];pref=tuple(sys.argv[2:])
from acoustic import *
from extract import anchors
C=json.load(open(os.environ.get('CLIPS','test/clips.json')));A=anchors();R=json.load(open(out)) if os.path.exists(out) else {}
mx.random.seed(17);clean=lambda q:re.sub(r"\s+",' ',re.sub(r"[^a-z' ]",' ',q.lower())).strip()
def sample(a,pre,n,temp,T):
    p=mx.array([list(tk.sot_sequence)+[tk.no_timestamps]+tk.encode(' '+pre)]*n);aa=mx.repeat(a,n,0);L,kv,_=m.decoder(p,aa);out=[]
    for _ in range(T):
        l=L[:,-1].astype(mx.float32)/temp;q=mx.random.categorical(l);out.append(q);L,kv,_=m.decoder(q[:,None],aa,kv_cache=kv);mx.eval(q,L,kv)
    o=np.array(mx.stack(out,1));r=[]
    for s in o:
        s=list(s);e=next((i for i,x in enumerate(s) if x>=tk.eot),len(s));r.append(tk.decode([int(x) for x in s[:e]]))
    return r
def cutpost(c,post):
    "words before the printed words that follow resume; several cut points are kept as separate candidates"
    w=clean(c).split();P=post[:3];r=set()
    for j in range(len(w)+1):
        if j<len(w) and w[j] in P[:2]: r.add(' '.join(w[:j]))
    for j in range(1,min(8,len(w))+1): r.add(' '.join(w[:j]))
    return r
t=time.time()
for i,c in C.items():
    if not i.startswith(pref) or i in R: continue
    x,sr=sf.read(c['wav']);g0,g1=int(c['g0']*sr),int(c['g1']*sr);a0=max(0,g0-6*sr);a1=g1+4*sr;z=x.copy();z[g0:g1]=0
    a,s=enc(x[a0:a1]),enc(z[a0:a1]);pre=' '.join(A[i][0][-14:]);post=A[i][1][:4];cnt={}
    for tp in(.5,.8,1.0):
        for _ in range(2):
            for y in sample(a,pre,8,tp,12):
                for q in cutpost(y,post): cnt[q]=cnt.get(q,0)+1
    cs=['']+[q for q,_ in sorted(cnt.items(),key=lambda u:-u[1]) if q][:70]
    f,b=lp(a,pre,cs,' '.join(post)),lp(s,pre,cs,' '.join(post))
    R[i]=[dict(c=q,n=cnt.get(q,0),real=round(float(u),2),silent=round(float(v),2)) for q,u,v in zip(cs,f,b)];json.dump(R,open(out,'w'))
print(len(R),'clips',round(time.time()-t),'s')
