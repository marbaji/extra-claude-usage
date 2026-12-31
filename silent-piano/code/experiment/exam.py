"""The locked exam on the four held-out performances. usage: exam.py <weights> <cutoff> <outdir>. Run once per frozen version."""
from peaks import *;from sync import lag;import csv
w,h,out=sys.argv[1],float(sys.argv[2]),f'{ROOT}/runs/{sys.argv[3]}';os.makedirs(out,exist_ok=False)
HO=['bach','schubert','mozart','chopin'];ALL=HO+['clementi','badar'];m=net()
if w!='base':m.load_state_dict(torch.load(f'{ROOT}/checkpoints/{w}.pth',map_location=DEV))
rows=[];say=lambda *a:(print(*a,flush=True),open(f'{out}/log.txt','a').write(' '.join(map(str,a))+'\n'))
def add(test,c,v,k,e,**x):
    s=score(k,e);r=dict(test=test,piece=c,view=v,true=len(k),read=len(e),right=s['hits'],f1=s['f1'],found=s['found'],invented=s['invented'],f1_50ms=score(k,e,.05)['f1'],guess=guess(k),slid=slide(k,e),**x);rows.append(r);say(r);return r
def pool(test,v):
    R=[r for r in rows if r['test']==test and r['view']==v];a,b,c=(sum(r[x] for r in R) for x in('right','true','read'));g=sum(r['guess']*r['true'] for r in R)/b
    say('POOLED',test,v,f'score {200*a/(b+c):.1f} found {100*a/b:.1f} invented {100-100*a/c:.1f} guess {g:.1f} | right {a} true {b} read {c}')
def flip(x):
    F=np.float32([[-1,0,49*800/52],[0,1,0]]);return np.stack([cv2.warpAffine(i,F,(800,144),borderValue=10) for i in x])
N={};SHF={}
for c in HO:
    k=key(c);top=load(c,'top')
    for v in('top','left','right'):
        x=load(c,v);y=stretch(x);P=probs(m,y);np.save(f'{out}/p_{c}_{v}.npy',P.astype(np.float16));e=peaks(P,h)
        if v=='top':d=shift(k,e);q=d
        else:
            L=lag(top,x);q=d+L[0];say(c,v,'camera offset',L)
        e[:,:2]+=q;N[c,v]=e;SHF[c,v]=q;np.save(f'{out}/n_{c}_{v}.npy',e);add('angle',c,v,k,e,shift=round(q,3))
        # mirror: same frames flipped left to right; note p must come back as 124-p
        F=probs(m,flip(y));f=peaks(F,h);f[:,:2]+=q;K=k.copy();K[:,2]=124-K[:,2];K=K[(K[:,2]>=21)&(K[:,2]<=108)]
        add('mirror, against flipped notes',c,v,K,f);add('mirror, against original notes',c,v,k,f);np.save(f'{out}/f_{c}_{v}.npy',f)
for v in('top','left','right'):
    for t in('angle','mirror, against flipped notes','mirror, against original notes'):pool(t,v)
# film treatment: 24 pictures a second, cut between the two shoulder cameras every 4 seconds, each shot read on its own
for c in HO:
    X={v:stretch(load(c,v)) for v in('left','right')};n=min(map(len,X.values()));E=[]
    for j,a in enumerate(range(0,n-25,100)):
        v=('left','right')[j%2];b=min(n,a+100);i=np.arange(a,b);t=np.floor(i/25*24+1e-6)/24;fr=X[v][np.clip(np.round(t*25).astype(int),0,n-1)]
        e=peaks(probs(m,fr),h);e[:,:2]+=a/25*DRIFT+SHF[c,v];E.append(e)
    add('film cuts',c,'left/right',key(c),np.concatenate(E))
pool('film cuts','left/right')
# which soundtrack: 5 s excerpts, true notes among 20 candidates
rng=np.random.default_rng(2026);KS={c:key(c) for c in ALL}
def best(k,e): return max(score(k,e+np.array([z,z,0,0]))['f1'] for z in(-.1,-.05,0,.05,.1)) if len(k) else 0
for v in('left','right','top'):
    ok=tot=0;ties=0
    for c in HO:
        for a in np.arange(0,KS[c][-1,0]-5,5):
            K=KS[c];k=K[(K[:,0]>=a)&(K[:,0]<a+5)];e=N[c,v];e=e[(e[:,0]>=a)&(e[:,0]<a+5)].copy()
            if len(k)<5:continue
            e[:,:2]-=a;S=[]
            while len(S)<19:
                o=ALL[rng.integers(6)];b=rng.uniform(0,KS[o][-1,0]-5)
                if o==c and abs(b-a)<8:continue
                q=KS[o];q=q[(q[:,0]>=b)&(q[:,0]<b+5)].copy()
                if len(q)<5:continue
                q[:,:2]-=b;S.append(best(q,e))
            k=k.copy();k[:,:2]-=a;s=best(k,e);tot+=1;ok+=s>max(S)
            rows.append(dict(test='line-up',piece=c,view=v,start=float(a),true_score=s,best_other=max(S)))
    say('LINE-UP',v,ok,'of',tot,f'{100*ok/tot:.0f}% (guess 5%)')
# hands resting: gaps with no new note of 1.5 s or more, trimmed by 0.25 s at each end
for v in('top','left','right'):
    T=I=0
    for c in HO:
        on=np.r_[np.sort(KS[c][:,0]),len(load(c,v))/25*DRIFT+SHF[c,v]]
        for a,b in zip(on[:-1],on[1:]):
            if b-a>=1.5:T+=b-a-.5;I+=int(((N[c,v][:,0]>a+.25)&(N[c,v][:,0]<b-.25)).sum())
    say('RESTING',v,f'{I} invented in {T:.1f} s = {10*I/T:.2f} per 10 s')
f=sorted({k for r in rows for k in r});W=csv.DictWriter(open(f'{out}/results.csv','w'),f);W.writeheader();W.writerows(rows)
