"""ref.py PREFIX SECONDS : Whisper scores for both readings with the real, silenced and swapped sound, plus freely sampled readings"""
import json,sys,os,time,re,subprocess,numpy as np,mlx.core as mx
sys.path.insert(0,'code');from acoustic import *
src=open('code/propose.py').read();exec(src[src.index('mx.random.seed'):src.index('t=time.time()')])
pref,lim=sys.argv[1],float(sys.argv[2]);S=json.load(open('test2/key.json'))+json.load(open('test2/fakes.json'));Wh=json.load(open('test2/where.json'))
path=lambda f:{'886a':'audio/nl-886-008a.mp3','886b':'audio/nl-886-008b.mp3'}.get(f,f"audio/t428/{f[-1]}.mp3" if f.startswith('t428') else f'audio/trial/{f}.mp3')
def cut(f,a,b): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',path(f),'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
out=f'out/ref-{pref}.json';R=json.load(open(out)) if os.path.exists(out) else {}
I=[x for x in S if x['id'] in Wh and x['id'].startswith(pref)];t=time.time()
for n,x in enumerate(I):
    if x['id'] in R: continue
    if time.time()-t>lim: break
    w=Wh[x['id']];a0=max(0,w['t0']-5);y=cut(w['file'],a0,w['t1']+3);p,q=int((w['t0']-a0-.05)*16000),int((w['t1']-a0+.05)*16000)
    o=Wh[I[(n+7)%len(I)]['id']];z=cut(o['file'],o['t0'],o['t0']+(q-p)/16000);sw=y.copy();sw[p:q]=np.resize(z,q-p);si=y.copy();si[p:q]=0
    ks=max(0,14-0);pre=' '.join(u for u in x['pre'] if u!='GAP');post=' '.join(u for u in x['post'][:4] if u!='GAP');A,B=(x['official'],x['wh']) if 'wh' in x else (x['a'],x['b'])
    e={k:enc(v) for k,v in dict(real=y,silent=si,swap=sw).items()};r={}
    for k in('real','swap'):
        cn={}
        for tp in(.4,.8):
            for h in sample(e[k],pre,8,tp,12):
                for c in cutpost(h,x['post'][:3]): cn[c]=cn.get(c,0)+1
        cs=[c for c,_ in sorted(cn.items(),key=lambda u:-u[1])][:24] or [""];v=lp(e[k],pre,cs+[A,B],post);sl=lp(e['silent'],pre,[A,B],post);j=int(np.argmax(v[:len(cs)]))
        r[k]=dict(A=float(v[-2]),B=float(v[-1]),sA=float(sl[0]),sB=float(sl[1]),free=float(v[j]),free_text=cs[j])
    R[x['id']]=r;json.dump(R,open(out,'w'),indent=1)
print(pref,len(R),'of',len(I),round(time.time()-t),'s')
