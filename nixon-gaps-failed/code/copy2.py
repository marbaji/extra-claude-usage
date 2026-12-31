# find each clip in a second digitised copy by matching loudness contours, then cut the same stretch
import json,subprocess,numpy as np,soundfile as sf
C=json.load(open('test/clips.json'));CP={'779-002':['audio/nt/779-002.mp3'],'421-018':['audio/nt/421-018a.mp3','audio/nt/421-018b.mp3'],'422-033':['audio/nt/422-033a.mp3','audio/nt/422-033b.mp3'],'886-008':['audio/nt-886-008.mp3'],'741-002':['audio/miller-741-002a.mp3']}
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
def env(x):
    n=len(x)//160;e=np.log(np.sqrt((x[:n*160].reshape(n,160)**2).mean(1))+1e-4);return e
from scipy.signal import fftconvolve
def ncc(L,s):
    s=(s-s.mean())/(s.std()+1e-9);n=len(s);c=fftconvolve(L,s[::-1],'valid');k=np.ones(n);m=fftconvolve(L,k,'valid')/n;v=np.sqrt(np.maximum(fftconvolve(L*L,k,'valid')/n-m*m,1e-6));return c/(n*v)
out={}
for conv,fs in CP.items():
    P=[(f,pcm(f)) for f in fs];E=[(f,p,env(p)) for f,p in P]
    for i,c in C.items():
        if i[0]!='D' and i[0]!='T' or conv not in i: continue
        x,sr=sf.read(c['wav']);s=env(x[::2]);best=(-1,)
        for f,p,e in E:
            for sp in (.97,.98,.99,1.0,1.01,1.02,1.03):
                q=np.interp(np.arange(0,len(s),sp),np.arange(len(s)),s)
                r=ncc(e,q);j=int(r.argmax())
                if r[j]>best[0]: best=(float(r[j]),f,j*.02,sp,len(q)*.02)
        r,f,t,sp,d=best;ok=r>.6;print(i,round(r,2),f.split('/')[-1],round(t,1),'speed',sp,'' if ok else 'NOT FOUND')
        if ok:
            o=f'clips/C2{i}.wav';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-t',str(d),'-i',f,'-ac','1','-ar','16000',o],check=True)
            out[i]=dict(wav=o,g0=c['g0']/sp,g1=c['g1']/sp)
json.dump(out,open('test/clips2.json','w'),indent=1);print(len(out),'matched')
