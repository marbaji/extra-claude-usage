"""Play a note list with a plain synthetic piano tone. usage: play.py <notes.csv or .npy> <seconds> <out.wav>"""
import sys,numpy as np;from scipy.io import wavfile
n=np.load(sys.argv[1])[:,[0,2]] if sys.argv[1].endswith('npy') else np.loadtxt(sys.argv[1],delimiter=',',skiprows=1);T=float(sys.argv[2]);sr=44100;x=np.zeros(int((T+3)*sr))
for t,p in n:
    f=440*2**((p-69)/12);d=min(3.,.5+90/f);k=np.arange(int(d*sr))/sr;y=np.zeros(len(k))
    for h in range(1,13):
        g=f*h*(1+.0004*h*h)**.5
        if g<16000:y+=np.sin(2*np.pi*g*k)*np.exp(-k*(1.6+f/500)*(.6+.4*h))/h**1.3
    y*=np.minimum(1,k/.004)*np.minimum(1,(d-k)/.03);i=int(max(0,t)*sr);x[i:i+len(y)]+=y[:len(x)-i]*.2
wavfile.write(sys.argv[3],sr,(np.tanh(x/np.abs(x).max()*1.4)*.8*32767).astype(np.int16))
