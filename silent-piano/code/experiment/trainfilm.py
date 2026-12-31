"""Adapt the published reader to this piano. usage: train.py <name> <pieces> <views> <seconds> [init] ; resumes if <name> exists"""
import sys,time,random;from reader import *
import types;_d=types.ModuleType('decord');_d.VideoReader=_d.cpu=None;_d.bridge=types.SimpleNamespace(set_bridge=lambda *_:None);sys.modules['decord']=_d   # unused here: clips are decoded with OpenCV
from pianolite.losses import transcription_loss
from pianolite.data import triangular_target,ClipAugment
name,shots,move,STEPS=sys.argv[1],sys.argv[2].split(','),float(sys.argv[3]),int(sys.argv[4]);cs=['clementi','badar'];vs=['top','left','right'];secs=1e9
SH=json.load(open(f'{ROOT}/runs/shift3.json'));SY=json.load(open(f'{ROOT}/runs/sync.json'))
def labels(c,v,n):
    q=SH[c]+(0 if v=='top' else SY[f'{c}_{v}']);t=key(c);L=np.zeros((n,5,88),np.float32);on=np.zeros((n,88));of=np.zeros((n,88))
    for a,b,p,vel in t:
        k=int(p)-21;i=int(round((a-q)/DRIFT*FPS));j=max(i+1,int(round((b-q)/DRIFT*FPS)))
        if 0<=i<n: on[i,k]=1;L[i,3,k]=vel/127;L[i,4,k]=1;L[i:j,1,k]=1
        if 0<=j<n: of[j,k]=1
    L[:,0]=triangular_target(on);L[:,2]=triangular_target(of);return L
D=[]
for c in cs:
    for v in vs: s=stretch(load(c,v));D.append((s,labels(c,v,len(s))))
_a=sys.argv;sys.argv=['x','base','.6','film_v1'];import filmread as FR;sys.argv=_a
SLIP=dict(A=.24,B=.24,C=.24,D=.24,E=.24,F=0.,G=0.,P1=-.025,P2=-.15);nS=len(D)
for q in shots:
    f,a0,b0=FR.SH[q];x=stretch(FR.film_strip(q));n=len(x);L=np.zeros((n,5,88),np.float32);on=np.zeros((n,88));of=np.zeros((n,88))
    for a,b,p,v in FR.sound(f):
        k=int(p)-21;i=int(round((a+move-a0+SLIP[q])*25));j=max(i+1,int(round((min(b,a+1)+move-a0+SLIP[q])*25)))
        if 0<=i<n:on[i,k]=1;L[i,3,k]=v/127;L[i,4,k]=1;L[i:j,1,k]=1
        if 0<=j<n:of[j,k]=1
    L[:,0]=triangular_target(on);L[:,2]=triangular_target(of);D.append((x,L))
F=f'{ROOT}/checkpoints/{name}.pt';m=net();m.load_state_dict(torch.load(f'{ROOT}/checkpoints/frozen_v1.pth',map_location=DEV));step=0;opt=torch.optim.AdamW(m.parameters(),lr=4e-5,weight_decay=.05)
if os.path.exists(F): z=torch.load(F,map_location=DEV);m.load_state_dict(z['m']);opt.load_state_dict(z['o']);step=z['s']
m.train();aug=ClipAugment();r=random.Random(step+7);rn=np.random.default_rng(step+7);g=torch.Generator().manual_seed(step);t0=time.time();ls=[]
W=np.array([len(d[0]) for d in D],float);W[:nS]/=2*W[:nS].sum();W[nS:]/=2*W[nS:].sum()
SC=np.diag([792/800,1,1])
def warp(clip,on,r,rn):
    q=np.float32([[0,0],[800,0],[800,98],[0,98]]);d=(rn.normal(0,1,(4,2))*[1.6,3.5]+rn.normal(0,1,2)*[1.2,4]) if on else 0
    M=SC@cv2.getPerspectiveTransform(q,np.float32(q+d));bl=on and r.random()<.3
    o=np.stack([cv2.warpPerspective(x,M,(792,144),borderMode=cv2.BORDER_REPLICATE) for x in clip])
    if bl: o=np.stack([cv2.GaussianBlur(x,(0,0),r.uniform(.5,1.4)) for x in o])   # softer film-like picture
    return nF.pad(torch.from_numpy(o).float().div_(255)[:,None],(9,9))
from concurrent.futures import ThreadPoolExecutor
def batch(seed):
    r=random.Random(seed);rn=np.random.default_rng(seed);g=torch.Generator().manual_seed(seed);X=[];Y=[]
    for _ in range(8):
        s,L=D[rn.choice(len(D),p=W)];a=r.randrange(0,len(s)-25);x=aug(warp(s[a:a+25],r.random()<.8,r,rn),r,g)
        if r.random()<.35:
            w,l=r.randint(40,200),r.randint(0,700);x[...,r.randint(0,60):,l:l+w]=r.random()*.3
        X.append(x);Y.append(torch.from_numpy(L[a:a+25]))
    return torch.stack(X),torch.stack(Y)
ex=ThreadPoolExecutor(3);Q=[ex.submit(batch,step+i) for i in range(4)]
while step<STEPS:
    tt=time.time();X,Y=Q.pop(0).result();Q.append(ex.submit(batch,step+4))
    t1=time.time()
    for gr in opt.param_groups: gr['lr']=4e-5*min(1,(step+1)/30)
    lo=m(X.to(DEV)).float();y=Y.to(DEV)
    l,_=transcription_loss(lo.flatten(0,1),y.flatten(0,1));opt.zero_grad();l.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),5.);opt.step();v=l.item();step+=1;t2=time.time()
    if step%50==1: print('prep',round(t1-tt,2),'gpu',round(t2-t1,2),flush=True)
    if step%20==0: ls.append(l.item());print(step,round(ls[-1],3),f'{time.time()-t0:.0f}s',flush=True)
ex.shutdown(cancel_futures=True);torch.save(dict(m=m.state_dict(),o=opt.state_dict(),s=step),F);torch.save(m.state_dict(),F[:-3]+'.pth');print('saved at step',step)
