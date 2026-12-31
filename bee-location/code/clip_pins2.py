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
import csv
PINS=[(float(x['field_bearing']),float(x['real_m']),int(x['miss_m'])) for x in csv.DictReader(open('location-2026-12-31/results.csv')) if x['test']=='feeder']; A=[q[0] for q in PINS]; mm=[q[2] for q in PINS]
miss=[abs((x-90+180)%360-180) for x in A]; print(len(PINS),'pins, misses',sorted(mm)); T_ONLY=float(sys.argv[2]) if len(sys.argv)>2 else None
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

T3=8.4
for i in range(int(T3*FPS)):
    t=i/FPS; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); s=ease((t-4.2)/2.2); up=SUN*s; ln=(comb+SUN*s)
    d.ellipse((C[0]-430,C[1]-430,C[0]+430,C[1]+430),fill=(22,27,23),outline=(48,56,50),width=3)
    if t>5.6:
        for n,b in (('N',0),('E',90),('S',180),('W',270)): q=pol(b,470); d.text(q,n,font=F(40),fill=DIM,anchor='mm')
    q=pol(up,400); d.line((*C,*pol(up,360)),fill=(120,110,70),width=5); d.ellipse((q[0]-26,q[1]-26,q[0]+26,q[1]+26),fill=(255,170,40))
    d.text((q[0]+(44 if s<.5 else -44),q[1]),'up = toward the sun' if s<.02 else 'sun',font=F(36),fill=(255,190,90),anchor='lm' if s<.5 else 'rm')
    arrow(d,ln,300,Y,10); d.regular_polygon((C[0],C[1],22),6,fill=(235,235,230))
    if t>5.6: d.text((C[0],C[1]+34),'hive',font=F(34),fill=WH,anchor='ma')
    ct(d,235,'The rule biologists worked out:\nstraight up means toward the sun.' if t<4.0 else 'So turn the hive to match the real sun,\nand her dance becomes a map.',F(56),WH)
    ct(d,1490,f'her average direction over {nrun} runs',F(40,5),GR); ct(d,1735,'Dance direction measured from footage by Galopin, Richard & Touya 2024.',F(26,7),(160,166,161)); put(c)
# 3b clock: the same directions on a clock face. One minute mark is 6 degrees; east is 3 o'clock.
MB=cm(A); print('mean pin bearing',round(MB,1),'= minute mark',round(MB/6,2),'misses in marks',round(min(miss)/6,1),round(max(miss)/6,1)); G=(70,220,120)
for i in range(int(8.2*FPS)):
    t=i/FPS; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); d.ellipse((C[0]-430,C[1]-430,C[0]+430,C[1]+430),fill=(22,27,23),outline=(150,156,151),width=5)
    for m in range(60): d.line((*pol(m*6,424),*pol(m*6,392 if m%5==0 else 408)),fill=(200,205,200) if m%5==0 else (130,136,131),width=7 if m%5==0 else 3)
    for hh in range(1,13): d.text(pol(hh*30,345),str(hh),font=F(52,0) if hh==3 else F(44),fill=G if hh==3 and t>1.2 else (200,205,200),anchor='mm')
    if t>3.2:
        for b in A[:min(len(A),int((t-3.2)/.06)+1)]: d.line((*C,*pol(b,392)),fill=(120,102,40),width=3)
    if t>1.2: d.line((*C,*pol(90,300*ease((t-1.2)/.6))),fill=G,width=12)
    if t>4.4: d.line((*C,*pol(MB,392*ease((t-4.4)/.6))),fill=Y,width=12)
    d.ellipse((C[0]-18,C[1]-18,C[0]+18,C[1]+18),fill=(235,235,230))
    ct(d,235,'Now picture a clock.\nThe food is straight at 3.' if t<3.2 else 'Two AIs watched the dances.\nThey pointed here.',F(56),WH)
    if t>5.4: ct(d,1455,'About 2 minute marks off.',F(64,0),Y)
    if t>5.4: ct(d,1560,f'Thick line: average of {len(A)} answers. Thin lines: every answer.\nEach video was secretly turned, so nobody could look it up.',F(36,5),GR)
    ct(d,1735,'Direction only. Hive and feeder: Galopin, Richard & Touya 2024.',F(26,7),(160,166,161)); put(c)
# 3c the map, from how far bees fly down to the pins. All three photos are centred on the hive.
IM=[(16000,'wide16km'),(4000,'mid4km'),(800,'aerial')]; IM=[(w,np.clip(cv2.cvtColor(cv2.imread(f'map-2026-12-31/{n}.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)*1.22,0,255)) for w,n in IM]; PY,PH=400,1010
S0,S1=1010/12900,2.35  # pixels a meter: the 6 km ring fits; 230 m is 540 px
TX=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',38); T4=17.5; Z0,Z1=5.6,10.4
def aerial(t):
    z=ease((t-Z0)/(Z1-Z0)); sc=S0*(S1/S0)**z; g=max(0,min(1,math.log(sc/.8)/math.log(S1/.8))); hx=540-240*g; hy=505+15*g; im=None
    for w,a in IM:
        k=sc*w/a.shape[0]; v=cv2.warpAffine(a,np.float32([[k,0,hx-a.shape[1]/2*k],[0,k,hy-a.shape[0]/2*k]]),(W,PH),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        if im is None: im=v
        else:
            half=w/2*sc; yy,xx=np.mgrid[0:PH,0:W]; e=half-np.maximum(abs(xx-hx),abs(yy-hy)); al=np.clip(e/max(12,half*.12),0,1)*np.clip((sc*w-250)/500,0,1); im=im*(1-al[...,None])+v*al[...,None]
    im=Image.fromarray(np.clip(im,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); p=lambda b,m_:(hx+sc*m_*math.sin(math.radians(b)),hy-sc*m_*math.cos(math.radians(b))); f_=p(90,230); K=(15,15,15)
    r=6000*sc
    if t<Z0+1.6: d.ellipse((hx-r,hy-r,hx+r,hy+r),outline=(255,255,255),width=5); d.text((hx,hy-r+22),'6 km from the hive',font=F(38,0),fill=(255,255,255),anchor='ma',stroke_width=4,stroke_fill=K)
    end=t>Z1+.4
    if end:
        for b,m_,_ in PINS: d.line((*p(b,m_),*f_),fill=(255,95,70),width=4)
    if t>2.6 or t>Z0:
        q=5+8*z
        for b,m_,_ in PINS: x,y=p(b,m_); d.ellipse((x-q,y-q,x+q,y+q),fill=Y,outline=K,width=2+int(2*z))
        q=6+19*z; d.ellipse((f_[0]-q,f_[1]-q,f_[0]+q,f_[1]+q),fill=G,outline=(255,255,255),width=2+int(3*z))
    q=7+17*z; d.regular_polygon((hx,hy,q),6,fill=(255,255,255),outline=K)
    if t<Z0:
        d.text((hx-26,hy+4),'hive',font=F(38,0),fill=(255,255,255),anchor='rm',stroke_width=4,stroke_fill=K)
        if t>2.6: d.text((f_[0]+34,hy+4),'the food and all 15 pins',font=F(38,0),fill=Y,anchor='lm',stroke_width=4,stroke_fill=K)
    if end: d.text((hx,hy+34),'hive',font=F(40,0),fill=(255,255,255),anchor='ma',stroke_width=4,stroke_fill=K); d.text((f_[0],f_[1]+40),'the food,\n230 m away',font=F(40,0),fill=(255,255,255),anchor='ma',align='center',stroke_width=4,stroke_fill=K)
    m=next(q for q in (2000,1000,500,200,100) if q*sc<330 ); L=m*sc; d.line((40,PH-40,40+L,PH-40),fill=K,width=12); d.line((40,PH-40,40+L,PH-40),fill=(255,255,255),width=6); d.text((40,PH-52),f'{m//1000} km' if m>=1000 else f'{m} m',font=F(32,0),fill=(255,255,255),anchor='ls',stroke_width=3,stroke_fill=K)
    d.text((W-50,50),'N \u2191',font=TX,fill=(255,255,255),anchor='rt',stroke_width=3,stroke_fill=K); return im
for i in range(int(T4*FPS)):
    t=i/FPS; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); c.paste(aerial(t),(0,PY))
    ct(d,235,'Bees can fly kilometers for food.\nIt could be anywhere in here.' if t<2.6 else ('Longer shaking means farther away.\nWith both rules, the AIs dropped pins.' if t<Z0+1.6 else ('Zooming in...' if t<Z1+.4 else 'Up close, you can see the miss.')),F(56),WH)
    if t<2.6: ct(d,1470,'In one study, 95% of a colony\u2019s foraging was\nwithin 6 km of the hive.',F(40,5),GR)
    elif t<Z0+1.6: ct(d,1470,'15 pins from two AIs',F(56,0),Y); ct(d,1560,'GPT-6.3 Astra and Claude Opus 5.6.\nThe bees were only sent 230 meters this time.',F(38,5),GR)
    elif t>Z1+.4: ct(d,1470,f'{round(sum(mm)/len(mm))} meters off on average.',F(60,0),Y); ct(d,1565,f'Every pin: {min(mm)} to {max(mm)} meters off.\nAll of them fell short, and to the same side.\nOne hive, one feeder, one afternoon.',F(38,5),GR)
    ct(d,1735,'Hive and feeder: Galopin, Richard & Touya 2024. Distance rule: Kohl & Rutschmann\n2021. 6 km: Visscher & Seeley 1982. Aerial photos: IGN, BD ORTHO,\nnot from the day of the study, Licence Ouverte 2.0; brightened.',F(26,7),(160,166,161)); put(c)
out.stdin.close(); out.wait(); print(round(N[0]/FPS,1),'seconds')
