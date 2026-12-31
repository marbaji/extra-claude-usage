from namepiece import *;_a=sys.argv;sys.argv=['x','base','.6','film_v1'];import filmread as FR
L,LF=loadlib();snd=FR.sound('moonlight');O=[]
def costs(e,T):
    q=feat(e[:,[0,2]],T);return np.array([dtw(1-q@F.T) for F in LF])
def say(n,c,ok):
    o=np.argsort(c);rk=[int(np.flatnonzero(o==i)[0])+1 for i in range(len(L)) if ok(L[i])];first=[(L[i][0].split()[-1],L[i][1][:44],round(float(c[i]),3)) for i in o[:4]];O.append(dict(q=n,ranks=sorted(rk),first=first));print(n,'| right piece ranked',sorted(rk),'|',first,flush=True)
S=lambda s:FR.SH[s][1:];C={}
for s in[f'P{i}' for i in range(1,10)]:
    a,b=S(s);ok=is53 if s in('P1','P2') else isHR;k=snd[(snd[:,0]>=a)&(snd[:,0]<b)]-[a,a,0,0]
    for n,e in(('sound',k),('untaught',np.load(f'{ROOT}/runs/pad_v1/n_{s}.npy')),('taught',np.load(f'{ROOT}/runs/film_padCh/n_{s}.npy') if s>'P2' else None)):
        if e is None:continue
        r=costs(e,b-a);C[n,s]=r;say(f'{n} {s} ({len(e)} notes)',r[:,0],ok)
np.save(f'{ROOT}/runs/naming_costs.npy',{f'{a}_{b}':v for (a,b),v in C.items()},allow_pickle=True)
LI=[f'P{i}' for i in range(3,10)]
for n in('sound','untaught','taught'):say(f'POOLED {n}, shots 3-9',np.mean([C[n,s][:,0] for s in LI],0),isHR)
for n in('sound','untaught'):say(f'POOLED {n}, shots 1-2',np.mean([C[n,s][:,0] for s in('P1','P2')],0),is53)
json.dump(O,open(f'{ROOT}/runs/naming.json','w'),default=float)
