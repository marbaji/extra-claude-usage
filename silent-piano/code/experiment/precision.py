import sys;W=sys.argv[1:];sys.argv=['x','base','.6','film_v1']
from filmread import *
rng=np.random.default_rng(3)
for d in W:
    A=[];B=[]
    J={r['shot']:r for r in json.load(open(f'{ROOT}/runs/{d}/lineup.json'))}
    for s,r in J.items():
        f,a,b=SH[s];e=np.load(f'{ROOT}/runs/{d}/n_{s}.npy');k=sound(f);k=k[(k[:,0]>=a)&(k[:,0]<b)]-[a,a,0,0];z=r['slip'];h=match(k,e+[z,z,0,0]);A.append((s,h,len(e),len(k)))
        # chance: same notes slid 3-10 s inside the shot's own surroundings
        K=sound(f)-[a,a,0,0];B.append(np.mean([match(K[(K[:,0]>=q-1)&(K[:,0]<b-a+q+1)],e+[q,q,0,0]) for q in np.r_[np.linspace(-10,-3,15),np.linspace(3,10,15)]]))
    h,n,t=(sum(x[i] for x in A) for i in(1,2,3));print(d,f'named {n}, in the sound {h} = {100*h/max(1,n):.0f}%; of {t} sounded notes found {100*h/t:.0f}%; same reading slid 3-10 s: {100*sum(B)/max(1,n):.0f}% |',[(s,f'{x}/{y}') for s,x,y,_ in A])
