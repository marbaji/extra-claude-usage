"""wit.py MODEL PREFIX : another tool's free transcript of each clip, real and swapped; does it write one of the two readings in place?"""
import json,sys,os,time,tempfile,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'code');from extract import between,norm
model,pref=sys.argv[1:3];S=json.load(open('test2/key.json'))+json.load(open('test2/fakes.json'));Wh=json.load(open('test2/where.json'))
path=lambda f:{'886a':'audio/nl-886-008a.mp3','886b':'audio/nl-886-008b.mp3'}.get(f,f"audio/t428/{f[-1]}.mp3" if f.startswith('t428') else f'audio/trial/{f}.mp3')
def cut(f,a,b): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',path(f),'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
if model=='cohere':
    from mlx_audio.stt.utils import load_model
    from prep import prep
    m=load_model('mlx-community/cohere-transcribe-2.0-8bit');rec=lambda y:m.generate(prep(y,16000,'band')[0]).text
else:
    from parakeet_mlx import from_pretrained
    m=from_pretrained('mlx-community/parakeet-tdt-0.6b-v2')
    def rec(y): f=tempfile.mktemp('.wav');sf.write(f,y,16000);return m.transcribe(f).text
def says(txt,x):
    g=' '+between([u for u in x['pre'] if u!='GAP'],[u for u in x['post'] if u!='GAP'],norm(txt))+' ' if txt else ' '
    A,B=(x['official'],x['wh']) if 'wh' in x else (x['a'],x['b']);a,b=f' {A} ' in g,f' {B} ' in g
    return (None if a==b else 'A' if a else 'B'),g.strip()
I=[x for x in S if x['id'] in Wh and x['id'].startswith(pref)];R={};t=time.time()
for n,x in enumerate(I):
    w=Wh[x['id']];a0=max(0,w['t0']-8);y=cut(w['file'],a0,w['t1']+6);p,q=int((w['t0']-a0-.05)*16000),int((w['t1']-a0+.05)*16000)
    o=Wh[I[(n+7)%len(I)]['id']];z=y.copy();z[p:q]=np.resize(cut(o['file'],o['t0'],o['t0']+(q-p)/16000),q-p)
    R[x['id']]=dict(real=says(rec(y),x),swap=says(rec(z),x))
json.dump(R,open(f'out/wit-{model}-{pref}.json','w'),indent=1);print(model,pref,len(R),round(time.time()-t),'s')
