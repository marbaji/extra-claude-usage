"""Camera-to-camera offset from picture motion only (no notes): hand movement per keyboard zone, top vs side."""
import sys;from reader import *
def motion(s):
    x=s.astype(np.float32)[:,40:98]; x=x.reshape(len(x),58,40,20).mean((1,3)); d=np.abs(np.diff(x,axis=0)); d=np.log1p(d); d=(d-d.mean(0))/(d.std(0)+1e-6); return d
def lag(a,b,mx=50):
    A,B=motion(a),motion(b);n=min(len(A),len(B));A,B=A[:n],B[:n];r=[]
    for k in range(-mx,mx+1):
        x=A[max(0,k):n+min(0,k)];y=B[max(0,-k):n+min(0,-k)];r.append((x*y).mean())
    r=np.array(r);i=int(r.argmax());o=0
    if 0<i<2*mx:o=.5*(r[i-1]-r[i+1])/(r[i-1]-2*r[i]+r[i+1])
    return round(float((i-mx+o)/FPS),3),round(float(r[i]),3),round(float(np.median(r)),3)   # add this to side-view times to get top-view times
if __name__=='__main__':
    F=f'{ROOT}/runs/sync.json';D=json.load(open(F)) if os.path.exists(F) else {}
    for c in sys.argv[1].split(','):
        for v in('left','right'):
            l,p,b=lag(load(c,'top'),load(c,v));D[f'{c}_{v}']=l;print(c,v,'offset',l,'peak',p,'typical',b)
    json.dump(D,open(F,'w'))
