import sys,json,difflib;sys.path.insert(0,'code')
import disagree;_o=dict(disagree.C);import more;disagree.C.update(_o)
from sites import *;from locate import words,MAP
M={**MAP,'ex18':['t428a','t428b','t428c','t428d'],**{f'x{n}':[f'ex{n}'] for n in range(20,27)}};S=json.load(open('test2/key.json'))+json.load(open('test2/fakes.json'));out={}
for c in {x['conv'] for x in S}:
    W=words(M[c]);t=T[c];mp={}
    for a,b,n in difflib.SequenceMatcher(None,t,[w[0] for w in W],autojunk=False).get_matching_blocks():
        for q in range(n): mp[a+q]=b+q
    for x in S:
        if x['conv']!=c: continue
        i=x['i'];n=len((x.get('official') or x['truth']).split())
        L=next((j for j in range(i-1,i-13,-1) if j in mp and (j-1 in mp or j-2 in mp or j+1 in mp)),None);R=next((j for j in range(i+n,i+n+12) if j in mp and (j+1 in mp or j+2 in mp or j-1 in mp)),None)
        if L is None or R is None or mp[R]<=mp[L]: continue
        l,r=W[mp[L]],W[mp[R]]
        if l[3]!=r[3] or r[1]-l[2]>7: continue
        a,b=l[2],r[1]
        if b-a<.4: m=(a+b)/2;a,b=m-.2,m+.2
        out[x['id']]=dict(file=l[3],t0=a,t1=b,lskip=i-1-L,rskip=R-i-n)
json.dump(out,open('test2/where.json','w'),indent=1)
for s in('T','D','FT','FD'): print(s,sum(x['id'].startswith(s) for x in S),'placed on tape',sum(k.startswith(s) for k in out))
