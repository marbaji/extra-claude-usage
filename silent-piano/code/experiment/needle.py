from namepiece import *;sys.argv=['x','base','.6','film_v1'];import filmread as FR
L,LF=loadlib();O=[]
def go(rd,film,extra,shots):
    X=[]
    for n,o in extra:
        m=pretty_midi.PrettyMIDI(f'{ROOT}/data/films/audio/{n}.mid');z=np.array(sorted((x.start,x.pitch) for i in m.instruments for x in i.notes));X.append((n,o,feat(z,z[-1,0]+1)))
    A=LF+[x[2] for x in X]
    for s in shots:
        f,a,b=FR.SH[s];e=np.load(f'{ROOT}/runs/{rd}/n_{s}.npy');r=search(e,b-a,A);c,i,t=r[0];w='library: '+L[i][1][:40] if i<len(L) else f'own film ({X[i-len(L)][0]})';end=t+X[i-len(L)][1] if i>=len(L) else None
        hit=i>=len(L) and X[i-len(L)][0]==FR.AU[f][0] and abs(end-b)<=2;own=[k+1 for k,q in enumerate(r) if q[1]>=len(L)][0];q=dict(shot=s,notes=len(e),first=w,cost=round(c,3),next=round(r[1][0],3),own_film_rank=own,found_end=end,true_end=b,hit=bool(hit));O.append(q);print(q,flush=True)
go('gim_v1','gimpel2',[('gimpel1',0.),('gimpel2',0.)],['Q1','Q2','Q3'])
go('pad_v1','moonlight',[('moonlight',60.)],[f'P{i}' for i in range(1,10)])
print('hits',sum(o['hit'] for o in O[:3]),'of 3;',sum(o['hit'] for o in O[3:]),'of 9');json.dump(O,open(f'{ROOT}/runs/needle.json','w'),default=float)
