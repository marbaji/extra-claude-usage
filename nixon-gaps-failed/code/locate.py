import json,sys,re,difflib;sys.path.insert(0,'code')
from gaps import toks
from pairs import P
MAP={'741-002':['ex01'],'343-036':['ex03'],'779-002':['ex04'],'421-018':['ex13'],'422-033':['ex16'],'423-003':['ex17'],'886-008':['886a','886b']}
AUD={'886a':'audio/nl-886-008a.mp3','886b':'audio/nl-886-008b.mp3'}
def words(names,d='out/pk'):
    W=[]
    for n in names:
        for w,s,e in json.load(open(f'{d}/{n}.json')):
            for q in re.findall(r"[A-Za-z0-9'$]+",w.replace('’',"'")): W.append((q.lower().strip("'"),s,e,n))
    return W
def regions(d='out/pk'):
    K=json.load(open('test/key.json'));src={p[0]:p[1:] for p in P};out={}
    for conv in MAP:
        import os
        if not all(os.path.exists(f'{d}/{n}.json') for n in MAP[conv]): continue
        W=words(MAP[conv],d)
        for st,ix in(('TEST',0),('DEV',1)):
            its=[k for k in K if k['conv']==conv and k['set']==st]
            if not its: continue
            x=toks(f'transcripts/{src[conv][ix]}.txt');X=[t[0] for t in x]
            mp={}
            for a,b,n in difflib.SequenceMatcher(None,X,[w[0] for w in W],autojunk=False).get_matching_blocks():
                for q in range(n): mp[a+q]=b+q
            for k in its:
                i=round(k['frac']*len(X));n=max(1,len(k['gapside'].split()))
                L=next((j for j in range(i-1,max(0,i-40),-1) if j in mp and (j-1 in mp or j-2 in mp)),None)
                R=next((j for j in range(i+n,i+n+40) if j in mp and (j+1 in mp or j+2 in mp)),None)
                if L is None or R is None or mp[R]<=mp[L]: out[k['id']]=None;continue
                l,r=mp[L],mp[R]
                out[k['id']]=dict(file=W[l][3],t0=W[l][2],t1=W[r][1],samefile=W[l][3]==W[r][3],lskip=i-1-L,rskip=R-i-n,heard=' '.join(w[0] for w in W[l+1:r]),before=' '.join(X[L+1:i]),after=' '.join(X[i+n:R]),ctx=' '.join(w[0] for w in W[max(0,l-6):l+1])+' <> '+' '.join(w[0] for w in W[r:r+6]))
    return out
if __name__=='__main__':
    r=regions();json.dump(r,open('test/where.json','w'),indent=1)
    show=sys.argv[1] if len(sys.argv)>1 else 'DEV'
    K={k['id']:k for k in json.load(open('test/key.json'))}
    bad=[i for i,v in r.items() if not v or not v['samefile'] or v['t1']-v['t0']>15];print('located',len(r)-len(bad),'of',len(r),'needs a look:',bad)
    for i,v in r.items():
        if v and i.startswith(show): print(i,v['file'],round(v['t0'],1),round(v['t1'],1),'skip',v['lskip'],v['rskip'],'| printed before/after:',v['before'],'/',v['after'],'| heard:',v['heard'],'| KEY',K[i]['key'])
