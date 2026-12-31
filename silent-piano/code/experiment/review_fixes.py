"""Analyses asked for by the outside reviewer, run after the results were known."""
from namepiece import *;sys.argv=['x','base','.6','film_v1'];import filmread as FR
L,LF=loadlib();O={}
C=np.load(ROOT+'/runs/naming_costs.npy',allow_pickle=True).item();U=[C[f'untaught_P{i}'][:,0] for i in range(1,10)]
hr=np.array([isHR(l) for l in L]);po=np.array([is53(l) for l in L]);hz=np.array([bool(h) and 'Horowitz' in l[0]+l[1] for h,l in zip(hr,L)])
def rk(c,ok,drop=None):
    c=c.copy();c[drop]=9 if drop is not None else c[drop] if False else 9
    o=np.argsort(c);r=np.empty(len(c),int);r[o]=np.arange(1,len(c)+1);return int(r[ok].min())
none=np.zeros(len(L),bool)
O['only_standard_liszt']=[rk(u,(po if i<2 else hr&~hz),hz) for i,u in enumerate(U)];O['only_horowitz_liszt']=[rk(u,(po if i<2 else hz),hr&~hz) for i,u in enumerate(U)]
O['margin']=[dict(shot=i+1,right=round(float(u[po if i<2 else hr].min()),4),best_wrong=round(float(u[~(po if i<2 else hr)].min()),4)) for i,u in enumerate(U)]
m=np.mean(U,0);o=np.argsort(m);O['ungrouped_all_nine_first_five']=[L[i][0].split()[-1]+': '+L[i][1][:44] for i in o[:5]]
S=np.zeros((9,12),int)
for i in range(1,10):
    a,b=FR.SH[f'P{i}'][1:];e0=np.load(f'{ROOT}/runs/pad_v1/n_P{i}.npy')
    for j,z in enumerate((-6,-5,-4,-3,-2,-1,1,2,3,4,5,6)):
        e=e0.copy();e[:,2]+=z;e=e[(e[:,2]>=21)&(e[:,2]<=108)];q=feat(e[:,[0,2]],b-a);S[i-1,j]=rk(np.array([dtw(1-q@F.T)[0] for F in LF]),po if i<3 else hr,none)
O['moved_keys_single_shots']=S.tolist();print('moved keys, single shots: right piece first',int((S==1).sum()),'of',S.size,'by shot',(S==1).sum(1).tolist(),flush=True)
rng=np.random.default_rng(11);O['same_film_decoys']={}
for d,ss in(('film_v1','ABCDEFG'),('pad_v1',[f'P{i}' for i in range(1,10)]),('gim_v1',['Q1','Q2','Q3'])):
    for s in ss:
        f,a,b=FR.SH[s];T=b-a;K=FR.sound(f);e=np.load(f'{ROOT}/runs/{d}/n_{s}.npy');cut=lambda t:(lambda q:q-[t,t,0,0])(K[(K[:,0]>=t)&(K[:,0]<t+T)]);k=cut(a);true=FR.best(k,e)[0]
        P=[t for t in np.arange(K[0,0],K[-1,0]-T*.8,.25) if (t>b+10 or t+T<a-10) and .6*len(k)<=len(cut(t))<=1.67*len(k)]
        if len(P)<20:O['same_film_decoys'][s]=dict(places=len(P),beats=None)
        else:
            D=np.array([FR.best(cut(t),e)[0] for t in rng.choice(P,200)]);O['same_film_decoys'][s]=dict(places=len(P),beats=round(float((true>D).mean()*100),1))
        # chance share: the same reading rotated in time inside its shot, best slip again
        R=[]
        for r in np.linspace(3,T-3,12):
            g=e.copy();g[:,0]=(g[:,0]+r)%T;z=FR.best(k,g)[1];R.append(match_:=FR.match(k,g+[z,z,0,0]))
        O['same_film_decoys'][s].update(chance_hits=round(float(np.mean(R)),1),read=len(e));print(s,O['same_film_decoys'][s],flush=True)
for x in('only_standard_liszt','only_horowitz_liszt','margin','ungrouped_all_nine_first_five'):print(x,O[x])
json.dump(O,open(ROOT+'/runs/review_fixes.json','w'),default=float)
