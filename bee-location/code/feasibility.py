"""What distance do the scientists' own hand readings give for the feeder video, and which of their two end times matches the shaking in the footage? No AI runs."""
import numpy as np,math,cv2,json
from scipy.signal import butter,sosfiltfilt
S=[l.rstrip('\n').split('\t') for l in open('feeder_sql/Visual_runs_table.sql') if l.startswith('nap')]
Q=2/3 # this table's positions are in 1920x1080 units
R=[dict(dance=s[1],s=int(s[2]),e1=int(s[3]),e2=int(s[11]),ang=int(s[4]),x=[int(s[7])*Q,int(s[9])*Q],y=[int(s[8])*Q,int(s[10])*Q]) for s in S if s[6]=='linear']
K=lambda t:(t-.2917)/1.4282*1000; A=lambda t:390*t
if __name__=='__main__':
    print('piece, runs in circle, dances, mean s (first, final), Kohl m (first, final), authors m (final), median final')
    for p in range(5):
        r=[q for q in R if p*7200<=q['s']<(p+1)*7200 and math.hypot(sum(q['x'])/2-640,sum(q['y'])/2-360)<310]
        a=np.array([(q['e1']-q['s'])/60 for q in r]);b=np.array([(q['e2']-q['s'])/60 for q in r]);g=np.radians([q['ang'] for q in r])
        print(p,len(r),len({q['dance'] for q in r}),a.mean().round(3),b.mean().round(3),'|',K(a.mean()).round(),K(b.mean()).round(),'|',A(b.mean()).round(),'|',np.median(b).round(3),'angle',round(math.degrees(math.atan2(np.sin(g).mean(),np.cos(g).mean()))%360))
    # shaking strength around each hand-read run
    cv2.setNumThreads(2); c=cv2.VideoCapture('video/Record_2022-6-21_12-49-15_csi0.mp4'); H=14; F=[]
    while True:
        ok,g=c.read()
        if not ok: break
        F.append(cv2.resize(cv2.cvtColor(g,cv2.COLOR_BGR2GRAY),(640,360),interpolation=cv2.INTER_AREA))
    F=np.array(F); print(F.shape); sos=butter(3,[10,17],'band',fs=60,output='sos'); W=60; al={'s':[],'e1':[],'e2':[]}
    for q in R:
        if q['s']-150<0 or q['e1']+150>len(F): continue
        t=np.arange(q['s']-120,q['e1']+121); u=np.clip((t-q['s'])/max(1,q['e2']-q['s']),0,1); X=(q['x'][0]+u*(q['x'][1]-q['x'][0]))/2; Y=(q['y'][0]+u*(q['y'][1]-q['y'][0]))/2
        # fixed window over the run's mid path
        x,y=int(X.mean()),int(Y.mean()); x0,y0=max(0,x-H),max(0,y-H); z=F[t[0]:t[-1]+1,y0:y0+2*H,x0:x0+2*H].astype(np.float32); b=sosfiltfilt(sos,z,axis=0); env=np.sqrt((b**2).mean((1,2))); env=np.convolve(env,np.ones(5)/5,'same')
        for k in al:
            i=q[k]-t[0]
            if i-W>=0 and i+W<len(env): al[k].append(env[i-W:i+W+1])
    out={}
    for k,v in al.items():
        m=np.median(np.array(v),0); out[k]=m.round(3).tolist(); lo,hi=np.percentile(m,5),np.percentile(m,95); h=(lo+hi)/2; cr=[round((i-W)/60,3) for i in range(1,len(m)) if (m[i]-h)*(m[i-1]-h)<0]
        print(k,len(v),'low',lo.round(2),'high',hi.round(2),'half-level crossing, s from the mark:',cr); print('  ',m[::6].round(2))
    json.dump(out,open('location-2026-12-31/envelope.json','w'))
