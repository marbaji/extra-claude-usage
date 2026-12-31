import json,subprocess,sys,os
from locate_map import path
import numpy as np,soundfile as sf
PAD=11
w=json.load(open('test/where.json'));e=json.load(open('test/empties.json'));idx={}
def cut(f,a,b,o): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',path(f),'-ac','1','-ar','16000',o],check=True)
for i,v in {**w,**e}.items():
    if not v or not v.get('samefile',True) or v['t1']-v['t0']>15 or v['t1']-v['t0']<0.25: continue
    a=max(0,v['t0']-PAD);b=v['t1']+PAD;o=f'clips/{i}.wav';cut(v['file'],a,b,o)
    idx[i]=dict(wav=o,g0=v['t0']-a,g1=v['t1']-a)
    if i[0]!='E':
        x,sr=sf.read(o);p,q=int((v['t0']-a)*sr),int((v['t1']-a)*sr);y=x.copy();y[p:q]=x[p:q][::-1];sf.write(f'clips/R{i}.wav',y,sr);idx['R'+i]=dict(wav=f'clips/R{i}.wav',g0=v['t0']-a,g1=v['t1']-a)
json.dump(idx,open('test/clips.json','w'),indent=1);print(len(idx),'clips')
