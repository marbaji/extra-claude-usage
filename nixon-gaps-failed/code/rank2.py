"""Does the sound favour the official words over decoys? Score = logP(phrase | sound, words before) - logP(same | gap played backwards).
Control: a clearly printed phrase just after the gap, treated the same way."""
import json,sys,random,re,numpy as np,soundfile as sf,mlx.core as mx,time
import mlx_whisper
from mlx_whisper.audio import log_mel_spectrogram,pad_or_trim,N_FRAMES
from mlx_whisper.load_models import load_model
from mlx_whisper.tokenizer import get_tokenizer
S=sys.argv[1];m=load_model('mlx-community/whisper-large-v3-mlx',mx.float16)
tk=get_tokenizer(m.is_multilingual,num_languages=m.num_languages,language='en',task='transcribe')
K=[k for k in json.load(open('test/key.json')) if k['set']==S];C=json.load(open('test/clips.json'));K=[k for k in K if k['id'] in C]
def enc(x): return m.embed_audio(pad_or_trim(log_mel_spectrogram(x.astype(np.float32),n_mels=m.dims.n_mels),N_FRAMES,axis=-2).astype(mx.float16)[None])
def lp(a,pre,cs,post):
    r=[]
    for c in cs:
        p=tk.encode(' '+pre);q=tk.encode(' '+c+' '+post);t=list(tk.sot_sequence)+[tk.no_timestamps]+p+q
        L=m.decoder(mx.array([t]),a)[0][0].astype(mx.float32);L=L-mx.logsumexp(L,-1,keepdims=True)
        i=mx.arange(len(t)-len(q)-1,len(t)-1);r.append(float(L[i,mx.array(q)].sum()))
    return np.array(r)

mp=json.load(open('out/noaudio/map.json'));G={}
for f in('opus-1','opus-2','astra-1','astra-2'):
    t=open(f'out/noaudio/{f}.txt').read();a=json.loads(t[t.index('{'):t.rindex('}')+1])
    for q,v in a.items(): G.setdefault(mp[q],[]).append(v)
keys=[k['key'] for k in K];rows=[];t0=time.time()
nw=lambda z:len(z.split())
for n,k in enumerate(K):
    c=C[k['id']];x,sr=sf.read(c['wav']);g0,g1=int(c['g0']*sr),int(c['g1']*sr);a0=max(0,g0-6*sr);a1=g1+4*sr
    o=K[(n+5)%len(K)];oc=C[o['id']];z,_=sf.read(oc['wav']);h0=int(oc['g0']*sr);sw=x.copy();L=g1-g0;seg=z[h0:h0+L];seg=np.resize(seg,L);sw[g0:g1]=seg
    rv=x.copy();rv[g0:g1]=x[g0:g1][::-1];ze=x.copy();ze[g0:g1]=0
    pre=' '.join(w for w in k['pre'][-14:] if w!='gap');post=' '.join(w for w in k['post'][:4] if w!='gap')
    norm=lambda q:re.sub(r'[^a-z\' ]','',q.lower()).strip()
    guesses=[g for g in dict.fromkeys(norm(g) for g in G[k['id']]) if g and g!=norm(k['key'])]
    cs=[norm(k['key'])]+guesses+[norm(q) for q in keys if q!=k['key']]
    E={n_:enc(v[a0:a1]) for n_,v in dict(real=x,swap=sw,rev=rv,silent=ze).items()}
    P={n_:lp(e,pre,cs,post) for n_,e in E.items()}
    ng=len(guesses);ln=[abs(nw(q)-nw(cs[0]))<=1 for q in cs]
    r=lambda s,ix:int(sum(s[i]>s[0] for i in ix))+1
    allx=range(1,len(cs));gx=range(1,1+ng);lx=[i for i in allx if ln[i]]
    rows.append(dict(id=k['id'],key=cs[0],guesses=guesses,ng=ng,nlen=len(lx),
      **{f'{a}_{b}':r(P[a]-P['silent'],ix) for a in('real','swap','rev') for b,ix in(('all',allx),('guess',gx),('len',lx))},
      margin=[round(float((P['real']-P['silent'])[0]-(P['real']-P['silent'])[i]),1) for i in gx]))
json.dump(rows,open(f'out/rank2-{S}.json','w'),indent=1)
for b,nn in(('all',None),('guess','ng'),('len','nlen')):
    for a in('real','swap','rev'):
        print(b,a,'first',sum(q[f'{a}_{b}']==1 for q in rows),'of',len(rows),'expected by chance',round(sum(1/((q[nn] if nn else len(keys)+q['ng']-1)+1) for q in rows),1))
print(round(time.time()-t0),'s')
for q in rows: print(q['id'],'|',q['key'],'| rank among guesses',q['real_guess'],'/',q['ng']+1,'swapped',q['swap_guess'],'|',q['guesses'],q['margin'])
