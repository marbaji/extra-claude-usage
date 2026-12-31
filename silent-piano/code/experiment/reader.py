"""Silent video -> flattened keyboard strip -> notes, and the locked scoring."""
import sys,os,json,cv2,numpy as np,torch,torch.nn.functional as nF,pretty_midi
import torchvision.transforms.functional as TF
sys.path.insert(0,'PIANOLITE_REPO'); sys.path.insert(0,os.path.dirname(__file__))
from geom import ROOT,CL,path,H
from pianolite.decode import decode_notes,VELOCITY
from pianolite.model import build_model
import yaml
FPS=25.; DRIFT=0.999   # cameras: 29.97 fps timecode read as 30, documented by the dataset authors
DEV=torch.device('mps')
def corners(c,v): return np.array(json.load(open(f'{ROOT}/runs/corners_{c}.json'))[v]['corners'])
def strips(video,crn,fps=FPS,flip=False,interp=cv2.INTER_CUBIC):
    """[N,144,800] grey. flip mirrors the picture and lines keys up so note p becomes 124-p."""
    M=H(crn)
    if flip:
        F=np.array([[-1,0,49*800/52],[0,1,0],[0,0,1]],float)  # white key w -> 48-w, i.e. note p -> 124-p (keys are symmetric about D)
        M=F@M
    cap=cv2.VideoCapture(video); f=cap.get(5); out=[];i=-1;k=0
    while True:
        if not cap.grab(): break
        i+=1
        while round(k/fps*f)<=i:
            if round(k/fps*f)==i: fr=cv2.cvtColor(cap.retrieve()[1],cv2.COLOR_BGR2GRAY)
            out.append(cv2.warpPerspective(fr,M,(800,144),flags=interp,borderMode=cv2.BORDER_REPLICATE if not flip else cv2.BORDER_CONSTANT)); k+=1
    return np.stack(out)
def net(w='pianolite_transcription_pianovid_r',cfg='pianovid_r/pianolite_transcription'):
    from pianolite.evaluate import load_checkpoint
    c=yaml.safe_load(open(f'PIANOLITE_REPO/configs/{cfg}.yml'))
    m=build_model(c['model']); load_checkpoint(m,w if w.endswith('.pth') else f'{ROOT}/checkpoints/{w}.pth'); return m.to(DEV).eval()
def stretch(s,g=1.):
    lo,hi=np.percentile(s[::25,5:93],[1,99]); return (np.clip((s.astype(np.float32)-lo)/(hi-lo),0,1)**g*235+10).astype(np.uint8)
def prep(s):
    x=torch.from_numpy(s).float().div(255)[:,None]; x=TF.resize(x,[144,792],antialias=True); return nF.pad(x,(9,9))
@torch.no_grad()
def probs(m,s,T=25,stride=21,B=8):
    x=prep(s);n=len(x);st=list(range(0,n-T+1,stride)); st+=[n-T] if st[-1]!=n-T else []
    P=np.zeros((n,4,88),np.float32);C=np.zeros(n)
    for i in range(0,len(st),B):
        g=st[i:i+B]; l=m(torch.stack([x[a:a+T] for a in g]).to(DEV)).float(); p=l.sigmoid(); p[:,:,VELOCITY]=l[:,:,VELOCITY].clamp(0,1); p=p.cpu().numpy()
        for j,a in enumerate(g): P[a:a+T]+=p[j];C[a:a+T]+=1
    return P/C[:,None,None]
def notes(P,th=.7,fps=FPS):
    iv,p,v,_=decode_notes(P,th,0,fps,.7); o=np.lexsort((p,iv[:,0])); return np.c_[iv[o],p[o],v[o]]
def load(c,v,flip=False):
    f=f'{ROOT}/runs/strips/{c}_{v}{"_flip" if flip else ""}.npy'
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f),exist_ok=True); np.save(f,strips(path(c,v),corners(c,v),flip=flip))
    return np.load(f)
def truth(c):
    m=pretty_midi.PrettyMIDI(f'{ROOT}/data/sky/{CL[c]}/midi.mid'); return np.array(sorted([x.start,x.end,x.pitch,x.velocity] for i in m.instruments for x in i.notes))
def key(c): return np.load(f'{ROOT}/runs/key/{c}.npy')   # piano's record, start times made exact from the audio
def match(t,e,tol=.1):
    """one-to-one hits, exact key, start within tol; optimal per key (sorted greedy on a line)"""
    h=0
    for p in np.unique(t[:,2]):
        a=np.sort(t[t[:,2]==p,0]);b=np.sort(e[e[:,2]==p,0]) if len(e) else [];i=j=0
        while i<len(a) and j<len(b):
            if abs(a[i]-b[j])<=tol+1e-9:h+=1;i+=1;j+=1
            elif a[i]<b[j]:i+=1
            else:j+=1
    return h
def score(t,e,tol=.1):
    h=match(t,e,tol);r=h/max(len(t),1);q=h/max(len(e),1);return dict(f1=round(200*h/max(len(t)+len(e),1),1),found=round(100*r,1),invented=round(100-100*q,1),hits=h,true=len(t),read=len(e))
def shift(t,e):
    g=np.arange(-.4,.4001,.01); sc=[match(t,e+np.array([d,d,0,0]),.05) for d in g]; b=max(sc); return round(float(np.mean(g[np.array(sc)==b])),3)
def guess(t,tol=.1,n=200,seed=0):
    r=np.random.default_rng(seed);out=[]
    for _ in range(n):
        e=t.copy();e[:,2]=r.choice(t[:,2],len(t));out.append(2*match(t,e,tol)/(2*len(t)))
    return round(100*np.mean(out),1)
def slide(t,e,tol=.1):
    if not len(e): return 0.
    return round(float(np.mean([score(t,e+np.array([d,d,0,0]),tol)['f1'] for s in(-1,1) for d in s*np.linspace(3,20,18)])),1)
