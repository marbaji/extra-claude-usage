from reader import *;SY=json.load(open(f'{ROOT}/runs/sync.json'))
def peaks(P,h,fps=FPS):
    """a note starts at each local peak of the onset signal above h, with interpolated time"""
    o=P[:,0];a=np.pad(o,((1,1),(0,0)));m=(a[1:-1]>a[:-2])&(a[1:-1]>=a[2:])&(o>h);i,k=np.nonzero(m)
    l,c,r=a[i,k],a[i+1,k],a[i+2,k];d=np.clip(.5*(l-r)/np.minimum(l-2*c+r,-1e-6),-.5,.5);t=(i+d)/fps*DRIFT
    return np.c_[t,t+.1,k+21,np.clip(P[i,3,k],0,1)*127][np.argsort(t)]
def ev(w,c,v,h,f=peaks,tol=.1):
    k=key(c);d=shift(k,f(np.load(f'{ROOT}/runs/probs/{w}_{c}_top.npy').astype(np.float32),.4));q=d+(0 if v=='top' else SY[f'{c}_{v}'])
    e=f(np.load(f'{ROOT}/runs/probs/{w}_{c}_{v}.npy').astype(np.float32),h);e[:,:2]+=q;return score(k,e,tol)
if __name__=='__main__':
    for w in sys.argv[1].split(','):
        for v in('top','left','right'):print(w,v,[(h,(z:=ev(w,sys.argv[2],v,h))['f1'],z['found'],z['invented']) for h in(.2,.25,.3,.35,.4,.5,.6)])
