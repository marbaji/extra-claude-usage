import json,sys,subprocess,re,numpy as np,soundfile as sf;sys.path.insert(0,'code')
from scipy.signal import butter,sosfiltfilt
from mlx_audio.stt.utils import load_model
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from final2 import S,pick
Wh=json.load(open('test2/where.json'));al=load_model('mlx-community/Qwen3-ForcedAligner-0.6B-8bit')
E=json.load(open('test/empties.json'));P={'886a':'audio/nl-886-008a.mp3','886b':'audio/nl-886-008b.mp3'}
noise=[]
for v in list(E.values())[:12]:
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(v['t0']+.2),'-t',str(max(.6,v['t1']-v['t0']-.4)),'-i',P.get(v['file'],f"audio/trial/{v['file']}.mp3"),'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout;q=np.frombuffer(r,np.int16)/32768;noise.append(q/np.sqrt((q**2).mean()+1e-12))
I=[i for i in Wh if i[0]=='T' and pick(i,'real')];rng=np.random.default_rng(3);out=[];wh={}
sos=butter(4,[200,2600],'band',fs=16000,output='sos')
for i in I:
    for tag,k in(('W','wh'),('O','official')):
        x=S[i];pre=[w for w in x['pre'] if w!='GAP'];post=[w for w in x['post'] if w!='GAP'];txt=' '.join(pre+x[k].split()+post);f=f'synth/{tag}{i}'
        subprocess.run(['say','-v','Eddy (English (US))','-r','185','-o',f+'.aiff',txt],check=True);subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.aiff','-ac','1','-ar','16000',f+'.wav'],check=True);subprocess.run(['rm',f+'.aiff'])
        y,_=sf.read(f+'.wav');y=np.r_[np.zeros(8000),y,np.zeros(8000)].astype(np.float32);w=list(al.generate(y,text=txt,language='English'))
        a=w[len(pre)].start_time;b=w[len(pre)+len(x[k].split())-1].end_time
        n=np.concatenate([noise[j] for j in rng.permutation(len(noise))]);n=np.resize(n,len(y));z=sosfiltfilt(sos,y);z=z/np.sqrt((z**2).mean())*.05+n*.05/10**(8/20)
        sf.write(f+'.wav',z.astype(np.float32),16000);wid=tag+i;out.append({**x,'id':wid});wh[wid]=dict(file=wid,t0=max(0,a-.05),t1=b+.05)
json.dump(out,open('test2/synth.json','w'),indent=1);json.dump(wh,open('test2/where_synth.json','w'),indent=1);print(len(out),'clips')
