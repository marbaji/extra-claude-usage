"""Body points for each gesture scene, ViTPose++ base (Apache-2.0), hand-set boxes interpolated over time."""
import cv2,json,torch,numpy as np
from PIL import Image
from transformers import AutoProcessor,VitPoseForPoseEstimation
torch.set_num_threads(2); G='gestures-2026-12-31/'
B={'s4':[(0,470,0,240,500),(2,490,0,240,500),(4.4,500,0,240,520),(4.8,530,60,210,470)],'s3':[(.1,330,100,300,350),(.6,330,70,400,440),(1.35,290,50,400,450)],'s1':[(.9,430,190,200,350),(2,430,195,180,255),(3,430,195,170,255),(5.8,420,185,180,260)],
's2':[(0,440,150,200,250),(2,440,150,200,250)],'play':[(2,46,312,410,290),(6.4,92,355,350,240)],'leaf':[(1.2,290,90,420,330),(5,300,160,420,320)],'groom':[(0,20,110,300,290),(2,60,120,280,290)]}
m='usyd-community/vitpose-plus-base'; p=AutoProcessor.from_pretrained(m); net=VitPoseForPoseEstimation.from_pretrained(m).eval()
for n,K in B.items():
    K=np.array(K,float); c=cv2.VideoCapture(G+n+'.mp4'); O=[]; V=[]; i=0
    while True:
        ok,f=c.read(); t=i/30; i+=1
        if not ok or t>K[-1,0]: break
        if t<K[0,0] or (i-1)%2: continue
        b=[float(np.interp(t,K[:,0],K[:,j])) for j in range(1,5)]; x=p(Image.fromarray(f[:,:,::-1]),boxes=[[b]],return_tensors='pt')
        with torch.no_grad(): o=net(**x,dataset_index=torch.tensor([0]))
        r=p.post_process_pose_estimation(o,boxes=[[b]])[0][0]; q={int(l):[round(a,1),round(d,1),round(s,3)] for l,(a,d),s in zip(r['labels'].tolist(),r['keypoints'].tolist(),r['scores'].tolist())}; O.append(dict(t=round(t,3),pts=q)); V.append((t,f,q))
    json.dump(dict(frames=O),open(G+n+'_pose.json','w')); S=[]
    for t,f,q in [V[int(k)] for k in np.linspace(0,len(V)-1,8)]:
        for ks,col in (((5,7,9),(255,120,0)),((6,8,10),(0,230,255))):
            z=[q[k] for k in ks if k in q]
            for a,b_ in zip(z,z[1:]): cv2.line(f,(int(a[0]),int(a[1])),(int(b_[0]),int(b_[1])),col,4)
        cv2.putText(f,f'{n} {t:.1f} '+' '.join(f'{q[k][2]:.1f}' for k in (5,7,9,6,8,10) if k in q),(8,28),0,.7,(255,255,255),2); S.append(cv2.resize(f,(480,int(480*f.shape[0]/f.shape[1]))))
    cv2.imwrite(G+'check/pose_'+n+'.jpg',np.vstack([np.hstack(S[:4]),np.hstack(S[4:])]),[1,82]); print(n,len(O),flush=True)
