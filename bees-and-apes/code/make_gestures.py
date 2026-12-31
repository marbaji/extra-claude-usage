"""make_gestures.py <out.mp4>: eight ape gestures, quick cuts. Subtitles and tags are checked against the raw answers before anything is drawn."""
import cv2,json,re,glob,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); W,H,FPS=1080,1920,30; BY,BH=430,1000; BG=(12,14,13); Y=(255,220,60); WH=(240,240,235); GR=(190,195,190); DIM=(140,145,140); G='gestures-2026-12-31/'
F=lambda s,i=2: ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',s,index=i)
def track(n,ks,t0,t1,far=False,hw=1):
    d=json.load(open(G+n+'_pose.json'))['frames']; T=np.array([q['t'] for q in d]); P=[]
    for q in d:
        L=[np.array([q['pts'].get(str(k),[np.nan]*3)[:2] for k in k3],float) for k3 in ks]
        if far: L=[min(L,key=lambda a: a[2,0] if not np.isnan(a[2,0]) else 1e9)]
        P.append(L)
    P=np.array(P); M=np.array([np.nanmedian(P[max(0,i-hw):i+hw+1],axis=0) for i in range(len(P))])
    ok=np.ones(M.shape[:2],bool)
    for a in range(M.shape[1]):
        for u,v in ((0,1),(1,2)): l=np.hypot(*(M[:,a,u]-M[:,a,v]).T); w=(T>=t0)&(T<=t1); ok[:,a]&=abs(l/np.nanmedian(l[w])-1)<.35
    def f(t):
        if t<max(t0,T[0]) or t>min(t1,T[-1]): return []
        i=min(len(T)-1,int(np.searchsorted(T,t))); j=max(0,i-1); return [np.array([[np.interp(t,T,M[:,a,p,b]) for b in(0,1)] for p in range(3)]) for a in range(M.shape[1]) if ok[i,a] and ok[j,a]]
    return f
LA,RA=(5,7,9),(6,8,10)
g15='Footage: Genty et al. 2015, Scientific Reports, CC BY 4.0.\nCropped; lines and text added.'; g14='Footage: Genty et al. 2014, PLOS ONE, CC BY.\nCropped; lines and text added.'
wil='Footage: Wilke et al. 2022, PNAS, CC BY 4.0.\nCropped; text added.'; boe='Footage: van Boekholt et al. 2024, Animal Cognition, CC BY 4.0.\nCropped and shortened; text added.'; hee='Footage: Heesen et al. 2021, iScience, CC BY 4.0.\nCropped; text added.'
SUB='the AI’s subtitle'; PICK='the AI’s pick, but not sure enough to subtitle'
R='clips/raw/'
# clip, expected subtitle, tag, credit, delay before subtitle, track, [(video,from,to,speed,(x,y,h),top text)]
S=[('clip_16','Give me food.',PICK,g15,1.1,track('s4',[LA,RA],0,4.35),[(G+'s4.mp4',1.7,4.4,1,(330,0,540),'What is this bonobo\ntelling its keeper?'),(G+'s4.mp4',4.4,5.1,.35,(330,0,540),'And here comes the food.\n(slowed down)')]),
('clip_15','Give me food.',SUB,g15,.5,track('s3',[LA,RA],0,1.32,True),[(G+'s3.mp4',.1,1.33,.42,(250,0,540),'A bonobo reaches out.\n(slowed down)')]),
('clip_21','Play with me.',SUB,g14,.6,track('play',[RA],3.2,6.35,False,5),[(G+'play.mp4',4.0,6.4,1,(15,0,360),'A bonobo grabs a friend’s leg.'),(G+'play.mp4',8.8,10.7,1,(80,0,360),'It works.')]),
('clip_11','Look at this.','the AI’s subtitle, but it recognised this video',wil,1.3,None,[(G+'leaf.mp4',.9,4.6,1,(105,0,540),'A chimpanzee holds out a leaf\nto her mother.')]),
('clip_05','Come on, let’s go.',SUB,boe,.6,None,[('clip-2026-12-31/lin_0.mp4',22.2,23.2,.45,(760,230,560),'A young chimpanzee puts a hand\nover her mother’s eye. (slowed down)'),('clip-2026-12-31/lin_32.mp4',23.9,25.4,1,(754,0,1080),'Half a minute later,\nshe gets her ride.')]),
('clip_01','Give me food.',SUB,g15,.6,track('s2',[LA,RA],0,2),[(G+'s2.mp4',.15,1.35,.42,(350,110,340),'A bonobo claps, once.\n(slowed down)')]),
('clip_07','Give me food.',SUB,g15,.5,track('s1',[RA],1.5,5.6),[(G+'s1.mp4',1.55,4.6,1,(310,130,400),'A bonobo stands up\nand raises an arm.')]),
('clip_19','Let’s groom.',PICK,hee,.6,None,[(R+'PMC8390869.1_mmc5.mp4',21.0,23.2,1,(320,0,400),'A chimpanzee pulls\nanother one close.'),(R+'PMC8390869.1_mmc5.mp4',24.6,26.1,1,(320,0,400),'And the grooming starts.')])]
# --- check every subtitle and tag against the raw answers
key=json.load(open('../../papers/subtitle-your-animal/raw/main/key.json')); norm=lambda s: re.sub(r'[^a-z ]','',re.sub(r'\(.*?\)','',s).replace('’',"'").lower()).strip()
for c,sub,tag,*_ in S:
    A=[]
    for f in sorted(glob.glob('../../papers/subtitle-your-animal/raw/main/*-open-*-astra.txt') if c!='clip_11' else glob.glob(G+'astra-leaf/out/leaf-open-*-astra.txt')):
        for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()):
            d=json.loads(l); 
            if d['clip']==c: A.append(d)
    assert len(A)==2 and all(d['pick'][0]==key[c]['right'] for d in A),(c,A); assert norm(key[c]['options'][key[c]['right']])==norm(sub),(c,key[c]['options'],sub)
    pr=[d for d in A if d['subtitle'].strip('.').lower()!='unknown']; assert bool(pr)==(tag!=PICK),(c,tag); assert all(norm(d['subtitle'])==norm(sub) for d in pr); assert ('recognised' in tag)==any(d['recognised'].lower()!='no' for d in A); print(c,'ok: right 2 of 2, printed in',len(pr))
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-crf','19','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE); N=0; starts=[]
def ct(d,y,s,f,fill):
    for l in s.split('\n'):
        assert d.textlength(l,font=f)<=W-50,('too wide',l); d.text((W/2,y),l,font=f,fill=fill,anchor='ma'); y+=int(f.size*1.2)
for c,sub,tag,cr,delay,tr,parts in S:
    t_scene=0; starts.append(round(N/FPS,1))
    for v,a,b,sp,(cx,cy,ch),top in parts:
        cap=cv2.VideoCapture(v); vf=cap.get(5); cap.set(0,a*1000); cw=int(ch*W/BH); cur=-1; f=None
        for i in range(int((b-a)/sp*FPS)):
            want=int(i/FPS*sp*vf+1e-6)
            while cur<want: ok,g=cap.read(); cur+=1; f=g if ok else f
            t=a+i/FPS*sp; fr=f[cy:cy+ch,cx:cx+cw]; k=BH/ch; assert fr.shape[:2]==(ch,cw),(c,fr.shape,ch,cw)
            im=cv2.resize(fr,(W,BH),interpolation=cv2.INTER_CUBIC if ch<BH else cv2.INTER_AREA)
            for p in (tr(t) if tr else []):
                q=[(int((x-cx)*k),int((y-cy)*k)) for x,y in p]
                for u,w in zip(q,q[1:]): cv2.line(im,u,w,(20,20,20),16,cv2.LINE_AA); cv2.line(im,u,w,(60,220,255),9,cv2.LINE_AA)
                for u in q: cv2.circle(im,u,14,(20,20,20),-1,cv2.LINE_AA); cv2.circle(im,u,10,(255,255,255),-1,cv2.LINE_AA)
            I=Image.new('RGB',(W,H),BG); I.paste(Image.fromarray(im[:,:,::-1]),(0,BY)); d=ImageDraw.Draw(I); ct(d,(255 if '\n' in top else 300),top,F(58),WH)
            if t_scene>=delay: ct(d,1475,'“'+sub+'”',F(92,0),Y if tag!=PICK else (225,205,130)); ct(d,1605,tag,F(40,5),GR)
            ct(d,1770,cr,F(27,7),DIM); out.stdin.write(I.tobytes()); N+=1; t_scene+=1/FPS
starts.append(round(N/FPS,1))
for i in range(int(6.8*FPS)):
    x=i/FPS; I=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(I); ct(d,470,'14 to 15 of 16 right,\nfour choices each.',F(84,0),Y); ct(d,730,'silent clips, two rounds. You just saw\nonly ones it got right.',F(42,5),GR)
    if x>2: ct(d,960,'From the studies’ titles and who was\nin the clip, no video: 14 of 16.',F(52),WH); ct(d,1130,'So some of this is guessable.',F(52),WH)
    ct(d,1720,'AI: GPT-6.3 Astra. A small first test. The leaf clip is not one\nof the 16. Meanings: published by the scientists who filmed them.',F(27,7),DIM); out.stdin.write(I.tobytes()); N+=1
out.stdin.close(); out.wait(); print('scene starts',starts,'total',round(N/FPS,1),'s')
