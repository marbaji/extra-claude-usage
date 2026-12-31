"""Second route to the headline, sharing no code with the first matcher: count key-to-key steps, ignore time stretching altogether."""
import numpy as np,csv,json;from collections import Counter;from math import log
ROOT='WORKDIR'
z=np.load(ROOT+'/data/maestro/lib.npz');R=list(csv.DictReader(open(ROOT+'/data/maestro/maestro-v3.0.0/maestro-v3.0.0.csv')))
def steps(t,p,gap=.5):   # ordered pairs of keys struck within half a second
    c=[]
    for i in range(len(t)):
        j=i+1
        while j<len(t) and t[j]-t[i]<=gap and j-i<=8:c.append((t[i],int(p[i])*128+int(p[j])));j+=1
    return c
LB=[steps(*z[str(i)].T) for i in range(len(R))];df=Counter(k for l in LB for k in {k for _,k in l});N=len(LB);idf={k:log(N/v) for k,v in df.items()}
def score(q,l,win):
    Q=Counter(k for _,k in q);best=0;t=np.array([a for a,_ in l]);k=[b for _,b in l];s=0.
    for a in np.arange(0,t[-1]+1,win/3):
        i,j=np.searchsorted(t,[a,a+win]);
        if j-i<5:continue
        W=Counter(k[i:j]);num=sum(min(v,W[x])*idf.get(x,0) for x,v in Q.items() if x in W);den=(sum(v*idf.get(x,0) for x,v in Q.items())*sum(v*idf[x] for x,v in W.items()))**.5+1e-9;best=max(best,num/den)
    return best
def right(r,h):return ('Hungarian Rhapsody No. 2' in r['canonical_title'] and 'Liszt' in r['canonical_composer']) if h else ('Polonaise' in r['canonical_title'] and '53' in r['canonical_title'])
SH=dict(P1=52.,P2=22.3,P3=16.5,P4=12.8,P5=20.2,P6=29.5,P7=18.2,P8=16.7,P9=20.7);A={};O={}
for s,T in SH.items():
    e=np.load(f'{ROOT}/runs/pad_v1/n_{s}.npy');q=steps(e[:,0],e[:,2]);v=np.array([score(q,l,T*1.2) if l else 0 for l in LB]);A[s]=v;o=np.argsort(-v);rk=sorted(int(np.flatnonzero(o==i)[0])+1 for i,r in enumerate(R) if right(r,s>'P2'));O[s]=rk;print(s,'right piece ranked',rk,'| first:',R[o[0]]['canonical_composer'].split()[-1],R[o[0]]['canonical_title'][:40],flush=True)
for n,ss,h in(('shots 1-2',['P1','P2'],0),('shots 3-9',[f'P{i}' for i in range(3,10)],1)):
    v=np.mean([A[s]/A[s].max() for s in ss],0);o=np.argsort(-v);O[n]=sorted(int(np.flatnonzero(o==i)[0])+1 for i,r in enumerate(R) if right(r,h));print('POOLED',n,O[n])
json.dump(O,open(ROOT+'/runs/second_route.json','w'))
