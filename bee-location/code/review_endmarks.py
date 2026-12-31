"""End-mark check. One frame in memory at a time; only small copied crops are kept. Stops itself above 1 GB. Usage: review_endmarks.py <seconds of video>"""
import sys,resource,numpy as np,cv2
sys.path.insert(0,'location-2026-12-31'); import feasibility as f
from scipy.signal import sosfiltfilt,butter
cv2.setNumThreads(1); N=int(float(sys.argv[1])*60); S=[q for q in f.R[::4] if q['s']>=90 and q['s']+150<N]; act=[]; k=0; S.sort(key=lambda q:q['s']); res={'e1':[],'e2':[]}
sos=butter(3,[10,17],'band',fs=60,output='sos'); c=cv2.VideoCapture('video/Record_2022-6-21_12-49-15_csi0.mp4')
def finish(q,z):
    if len({a.shape for a in z})!=1: return
    e=np.sqrt((sosfiltfilt(sos,np.array(z,np.float32),axis=0)**2).mean((1,2))); e=np.convolve(e,np.ones(5)/5,'same')
    for m in res:
        j=q[m]-q['s']+90
        if 45<=j<195: res[m].append(e[j-45:j+46])
for n in range(N):
    ok,g=c.read()
    if not ok: break
    while k<len(S) and S[k]['s']-90<=n: act.append((S[k],[])); k+=1
    keep=[]
    for q,z in act:
        x,y=int(sum(q['x'])/2),int(sum(q['y'])/2); z.append(g[max(0,y-28):y+28:2,max(0,x-28):x+28:2,1].copy())
        if len(z)==241: finish(q,z)
        else: keep.append((q,z))
    act=keep
    if n%60==0 and resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>1e9: sys.exit("over 1 GB, stopped itself")
print('frames',n+1,'peak MB',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
for m,v in res.items():
    if len(v)<5: print(m,len(v),'runs, too few'); continue
    a=np.median(v,0); h=(np.percentile(a,5)+np.percentile(a,95))/2; print(m,len(v),'runs; half-level crossings from the mark, s',[round((i-45)/60,3) for i in range(1,91) if (a[i]-h)*(a[i-1]-h)<0])
