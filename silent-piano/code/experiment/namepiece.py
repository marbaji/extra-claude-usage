"""Name the piece from the hands: match a reading against 1,276 other pianists' recordings (MAESTRO v3). No film sound used."""
import sys,os,csv,json,numpy as np,pretty_midi,numba as nb
ROOT='WORKDIR';LB=ROOT+'/data/maestro/maestro-v3.0.0'
HZ=10
def feat(n,T,w=None,tau=.4):
    F=np.zeros((int(T*HZ)+2,88),np.float32);i=np.clip((n[:,0]*HZ).round().astype(int),0,len(F)-1);np.maximum.at(F,(i,n[:,1].astype(int)-21),1 if w is None else w)
    d=np.exp(-1/HZ/tau)
    for t in range(1,len(F)):F[t]=np.maximum(F[t],F[t-1]*d)
    C=np.stack([F[:,[k for k in range(88) if k%12==c]].sum(1) for c in range(12)],1);u=lambda x:x/(np.linalg.norm(x,axis=1,keepdims=True)+.15);return np.hstack([u(F)*.8,u(C)*.6]).astype(np.float32)
def library():
    f=ROOT+'/data/maestro/lib.npz'
    if not os.path.exists(f):
        o={}
        for i,r in enumerate(csv.DictReader(open(LB+'/maestro-v3.0.0.csv'))):
            m=pretty_midi.PrettyMIDI(f"{LB}/{r['midi_filename']}");o[str(i)]=np.array(sorted((x.start,x.pitch) for z in m.instruments for x in z.notes),np.float32)
        np.savez_compressed(f,**o)
    z=np.load(f);R=list(csv.DictReader(open(LB+'/maestro-v3.0.0.csv')));return [(r['canonical_composer'],r['canonical_title'],z[str(i)]) for i,r in enumerate(R)]
@nb.njit(fastmath=True)
def dtw(C):
    n,m=C.shape;D=np.full((n,m),1e9,np.float32);D[0]=C[0]
    for i in range(1,n):
        for j in range(1,m):
            b=D[i-1,j-1]+C[i,j]
            if j>1:b=min(b,D[i-1,j-2]+C[i,j])
            if i>1:b=min(b,D[i-2,j-1]+(C[i-1,j]+C[i,j]))
            D[i,j]=b
    return D[n-1].min()/n,D[n-1].argmin()
def search(e,T,LF,cut=.0):
    q=feat(e[:,[0,2]],T);out=[]
    for i,F in enumerate(LF):
        c,j=dtw(1-q@F.T);out.append((float(c),i,j/HZ))
    return sorted(out)
def loadlib():
    L=library();f=ROOT+'/data/maestro/feat.npy'
    return L,[feat(n,n[-1,0]+1) for _,_,n in L]
def is53(l):return 'Chopin' in l[0] and 'Polonaise' in l[1] and '53' in l[1]
def isHR(l):return 'Liszt' in l[0] and 'Hungarian Rhapsody No. 2' in l[1]
def report(name,e,T,L,LF,ok):
    r=search(e,T,LF);rk=[k+1 for k,(c,i,t) in enumerate(r) if ok(L[i])];print(name,'notes',len(e),'| rank of right piece',rk[:3],'|',[(L[i][0].split()[-1],L[i][1][:38],round(c,3)) for c,i,t in r[:3]],flush=True);return dict(q=name,ranks=rk,top=[(L[i][0],L[i][1],c,t) for c,i,t in r[:10]])
if __name__=='__main__':
    L,LF=loadlib();print(len(L),'recordings',sum(map(len,LF))/HZ/3600,'hours')
    for d,ss in(('film_v1','ACDE'),('film_rubCD','AE')):
        for s in ss:
            T=dict(A=32.5,C=23.9,D=16.5,E=13.3)[s];report(f'{d} {s}',np.load(f'{ROOT}/runs/{d}/n_{s}.npy'),T,L,LF,is53)
