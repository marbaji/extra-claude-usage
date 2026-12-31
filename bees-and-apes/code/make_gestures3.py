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
gr='Footage: Roberts, Murray & Roberts 2019, Human Nature, CC BY 4.0.\nCropped; text added.'
OK='GPT-6.3 Astra’s own words'; R='clips/raw/'
# clip, words, which Astra try, right?, credit, delay, track, parts, scientists' meaning (misses only)
S=[('clip_16','Give me some food.',2,True,g15,.9,track('s4',[LA,RA],0,4.35),[(G+'s4.mp4',1.9,4.4,1,(330,0,540),'A bonobo raises both arms\nto its keeper.'),(G+'s4.mp4',4.4,5.1,.35,(330,0,540),'And here comes the food.\n(slowed down)')],''),
('clip_05','Carry me on your back again.',2,True,boe,.5,None,[('clip-2026-12-31/lin_0.mp4',22.2,23.2,.45,(760,230,560),'A young chimpanzee puts a hand on\nher mother’s face. (slowed down)'),('clip-2026-12-31/lin_32.mp4',23.9,25.4,1,(754,0,1080),'Half a minute later,\nshe gets her ride.')],''),
('clip_07','Throw me some food.',1,True,g15,.4,track('s1',[RA],1.5,5.6),[(G+'s1.mp4',1.55,4.2,1,(310,130,400),'A bonobo stands up\nand raises an arm.')],''),
('clip_21','Stay here and keep\nplaying with me.',1,True,g14,.5,track('play',[RA],3.2,6.35,False,5),[(G+'play.mp4',4.0,6.3,1,(15,0,360),'A bonobo holds on\nto a friend’s leg.'),(G+'play.mp4',8.8,10.6,1,(80,0,360),'They play.')],''),
('clip_18','Groom my shoulder.',2,True,gr,.4,None,[(G+'groom.mp4',.4,1.9,.7,(0,80,400),'A chimpanzee sits down close\nand leans in.'),(G+'groom.mp4',3.6,5.0,1,(170,90,400),'The grooming starts.')],''),
('clip_18','Give me some of your food.',1,False,gr,0,None,[(G+'groom.mp4',.4,1.9,.6,(0,80,400),'It isn’t always right. Same clip,\nits other try:')],'to be groomed'),
('clip_21','Stay here with me.',2,False,g14,0,track('play',[RA],3.2,6.35,False,5),[(G+'play.mp4',3.6,6.1,1,(15,0,360),'And the leg pull,\nits other try:')],'to play')]
# --- check every line against the saved answers and the blind verdicts
Z=json.load(open('openended-2026-12-31/scored.json')); K=json.load(open('openended-2026-12-31/key.json')); nm={v['old']:n for n,v in K.items()}
for c,w,t,ok,*_ in S:
    d=Z['A'][f'astra|open|{t}~{nm[c]}']; m=next(x for q,x,_ in Z['V'][f'astra|open|{t}~{nm[c]}'] if q); assert d['asking']==w.replace('\n',' '),(c,d['asking'],w); assert (m and d['signal']=='yes')==ok,(c,m,d['signal']); assert K[nm[c]]['species'] in ' '.join(p[-1].lower() for p in _[3]) or not ok; print(c,'try',t,'ok')
fair=[n for n,v in K.items() if v['old'][0]=='c' and v['category']!='NONE' and v['old'] not in ('clip_03','clip_10','clip_19','clip_15')]; hit=lambda r,n: next(x for q,x,_ in Z['V'][r+'~'+n] if q) and Z['A'][r+'~'+n]['signal']=='yes'
T=[[hit(r,n) for n in fair] for r in ('astra|open|1','astra|open|2','astra|novideo|1')]; assert [len(fair)]+[sum(x) for x in T]==[12,5,6,0],T
N4=json.load(open('../../papers/subtitle-your-animal/numbers_apes.json'))['every_model']; assert [N4[k].split(' of ')[0] for k in sorted(N4) if k[:6]!='gemini']==['right 5','right 6','right 7','right 8','right 6','right 8'],N4
def fit(d,s,big,room):
    k=big
    while max(d.textlength(l,font=F(k,0)) for l in s.split('\n'))>room: k-=2
    return F(k,0)
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-crf','19','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE); N=0; starts=[]
def ct(d,y,s,f,fill):
    for l in s.split('\n'):
        assert d.textlength(l,font=f)<=W-50,('too wide',l); d.text((W/2,y),l,font=f,fill=fill,anchor='ma'); y+=int(f.size*1.2)
for c,sub,tryn,right,cr,delay,tr,parts,sci in S:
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
            if t_scene>=delay:
                q='“'+sub+'”'; f_=fit(d,q,92,W-70); two='\n' in sub; ct(d,1462 if two else 1475,q,f_,Y if right else (235,125,105)); ct(d,1462+int(2*f_.size*1.2)+12 if two else 1605,OK if right else 'Scientists: it is asking '+sci+'.',F(40,5),GR)
            ct(d,1770,cr,F(27,7),DIM); out.stdin.write(I.tobytes()); N+=1; t_scene+=1/FPS
starts.append(round(N/FPS,1))
for i in range(int(6.6*FPS)):
    x=i/FPS; I=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(I); ct(d,330,'Full dictionary,\nno multiple choice.\nRight, of 12 clips, in two tries:',F(56,2),WH)
    for y,(nm,sc) in zip((620,730,840),(('GPT-6.3 Astra','5 and 6'),('Claude Opus 5.6','6 and 8'),('Claude Fable 5.2','7 and 8'))): d.text((110,y),nm,font=F(64,2),fill=WH); d.text((W-110,y),sc,font=F(64,0),fill=Y,anchor='ra')
    if x>2: ct(d,1040,'Astra without the video: 0.',F(66,0),(235,125,105))
    ct(d,1720,'The AIs saw only the gesture, never what happened next.\nA small first test, judged blind by another company’s AI. Meanings: the scientists’ papers.',F(25,7),DIM); out.stdin.write(I.tobytes()); N+=1
out.stdin.close(); out.wait(); print('scene starts',starts,'total',round(N/FPS,1),'s')
