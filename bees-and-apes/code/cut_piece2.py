"""cut_piece.py <video> <start s> <dur s> <turn deg clockwise> <mirror 0/1> <out.mp4> [shuffle]: central circle, turned, no sound, no metadata"""
import cv2,sys,subprocess,numpy as np,random
v,s,d,th,mi,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; sh=False; hold=int(sys.argv[7]) if len(sys.argv)>7 else 1; keep=None
cv2.setNumThreads(2); c=cv2.VideoCapture(v); f0=int(round(s*60)); c.set(cv2.CAP_PROP_POS_FRAMES,f0); n=int(d*60); R=340
M=cv2.getRotationMatrix2D((640,360),-th,1); M[0,2]-=640-R; M[1,2]-=360-R; mask=np.zeros((2*R,2*R),np.uint8); cv2.circle(mask,(R,R),R-2,255,-1)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s',f'{2*R}x{2*R}','-r','60','-i','-','-map_metadata','-1','-c:v','libx264','-threads','2','-crf','20','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
buf=[]; rnd=random.Random(3)
for i in range(n):
    ok,g=c.read()
    if not ok: break
    g=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY)
    if mi: g=g[:,::-1].copy()
    g=cv2.warpAffine(g,M,(2*R,2*R),flags=cv2.INTER_LINEAR); g=cv2.convertScaleAbs(g,alpha=1.8,beta=0); g=cv2.bitwise_and(g,g,mask=mask)
    if i%hold==0: keep=g
    g=keep
    if sh:
        buf.append(g)
        if len(buf)==600 or i==n-1: rnd.shuffle(buf); [p.stdin.write(q.tobytes()) for q in buf]; buf=[]
    else: p.stdin.write(g.tobytes())
p.stdin.close(); p.wait(); print(out,i+1)
