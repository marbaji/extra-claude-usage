"""Take the words a method wrote between the printed words either side of a gap, by text alignment (rule.md), not by timing."""
import json,sys,difflib,functools;sys.path.insert(0,'code');from score import *
K={k['id']:k for k in json.load(open('test/key.json'))}
def anchors():
    from locate import words
    A={i:([w for w in k['pre'] if w!='gap'],[w for w in k['post'] if w!='gap']) for i,k in K.items()}
    A.update({'R'+i:v for i,v in list(A.items())})
    W={}
    for i,e in json.load(open('test/empties.json')).items():
        w=W.setdefault(e['file'],words([e['file']]));A[i]=([q[0] for q in w if q[2]<=e['t0']+.01][-25:],[q[0] for q in w if q[1]>=e['t1']-.01][:25])
    return A
@functools.lru_cache(None)
def sub(a,b): return 0 if st(a)==st(b) else 1.1-0.8*difflib.SequenceMatcher(None,a,b).ratio()
def between(pre,post,hyp):
    ref=pre+[None]+post;n,m=len(ref),len(hyp);INF=1e9
    D=[[INF]*(m+1) for _ in range(n+1)];B=[[None]*(m+1) for _ in range(n+1)]
    for j in range(m+1): D[0][j]=0.3*0
    for i in range(1,n+1):
        for j in range(m+1):
            r=ref[i-1]
            if r is None:
                best=(D[i-1][j],'s')
                if j and D[i][j-1]+.45<best[0]: best=(D[i][j-1]+.45,'g')
            else:
                best=(D[i-1][j]+.7,'d')
                if j:
                    c=D[i-1][j-1]+sub(r,hyp[j-1])
                    if c<=best[0]: best=(c,'m')
                    if D[i][j-1]+.7<best[0]: best=(D[i][j-1]+.7,'i')
            D[i][j],B[i][j]=best
    j=min(range(m+1),key=lambda q:D[n][q]);i=n;g=[]
    while i>0:
        b=B[i][j]
        if b=='g': g.append(hyp[j-1]);j-=1
        elif b in 'sd': i-=1
        elif b=='m': i-=1;j-=1
        else: j-=1
    return ' '.join(reversed(g))
_A=None
def gap(i,text):
    global _A
    if _A is None: _A=anchors()
    return between(*_A[i],norm(text)) if text else ''
if __name__=='__main__':
    # self-checks: one that must find the words, one that must find none
    assert between('we all went to the'.split(),'and then came home'.split(),'we all went to the big shop and then came home'.split())=='big shop'
    assert between('we all went to the'.split(),'and then came home'.split(),'we all went to the and then came home'.split())==''
    assert between('we all went to the'.split(),'and then came home'.split(),'we all want to a and then came home'.split())==''
    s=sys.argv[1]
    for f in sys.argv[2:]:
        r=json.load(open(f));a={i:gap(i,v['all']) for i,v in r.items()}
        e={i:t for i,t in a.items() if (i[0]=='E' and s in i) or i.startswith('R'+s)};inv=[i for i,t in e.items() if phrase(t)]
        print(f.split('/')[-1][:-5],'right',score({i:t for i,t in a.items() if i in K},s),f'invented {len(inv)}/{len(e)}')
