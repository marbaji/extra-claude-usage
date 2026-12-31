"""Whisper log-probability of given words given a sound"""
import json,sys,random,re,numpy as np,soundfile as sf,mlx.core as mx,time
import mlx_whisper
from mlx_whisper.audio import log_mel_spectrogram,pad_or_trim,N_FRAMES
from mlx_whisper.load_models import load_model
from mlx_whisper.tokenizer import get_tokenizer
m=load_model('mlx-community/whisper-large-v3-mlx',mx.float16)
tk=get_tokenizer(m.is_multilingual,num_languages=m.num_languages,language='en',task='transcribe')
def enc(x): return m.embed_audio(pad_or_trim(log_mel_spectrogram(x.astype(np.float32),n_mels=m.dims.n_mels),N_FRAMES,axis=-2).astype(mx.float16)[None])
def lp(a,pre,cs,post):
    r=[]
    for c in cs:
        p=tk.encode(' '+pre);q=tk.encode(' '+c+' '+post);t=list(tk.sot_sequence)+[tk.no_timestamps]+p+q
        L=m.decoder(mx.array([t]),a)[0][0].astype(mx.float32);L=L-mx.logsumexp(L,-1,keepdims=True)
        i=mx.arange(len(t)-len(q)-1,len(t)-1);r.append(float(L[i,mx.array(q)].sum()))
    return np.array(r)
