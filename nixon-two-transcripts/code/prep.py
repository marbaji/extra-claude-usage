import numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
def prep(x,sr,v):
    s=1.0
    if v in('clean','cleanslow'):
        import noisereduce as nr
        x=nr.reduce_noise(y=x,sr=sr,stationary=False,prop_decrease=.8)
    if v in('band','clean','cleanslow'): x=sosfiltfilt(butter(4,[150,3800],'band',fs=sr,output='sos'),x)
    if v in('level','band','clean','cleanslow'):
        n=int(.4*sr);e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))+1e-4;x=x/np.maximum(e,np.percentile(e,30));x=x/np.abs(x).max()*.9
    if v in('slow','cleanslow'):
        import subprocess,tempfile
        f=tempfile.mktemp('.wav');sf.write(f,x,sr);g=f+'o.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af','atempo=0.8',g],check=True);x,_=sf.read(g);s=1/.8
    return x.astype(np.float32),s
