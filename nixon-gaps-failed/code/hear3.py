"""hear3.py MODEL PREFIXES(comma) VARIANTS(comma): text only; the gap words are found afterwards by code/extract.py"""
import json,sys,os,time,tempfile,numpy as np,soundfile as sf
sys.path.insert(0,'code');from prep import prep
model=sys.argv[1];pre=tuple(sys.argv[2].split(','));C=json.load(open(os.environ.get('CLIPS','test/clips.json')))
if model=='whisper':
    import mlx_whisper
    rec=lambda x:' '.join(s['text'].strip() for s in mlx_whisper.transcribe(x,path_or_hf_repo='mlx-community/whisper-large-v3-mlx',language='en',condition_on_previous_text=False,temperature=0.0,no_speech_threshold=None,logprob_threshold=None)['segments'])
elif model=='parakeet':
    from parakeet_mlx import from_pretrained
    m=from_pretrained('mlx-community/parakeet-tdt-0.6b-v2')
    def rec(x): f=tempfile.mktemp('.wav');sf.write(f,x,16000);return m.transcribe(f).text
else:
    from mlx_audio.stt.utils import load_model
    m=load_model({'qwen':'mlx-community/Qwen3-ASR-1.7B-8bit','cohere':'mlx-community/cohere-transcribe-2.0-8bit'}[model]);kw={'language':'English'} if model=='qwen' else {}
    rec=lambda x:m.generate(x,**kw).text
for var in sys.argv[3].split(','):
    out=f'out/hear/{model}-{var}{os.environ.get("TAG","")}.json';R=json.load(open(out)) if os.path.exists(out) else {};t=time.time();n=0
    for i,c in C.items():
        if not i.startswith(pre) or i in R: continue
        x,sr=sf.read(c['wav'])
        v=var
        if v.startswith('short'): p=int(4.5*sr);x=x[max(0,int(c['g0']*sr)-p):int(c['g1']*sr)+p];v=v[5:] or 'raw'
        x,s=prep(x,sr,v);R[i]=dict(all=rec(x).strip());n+=1;json.dump(R,open(out,'w'),indent=1)
    print(model,var,'new',n,round(time.time()-t),'s',flush=True)
