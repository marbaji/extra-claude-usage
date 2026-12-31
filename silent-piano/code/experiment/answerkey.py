"""Answer key: which keys come from the piano's record; exact start times from the audio (record is rounded to 1/8 s)."""
from reader import *
def audio(c): m=pretty_midi.PrettyMIDI(f'{ROOT}/data/audio_midi/{CL[c]}.mid');return np.array(sorted([x.start,x.end,x.pitch,x.velocity] for i in m.instruments for x in i.notes))
def refine(c,lim=.11):
    t=truth(c);a=audio(c)
    g=np.arange(-.3,.301,.005);h=[match(t,a+np.array([d,d,0,0]),.0625) for d in g];h=np.array(h);off=float(g[h>=h.max()*.995].mean())
    out=t.copy();ok=np.zeros(len(t),bool);used=np.zeros(len(a),bool);res=[]
    P=[(abs(a[j,0]+off-t[i,0]),i,j) for i in range(len(t)) for j in np.flatnonzero((a[:,2]==t[i,2])&(np.abs(a[:,0]+off-t[i,0])<=lim))]
    for d,i,j in sorted(P):
        if ok[i] or used[j]:continue
        ok[i]=used[j]=True;out[i,0]=a[j,0]+off;res.append(out[i,0]-t[i,0])
    out[:,1]=np.maximum(t[:,1],out[:,0]+.03);return out[np.lexsort((out[:,2],out[:,0]))],ok.mean(),off,np.array(res)
if __name__=='__main__':
    os.makedirs(f'{ROOT}/runs/key',exist_ok=True)
    for c in CL:
        o,k,off,r=refine(c);np.save(f'{ROOT}/runs/key/{c}.npy',o);print(c,len(o),'timed from audio',round(k,3),'audio offset',round(off,3),'rounding error seen: sd',r.std().round(3),'range',np.percentile(r,[2,50,98]).round(3))
