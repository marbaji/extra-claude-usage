"""pose_track.py <video> <start> <end> <out.json> <x,y,w,h> [model]: body points on every 3rd frame with ViTPose++ (Apache-2.0), box fixed by hand."""
import sys,json,cv2,torch
from PIL import Image
from transformers import AutoProcessor,VitPoseForPoseEstimation
torch.set_num_threads(2)
v,s,e,out,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],list(map(float,sys.argv[5].split(',')))
m=sys.argv[6] if len(sys.argv)>6 else 'usyd-community/vitpose-plus-base'
p=AutoProcessor.from_pretrained(m); net=VitPoseForPoseEstimation.from_pretrained(m).eval()
c=cv2.VideoCapture(v); fps=c.get(cv2.CAP_PROP_FPS); c.set(cv2.CAP_PROP_POS_MSEC,s*1000); R=[]; n=0
while True:
    ok,f=c.read(); t=s+n/fps
    if not ok or t>e: break
    if n%3==0:
        im=Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)); x=p(im,boxes=[[b]],return_tensors='pt')
        with torch.no_grad(): o=net(**x,dataset_index=torch.tensor([0]))
        r=p.post_process_pose_estimation(o,boxes=[[b]])[0][0]
        R.append(dict(t=round(t,3),pts={int(l):[round(a,1),round(d,1),round(q,3)] for l,(a,d),q in zip(r['labels'].tolist(),r['keypoints'].tolist(),r['scores'].tolist())}))
    n+=1
json.dump(dict(video=v,box=b,model=m,point_order='COCO human: 5 L shoulder 6 R shoulder 7 L elbow 8 R elbow 9 L wrist 10 R wrist',frames=R),open(out,'w')); print(len(R),'frames')
for q in R[::8]: print(q['t'],{k:q['pts'][k] for k in (6,8,10) if k in q['pts']})
