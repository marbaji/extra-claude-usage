"""Follow dancer 18's shaking spot in each marked run: centre of the 11 to 17 Hz flicker, first third to last third. Writes dancer18.json"""
import cv2,csv,json,math,numpy as np
R=sorted([x for x in csv.DictReader(open('database/database/runs-with-coordinates.csv')) if '2022-6-21' in x['file_path'] and x['dance']=='18' and x['clearness']=='clear'],key=lambda x:int(x['start_frame']))
c=cv2.VideoCapture('video/Record_2022-6-21_12-49-15_csi0.mp4'); out=[]
for x in R:
    a,b=int(x['start_frame']),int(x['end_frame']); X=int((float(x['start_x'])+float(x['end_x']))/3);Y=int((float(x['start_y'])+float(x['end_y']))/3); r=45; a0=a-14; c.set(1,a0); F=[]
    for _ in range(b+14-a0): ok,g=c.read(); F.append(g[Y-r:Y+r,X-r:X+r,2].astype(np.float32))
    F=np.array(F); w=20; f=np.fft.rfftfreq(w,1/60); E=[]; T=[]
    for i in range(0,len(F)-w,2):
        q=F[i:i+w]; q=q-q.mean(0); e=(abs(np.fft.rfft(q*np.hanning(w)[:,None,None],axis=0))**2)[(f>=10)&(f<=17.5)].sum(0); e=cv2.GaussianBlur(e.astype(np.float32),(0,0),5); E.append(np.log(e+1e-3)); T.append(a0+i+w//2)
    E=[e for e,t in zip(E,T) if a+2<=t<=b-2]; T=[t for t in T if a+2<=t<=b-2]
    if len(T)<6: continue
    # smoothest strong path: a bee moves at most 3 pixels between samples
    S=[E[0]]; B=[]; K=3
    for e in E[1:]:
        p=np.pad(S[-1],K,constant_values=-1e9); st=np.stack([p[K+dy:K+dy+2*r,K+dx:K+dx+2*r]-.04*(dx*dx+dy*dy) for dy in range(-K,K+1) for dx in range(-K,K+1)]); j=st.argmax(0); B.append(j); S.append(st.max(0)+e)
    y,x_=np.unravel_index(S[-1].argmax(),S[-1].shape); Q=[(x_,y)]
    for j in B[::-1]: k=j[y,x_]; y,x_=y+k//(2*K+1)-K,x_+k%(2*K+1)-K; Q.append((x_,y))
    Q=Q[::-1]; P=[(t,X-r+q[0],Y-r+q[1]) for t,q in zip(T,Q)]
    t=np.array([p[0] for p in P],float); vx=np.polyfit(t,[p[1] for p in P],1); vy=np.polyfit(t,[p[2] for p in P],1); ang=math.degrees(math.atan2(vx[0],-vy[0]))%360; L=math.hypot(vx[0],vy[0])*(b-a)
    out.append(dict(a=a,b=b,hand=float(x['angle']),angle=round(ang),length=round(L,1),p0=[float(np.polyval(vx,a)),float(np.polyval(vy,a))],p1=[float(np.polyval(vx,b)),float(np.polyval(vy,b))]))
g=lambda p,q:(p-q+180)%360-180
for o in out: print(o['a']/60,'hand',o['hand'],'ours',o['angle'],'len',o['length'])
cm=lambda A: math.degrees(math.atan2(sum(math.sin(math.radians(q)) for q in A),sum(math.cos(math.radians(q)) for q in A)))%360
good=[o for o in out if o['length']>=9]; print(len(out),len(good),'mean ours',cm([o['angle'] for o in good]),'hand',cm([o['hand'] for o in out])); json.dump(out,open('dancer18.json','w'))
