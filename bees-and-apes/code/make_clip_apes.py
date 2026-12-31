"""make_clip.py <numbers.json> <out.mp4>: vertical clip from the licensed footage, tracked lines, published meanings."""
import cv2,json,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
N=json.load(open(sys.argv[1])); FPS=30; W,H=1080,1920; BX,BY,BW,BH=0,430,1080,1000
F=lambda s,i=2: ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',s,index=i)
def track(fn,ks):
    d=json.load(open(fn))['frames']; t=np.array([q['t'] for q in d]); P=np.array([[q['pts'].get(k,[np.nan]*3)[:2] for k in ks] for q in d],float)
    M=np.array([np.nanmedian(P[max(0,i-1):i+2],axis=0) for i in range(len(P))])
    # honesty check: hide the line where upper arm or forearm is an implausible length (more than 35% off its own median)
    u=np.hypot(*(M[:,0]-M[:,1]).T); w=np.hypot(*(M[:,1]-M[:,2]).T); ok=(abs(u/np.nanmedian(u)-1)<.35)&(abs(w/np.nanmedian(w)-1)<.35); print(fn,'frames kept',int(ok.sum()),'of',len(ok))
    near=lambda x: ok[max(0,np.searchsorted(t,x)-1)] and ok[min(len(ok)-1,np.searchsorted(t,x))]
    return lambda x: None if x<t[0] or x>t[-1] or not near(x) else np.array([[np.interp(x,t,M[:,a,b]) for b in (0,1)] for a in range(3)])
mum=track('clip-2026-12-31/mother_arm.json',('5','7','9')); kid=track('clip-2026-12-31/daughter_hand.json',('6','8','10'))
A,B,C='clip-2026-12-31/mother.mp4','clip-2026-12-31/lin_0.mp4','clip-2026-12-31/lin_32.mp4'
c1='Footage © MPIO/Humboldt Research Group (Fröhlich et al. 2016,\nScientific Reports), CC BY 4.0. Cropped; lines and text added.'
c2='Footage: van Boekholt, Wilkinson & Pika 2024, Animal Cognition,\nCC BY 4.0. Cropped and shortened; lines and text added.'
G="“Come on, let’s go.”"
pub='meaning published by the scientists'
# video, start, end, crop x,y,h, top text, [(from,subtitle,tag)], tracker, credit
S=[(A,.5,8.7,(255,0,1170),[(0,'What is she saying?'),(2.6,'An AI wrote this subtitle\nbefore it saw what came next.'),(6.7,'Watch the little one.')],[(1.9,G,'the AI’s reading. The scientists’ too.')],mum,c1),
 (B,8.1,11.3,(500,110,860),[(0,'Now a whole conversation.\nLindsay covers her mother’s eye.')],[(.5,G,pub)],None,c2),
 (B,11.4,13.4,(500,150,860),[(0,'Her mother sinks back down.')],[(.2,'[unknown]','no published meaning')],None,c2),
 (B,14.9,17.5,(560,200,860),[(0,'Lindsay tries again.')],[(.4,G,pub)],None,c2),
 (B,24.2,26.0,(420,200,860),[(0,'Her mother stays put.')],[(.2,'[unknown]','no published meaning')],None,c2),
 (B,27.3,29.3,(890,110,950),[(0,'So she walks off…')],[],None,c2),
 (C,5.6,8.6,(680,0,1080),[(0,'…sits down,\nand holds out her hand.')],[(.8,G,pub)],kid,c2),
 (C,12.9,16.8,(640,0,1080),[(0,'For twelve seconds.')],[(0,G,pub)],kid,c2),
 (C,20.3,22.3,(200,0,1080),[(0,'Her mother gets up.')],[],None,c2),
 (C,23.9,25.7,(754,0,1080),[(0,'And off they go.')],[],None,c2)]
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','2','-crf','19','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
def ctext(d,y,s,f,fill): 
    for l in s.split('\n'): d.text((W/2,y),l,font=f,fill=fill,anchor='ma'); y+=int(f.size*1.18)
total=0; last=None
for v,a,b,(cx,cy,ch),tops,subs,tr,cr in S:
    cap=cv2.VideoCapture(v); vf=cap.get(5); cap.set(cv2.CAP_PROP_POS_MSEC,a*1000); cw=int(ch*BW/BH); n=int((b-a)*FPS); cur=-1; f=None; t0=cap.get(0)/1000
    for i in range(n):
        want=int(i/FPS*vf)
        while cur<want: ok,g=cap.read(); cur+=1; f=g if ok else f
        t=a+i/FPS; fr=f.copy()
        p=tr(t) if tr else None
        if p is not None and not np.isnan(p).any():
            q=[(int(x),int(y)) for x,y in p]; k=max(1,ch/1000)
            for u,w in zip(q,q[1:]): cv2.line(fr,u,w,(20,20,20),int(15*k),cv2.LINE_AA); cv2.line(fr,u,w,(60,220,255),int(8*k),cv2.LINE_AA)
            for u in q: cv2.circle(fr,u,int(13*k),(20,20,20),-1,cv2.LINE_AA); cv2.circle(fr,u,int(9*k),(255,255,255),-1,cv2.LINE_AA)
        im=Image.fromarray(cv2.cvtColor(cv2.resize(fr[cy:cy+ch,cx:cx+cw],(BW,BH),interpolation=cv2.INTER_AREA if ch>BH else cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB))
        c=Image.new('RGB',(W,H),(12,14,13)); c.paste(im,(BX,BY)); d=ImageDraw.Draw(c); x=i/FPS
        tt=[s for u,s in tops if x>=u][-1]; ctext(d,(260 if '\n' in tt else 300),tt,F(62),(240,240,235))
        ss=[s for s in subs if x>=s[0]]
        if ss: unk=ss[-1][1].startswith('['); ctext(d,1475,ss[-1][1],F(92 if not unk else 84,0 if not unk else 5),(255,220,60) if not unk else (165,170,165)); ctext(d,1605,ss[-1][2],F(40,5),(190,195,190))
        ctext(d,1770,cr,F(27,7),(140,145,140)); out.stdin.write(c.tobytes()); total+=1; last=c
# result card
for i in range(int(7.5*FPS)):
    x=i/FPS; c=Image.new('RGB',(W,H),(12,14,13)); d=ImageDraw.Draw(c)
    ctext(d,250,'Can an AI read apes\nfrom the video alone?',F(76,0),(240,240,235)); ctext(d,470,f"{N['n']} silent clips, four choices each",F(42,5),(190,195,190))
    for j,(lab,k,col) in enumerate((('Ape visible',N['open'],(255,220,60)),('Ape covered up',N['covered'],(150,155,150)),('Guessing',N['n']/4,(85,90,85)))):
        y=600+j*190; g=min(1,max(0,(x-.3-.5*j)/.6)); d.text((90,y),lab,font=F(48),fill=(240,240,235)); d.rounded_rectangle((90,y+70,990,y+130),12,fill=(34,38,35)); w=int(900*k/N['n']*g)
        if w>24: d.rounded_rectangle((90,y+70,90+w,y+130),12,fill=col)
        if g>=1: d.text((990,y),f"{k:g} of {N['n']}",font=F(48,0),fill=(240,240,235),anchor='ra')
    if x>2.0: ctext(d,1215,N['miss'],F(44,2),(240,240,235))
    if x>2.8: ctext(d,1430,N['caveat'],F(38,5),(190,195,190))
    ctext(d,1745,N['foot'],F(27,7),(140,145,140)); out.stdin.write(c.tobytes()); total+=1
out.stdin.close(); out.wait(); print(total/FPS,'seconds')
