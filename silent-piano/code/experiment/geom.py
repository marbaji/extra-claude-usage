"""Flatten a keyboard seen from any angle onto PianoLite's 800x144 strip.
Corners are marked roughly by hand, then refined by matching an ideal 88-key
picture to the clip's hand-free (median) frame. No note information is used."""
import cv2, numpy as np, json, sys, os
from scipy.optimize import minimize
ROOT='WORKDIR'
CL={'clementi':'240828_C0_N4_T2_Clementi_Op36_No1','badar':'240828_C0_N7_T2_Badarzewska_MaidensPrayer','bach':'240828_C0_N5_T2_Bach_MinuetG','schubert':'240828_C0_N6_T2_Schubert_Op90_No4','mozart':'240828_C0_N8_T2_Mozart_K545','chopin':'240828_C0_N7_T2_Chopin_Prelude_Op28_No4'}
# order: bass-far, treble-far, treble-front, bass-front (pixels in 640x360)
INIT={k:[[x/2.5,y/2.5] for x,y in p] for k,p in {'top':[(1374,546),(120,531),(118,368),(1379,386)],
 'left':[(143,138),(1302,492),(1290,632),(78,396)],
 'right':[(555,43),(1035,752),(882,840),(447,68)]}.items()}
def path(c,v): return f'{ROOT}/data/sky/{CL[c]}/video_{v}.mp4'
def median(c,v,n=61):
    f=f'{ROOT}/runs/median_{c}_{v}.png'
    if os.path.exists(f): return cv2.imread(f)
    cap=cv2.VideoCapture(path(c,v)); N=int(cap.get(7)); keep=set(np.linspace(10,N-10,n).astype(int)); fr=[]
    for i in range(N):
        cap.grab()
        if i in keep: fr.append(cap.retrieve()[1])
    m=np.median(np.stack(fr),0).astype(np.uint8); cv2.imwrite(f,m); return m
BL={1,4,6,9,11}  # semitones above A that are black: A#,C#,D#,F#,G#
def template(W=800,H=98):
    t=np.ones((H,W),np.float32); ww=W/52; w=0
    # real black-key centres relative to the white-key gap
    sh={1:0.13,4:-0.13,6:0.13,9:-0.16,11:0.0}
    for k in range(88):
        s=k%12
        if s in BL:
            c=(w+sh[s]*0.9)*ww; h=0.29*ww; t[:int(H*0.64),int(round(c-h)):int(round(c+h))+1]=0
        else:
            t[int(H*0.66):, max(0,int(round(w*ww))-1):int(round(w*ww))+1]=0.6; w+=1
    return t
def H(corners,W=800,F=98): return cv2.getPerspectiveTransform(np.float32(corners),np.float32([[0,0],[W,0],[W,F],[0,F]]))
def refine(c,v,init=None):
    g=cv2.cvtColor(median(c,v),cv2.COLOR_BGR2GRAY).astype(np.float32)
    T=cv2.GaussianBlur(template(),(0,0),2)
    p0=np.array(init if init is not None else INIT[v],float).ravel(); best=None
    W=np.ones(8); W[2:6]=0.02 if v=='left' else 1   # left view: treble corners are hidden by the privacy blur
    def cost(p):
        s=cv2.warpPerspective(g,H(p.reshape(4,2)),(800,98),flags=cv2.INTER_LINEAR)
        s=cv2.GaussianBlur(s,(0,0),1.5)
        tot=[]
        for x in range(0,800,100):         # local windows, robust to masks and light
            a=s[8:88,x:x+100];b=T[8:88,x:x+100];a=a-a.mean();b=b-b.mean();tot.append((a*b).sum()/(np.sqrt((a*a).sum()*(b*b).sum())+1e-3))
        return -np.mean(sorted(tot)[2:])+0.004*np.mean(W*(p-p0)**2)
    rng=np.random.default_rng(0)
    for t in range(24 if v=='left' else 3):
        q=p0+(rng.normal(0,1.2,8)*np.where(W<1,7,1) if t else 0)
        r=minimize(cost,q,method='Nelder-Mead',options=dict(maxiter=500,initial_simplex=np.vstack([q]+[q+1.5*e for e in np.eye(8)]),xatol=.02,fatol=1e-5))
        if best is None or r.fun<best.fun: best=r
    return best.x.reshape(4,2),-best.fun
if __name__=='__main__':
    c=sys.argv[1]; F=f'{ROOT}/runs/corners_{c}.json'; out=json.load(open(F)) if os.path.exists(F) else {}
    for v in (sys.argv[2:] or INIT):
        p,s=refine(c,v); out[v]=dict(corners=p.round(2).tolist(),fit=round(float(s),3)); print(c,v,out[v],flush=True)
        m=cv2.warpPerspective(median(c,v),H(p),(800,144)); t=cv2.cvtColor((template()*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
        cv2.imwrite(f'{ROOT}/runs/rect_{c}_{v}.png',np.vstack([t,m]))
    json.dump(out,open(f'{ROOT}/runs/corners_{c}.json','w'))
