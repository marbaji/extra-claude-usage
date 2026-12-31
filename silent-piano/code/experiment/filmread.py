"""usage: filmread.py <weights> <cutoff> <outdir>. Reading each film shot, then the locked line-up against its own soundtrack."""
from peaks import *;import reader,peaks as pk
w,h,out=sys.argv[1],float(sys.argv[2]),f'{ROOT}/runs/{sys.argv[3]}';os.makedirs(out,exist_ok=True);reader.DRIFT=pk.DRIFT=1.0
SH=dict(A=('carnegie',3723.6,3756.1),B=('carnegie',3794.1,3801.7),C=('carnegie',3827.4,3851.3),D=('carnegie',3869.8,3886.3),E=('carnegie',3897.9,3911.2),F=('detour_640',599.7,622.9),G=('detour_640',643.5,658.1),**{f'P{i+1}':('moonlight',a,b) for i,(a,b) in enumerate([(191.5,243.5),(390.9,413.2),(618.4,634.9),(808.3,821.1),(848.2,868.4),(910.2,939.7),(976.2,994.4),(1009.3,1026.0),(1038.4,1059.1)])},Q1=('gimpel2',135.6,164.0),Q2=('gimpel2',402.2,420.7),Q3=('gimpel2',453.4,473.0))
MP=dict(carnegie=np.load(f'{ROOT}/runs/film_carnegie_M3.npy'),detour_640=np.load(f'{ROOT}/runs/film_detour_M.npy'),moonlight=np.load(f'{ROOT}/runs/film_moonlight_M.npy'),gimpel2=np.load(f'{ROOT}/runs/film_gimpel_Q3_M.npy'));AU=dict(carnegie=('carnegie',3680.),detour_640=('detour',580.),moonlight=('moonlight',60.),gimpel2=('gimpel2',0.))
def film_strip(s):
    f,a,b=SH[s];p=f'{ROOT}/runs/strips/film_{s}.npy'
    if os.path.exists(p):return np.load(p)
    c=cv2.VideoCapture(f'{ROOT}/data/films/{f}.mp4');c.set(0,a*1000);o=[];k=0;fr=None
    while True:
        ok,x=c.read();t=c.get(0)/1000-a
        if not ok or t>b-a:break
        while k/25<=t+1e-6:o.append(cv2.warpPerspective(cv2.cvtColor(x,6),MP[f] if s!='Q1' else np.load(f'{ROOT}/runs/film_gimpel_Q1_M.npy'),(800,144),flags=cv2.INTER_CUBIC));k+=1
    o=np.stack(o);np.save(p,o);return o
def sound(f):
    n,o=AU[f];m=pretty_midi.PrettyMIDI(f'{ROOT}/data/films/audio/{n}.mid');z=np.array(sorted([x.start+o,x.end+o,x.pitch,x.velocity] for i in m.instruments for x in i.notes));return z
G=np.arange(-.5,.501,.025)
def best(k,e):
    v=[score(k,e+np.array([z,z,0,0]))['f1'] for z in G];i=int(np.argmax(v));return v[i],round(float(G[i]),3)
if __name__=='__main__':
    m=net()
    if w!='base':m.load_state_dict(torch.load(f'{ROOT}/checkpoints/{w}.pth',map_location=DEV))
    rng=np.random.default_rng(7);res=[]
    for s,(f,a,b) in SH.items():
        if len(sys.argv)<=4 and f in('moonlight','gimpel2'):continue
        if len(sys.argv)>4 and s not in sys.argv[4].split(','):continue
        P=probs(m,stretch(film_strip(s)));np.save(f'{out}/p_{s}.npy',P);e=peaks(P,h);np.save(f'{out}/n_{s}.npy',e);k=sound(f);L=b-a
        cut=lambda K,t0:(lambda q:q-np.array([t0,t0,0,0]))(K[(K[:,0]>=t0)&(K[:,0]<t0+L)])
        T=cut(k,a);tr,sl=best(T,e);D=[]
        pool=[(k,x) for x in np.arange(k[0,0],k[-1,0]-L*.8,.25) if abs(x-a)>=10+0*L and len(cut(k,x))>=5]
        # decoys keep 10 s away from any overlap with the shot when the film has enough music
        far=[p for p in pool if p[1]>b+10 or p[1]+L<a-10] or []
        oth=[(key(c),x) for c in CL for x in np.arange(0,max(1,key(c)[-1,0]-L),1.)]
        for _ in range(200):
            K,x=(lambda q:q[rng.integers(len(q))])(far if far and rng.random()<.5 else oth)
            D.append(best(cut(K,x),e)[0])
        D=np.array(D);r=dict(shot=s,film=f,secs=round(L,1),read=len(e),sound=len(T),score=tr,slip=sl,beats=round(float((tr>D).mean()*100),1),decoy_mid=round(float(np.median(D)),1),decoy_max=round(float(D.max()),1),same_film_decoys=len(far));res.append(r);print(r,flush=True)
    json.dump(res,open(f'{out}/lineup.json','w'))
