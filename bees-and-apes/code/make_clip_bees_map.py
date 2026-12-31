"""bee_clip.py <out.mp4>: vertical clip. Lines: the measured path of the shaking spot, and the models' real answers turned back to the field."""
import cv2,json,math,re,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30; BG=(12,14,13); Y=(255,214,60); WH=(240,240,235); GR=(180,186,181); DIM=(135,141,136)
F=lambda s,i=2: ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',s,index=i)
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','2','-crf','19','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE); N=[0]
def put(c): out.stdin.write(c.tobytes()); N[0]+=1
def ct(d,y,s,f,fill,x=W/2,anchor='ma'):
    for l in s.split('\n'): d.text((x,y),l,font=f,fill=fill,anchor=anchor); y+=int(f.size*1.2)
ease=lambda x: 0 if x<=0 else 1 if x>=1 else x*x*(3-2*x)
CR='Footage: Galopin, Richard & Touya 2024 (zenodo.org/records/10590029),\nCC BY 4.0. Cropped and brightened; lines and text added.'
D=json.load(open('dancer18.json')); cm=lambda A: math.degrees(math.atan2(sum(math.sin(math.radians(q)) for q in A),sum(math.cos(math.radians(q)) for q in A)))%360
comb=cm([o['angle'] for o in D if o['length']>=9]); nrun=sum(o['length']>=9 for o in D); SUN=143.8; bear=(SUN+comb)%360
K=json.load(open('test/key.json')); A=[]
for m,rs in (('astra','12'),('claude-opus-5-6','1')):
    for n,k in K.items():
        if k['answer'] is None: continue
        for r in rs:
            b=json.loads(re.findall(r'\{"bearing".*\}',open(f'test/out/{n}-{r}-{m}.txt').read())[-1])['bearing']; a=(b-k['told_sun']-k['turn'])%360; a=-a%360 if k['mirror'] else a; A.append((k['true_sun']+a)%360)
miss=[abs((x-90+180)%360-180) for x in A]; print('dancer',round(comb),nrun,'bearing',round(bear),'| answers',sorted(map(round,A)),'miss',round(min(miss)),round(max(miss)))
cap=cv2.VideoCapture('video/Record_2022-6-21_12-49-15_csi0.mp4')
def grab(f0,n,step=2):
    cap.set(1,f0)
    for i in range(n*step):
        ok,g=cap.read()
        if i%step==0: yield f0+i,g
def bright(g,z):
    # even out the infrared lamps: divide by the local average light, then a little contrast
    q=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY).astype(np.float32); m=cv2.blur(cv2.blur(q,(121,121)),(121,121)); v=(q-m)/(np.sqrt(cv2.blur((q-m)**2,(161,161)))+3)
    even=np.clip(92+44*v,0,255); return cv2.cvtColor((np.clip(q*1.7,0,235)*(1-z)+even*z).astype(np.uint8),cv2.COLOR_GRAY2RGB)
# 1 wide, then push in to the dancer; 2 real-time dancing with measured paths
f0=int(505.3*60); cxy=np.array([344.,590.]); T1,T2=4.4,11.2
for i,(fn,g) in enumerate(grab(f0,int((T1+T2)*FPS))):
    t=i/FPS; z=ease((t-3.0)/1.6); w=720*(1-z)+230*z; c0=np.array([640,360])*(1-z)+(cxy+[0,-2])*z; x0=min(max(0,c0[0]-w/2),1280-w); y0=min(max(0,c0[1]-w/2),720-w); s=1000/w
    M=np.float32([[s,0,-x0*s],[0,s,-y0*s]]); im=cv2.warpAffine(bright(g,min(1,t/2.5)),M,(1000,1000),flags=cv2.INTER_CUBIC); P=lambda p:(int((p[0]-x0)*s),int((p[1]-y0)*s)); cnt=0
    if t>T1-.3:
        for o in D:
            if o['a']<f0+(T1-.3)*60 or fn<o['a'] or o['length']<9: continue
            u=min(1,(fn-o['a'])/(o['b']-o['a'])); p0,p1=np.array(o['p0']),np.array(o['p1']); q=p0+(p1-p0)*u; live=fn<=o['b']+12; cnt+=1
            if live: cv2.line(im,P(p0),P(q),(20,20,20),17,cv2.LINE_AA); cv2.line(im,P(p0),P(q),Y,9,cv2.LINE_AA); cv2.circle(im,P(q),13,(255,255,255),-1,cv2.LINE_AA)
            else: L=im.copy(); cv2.line(L,P(p0),P(p1),Y,4,cv2.LINE_AA); im=cv2.addWeighted(L,.55,im,.45,0)
    c=Image.new('RGB',(W,H),BG); c.paste(Image.fromarray(im),(40,420)); d=ImageDraw.Draw(c)
    ct(d,235,'Somewhere in this dark beehive,\na bee is giving directions.' if t<T1-.6 else ('This one. Watch her shake.' if t<T1+4 else 'She circles back, and shakes again,\nroughly the same way each time.'),F(60),WH)
    if t>T1+6.5: ct(d,1470,'“Food is this way.”',F(92,0),Y); ct(d,1600,'meaning published by scientists',F(40,5),GR)
    elif t>T1: ct(d,1490,'yellow line: her measured path while she shakes',F(38,5),GR)
    ct(d,1770,CR,F(27,7),DIM); put(c)
# 3 rule + map
C=(540,960); R=330; pol=lambda b,r:(C[0]+r*math.sin(math.radians(b)),C[1]-r*math.cos(math.radians(b)))
def arrow(d,b,r,col,w):
    p,q=C,pol(b,r); d.line((*p,*q),fill=col,width=w)
    for e in (150,210): h=(q[0]+30*math.sin(math.radians(b+e)),q[1]-30*math.cos(math.radians(b+e))); d.line((*q,*h),fill=col,width=w)
T3=17.0; TA=8.4
AER=cv2.cvtColor(cv2.imread('map-2026-12-31/aerial.jpg'),cv2.COLOR_BGR2RGB); AER=np.clip(AER.astype(np.float32)*1.22,0,255).astype(np.uint8); PXM=2000/800; PY,PH=400,1010
def aerial(t):
    # real photo, 2.5 pixels a metre, hive at its centre; starts wide, pushes in until 230 m is about 540 px
    z=ease((t-TA-.7)/1.6); sc=1.36*(1-z)+2.35*z; hx=540*(1-z)+300*z; hy=505*(1-z)+520*z; k=sc/PXM; M=np.float32([[k,0,hx-1000*k],[0,k,hy-1000*k]])
    im=Image.fromarray(cv2.warpAffine(AER,M,(W,PH),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)); d=ImageDraw.Draw(im); p=lambda b,m_:(hx+sc*m_*math.sin(math.radians(b)),hy-sc*m_*math.cos(math.radians(b))); h=(hx,hy)
    def ln(b,col,w): d.line((*h,*p(b,230)),fill=(15,15,15),width=w+5); d.line((*h,*p(b,230)),fill=col,width=w)
    u=t-TA-2.4
    if u<0: ln(bear,Y,8)
    else:
        n=min(len(A),int(u/.11)+1)
        for x in A[:n]: d.line((*h,*p(x,230)),fill=(15,15,15),width=8)
        for x in A[:n]: d.line((*h,*p(x,230)),fill=Y,width=4)
    if t>=13.2:
        g=ease((t-13.2)/.5); q=p(90,230); r=int(25*g); R_=sc*230; d.arc((hx-R_,hy-R_,hx+R_,hy+R_),min(A)-90,0,fill=(255,95,70),width=8); d.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=(70,220,120),outline=(255,255,255),width=5)
        if g>=1: d.text((q[0],q[1]+40),'the food,\n230 m away',font=F(40,0),fill=(255,255,255),anchor='ma',align='center',stroke_width=4,stroke_fill=(15,15,15))
    d.regular_polygon((hx,hy,24),6,fill=(255,255,255),outline=(15,15,15)); d.text((hx,hy+34),'hive',font=F(40,0),fill=(255,255,255),anchor='ma',stroke_width=4,stroke_fill=(15,15,15))
    L=100*sc; d.line((40,PH-40,40+L,PH-40),fill=(15,15,15),width=12); d.line((40,PH-40,40+L,PH-40),fill=(255,255,255),width=6); d.text((40,PH-52),'100 m',font=F(32,0),fill=(255,255,255),anchor='ls',stroke_width=3,stroke_fill=(15,15,15))
    d.text((W-50,50),'N ↑',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',38),fill=(255,255,255),anchor='rt',stroke_width=3,stroke_fill=(15,15,15)); return im
for i in range(int(T3*FPS)):
    t=i/FPS; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); s=ease((t-4.2)/2.2); up=SUN*s; ln=(comb+SUN*s)
    d.ellipse((C[0]-430,C[1]-430,C[0]+430,C[1]+430),fill=(22,27,23),outline=(48,56,50),width=3)
    if t>5.6:
        for n,b in (('N',0),('E',90),('S',180),('W',270)): q=pol(b,470); d.text(q,n,font=F(40),fill=DIM,anchor='mm')
    q=pol(up,400); d.line((*C,*pol(up,360)),fill=(120,110,70),width=5); d.ellipse((q[0]-26,q[1]-26,q[0]+26,q[1]+26),fill=(255,170,40)); lab=pol(up,340 if s<.5 else 330)
    d.text((q[0]+(44 if s<.5 else -44),q[1]),'up = toward the sun' if s<.02 else 'sun',font=F(36),fill=(255,190,90),anchor='lm' if s<.5 else 'rm')
    arrow(d,ln,300,Y,10)
    d.regular_polygon((C[0],C[1],22),6,fill=(235,235,230)); 
    if t>5.6: d.text((C[0],C[1]+34),'hive',font=F(34),fill=WH,anchor='ma')
    if t>=TA:
        full=c.copy(); ImageDraw.Draw(full).rectangle((0,PY-160 if False else PY,W,1470),fill=BG); full.paste(aerial(t),(0,PY)); c=Image.blend(c,full,ease((t-TA)/.7)); d=ImageDraw.Draw(c)
    top='The rule biologists worked out:\nstraight up means toward the sun.' if t<4.0 else ('So turn the hive to match the real sun,\nand her dance becomes a map.' if t<TA else ('This is the real place, from the air.' if t<TA+2.4 else ('I told two AIs that rule and where\nthe sun was. They had to find the food.' if t<13.2 else 'And this is where the scientists\nhad put the food.')))
    ct(d,235,top,F(56),WH)
    if t<TA: ct(d,1490,f'her average direction over {nrun} runs',F(40,5),GR)
    elif t<TA+2.4: ct(d,1470,'yellow line: the way this one bee points',F(40,5),GR)
    elif t<13.2: ct(d,1470,f'{len(A)} answers from two AIs',F(46),Y); ct(d,1540,'Five pieces of one recording, each secretly\nturned so knowing the study would not help.',F(38,5),GR)
    else: ct(d,1470,f'Every answer: {round(min(miss))} to {round(max(miss))} degrees off.',F(56,0),Y); ct(d,1560,'A random guess lands this close 1 time in 9.',F(38,5),GR)
    ct(d,1735,'Lines show direction only, drawn to the feeder’s distance. Hive and feeder:\nGalopin, Richard & Touya 2024. Aerial photo: IGN, BD ORTHO, flown\n25 July 2024 (after the study), Licence Ouverte 2.0; brightened.' if t>=TA else 'Dance direction measured from footage by Galopin, Richard & Touya 2024.',F(26,7),(160,166,161)); put(c)
# 4 card
for i in range(int(7.4*FPS)):
    t=i/FPS; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); ct(d,260,'An AI watched bees dance\nand pointed at their food.',F(74,0),WH)
    B=[(.4,'Ten more pieces, another day:','Astra landed within 15 degrees of the\nscientists’ own reading on all ten.',Y),(1.8,'I shuffled one video’s frames.','Both AIs noticed, put them back in\norder, and read the dance anyway.',Y),(3.2,'It isn’t perfect.','It also “read” a dance in a stretch where\nthe scientists had marked none.',(230,120,100))]
    for j,(u,a,b,col) in enumerate(B):
        if t>u: ct(d,560+j*300,a,F(50,0),col,90,'la'); ct(d,632+j*300,b,F(46,5),WH,90,'la')
    if t>4.4: ct(d,1500,'A small first test. The AIs were told the rule\nof the dance; they wrote their own code to see it.',F(38,5),GR)
    ct(d,1770,'GPT-6.3 Astra and Claude Opus 5.6. Videos: Galopin et al. 2024, CC BY 4.0.',F(27,7),DIM); put(c)
out.stdin.close(); out.wait(); print(round(N[0]/FPS,1),'seconds')
