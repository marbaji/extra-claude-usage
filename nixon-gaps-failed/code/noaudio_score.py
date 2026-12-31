import json,re,sys;sys.path.insert(0,'code');from score import *
m=json.load(open('out/noaudio/map.json'))
for f in('opus-1','opus-2','astra-1','astra-2'):
    t=open(f'out/noaudio/{f}.txt').read();a=json.loads(t[t.index('{'):t.rindex('}')+1]);a={m[k]:v for k,v in a.items()}
    print(f,{s:score(a,s) for s in('TEST','DEV')})
    if f=='opus-1': score(a,'TEST',True)
