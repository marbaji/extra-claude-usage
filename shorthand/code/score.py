"""score.py <case> <answer file>: match a reading against the hidden published words. Rule locked in the plan."""
import sys,re,json
STOP=set("a an the of to and in on at it is be was were been he she his her him i you we they them their this that these those for from by with as or but if not no so any all do does did has have had will would can could may might must shall should there here when what which who whom than then into upon up out my me our your its are am one".split())
def n(w): return re.sub(r"[^a-z0-9]","",w.lower())
def st(w):
    for s in('ings','ing','edly','ed','es','s','ly'):
        if w.endswith(s) and len(w)-len(s)>=3: return w[:-len(s)].rstrip('e')
    return w.rstrip('e') if len(w)>3 else w
STOP_LOCKED=set(STOP)
STOP|={st(w) for w in STOP}  # corrected 2026-12-31: the locked version compared stemmed words with an unstemmed list
def lcs(a,b):
    m=[[[] for _ in range(len(b)+1)] for _ in range(len(a)+1)]
    for i in range(len(a)):
        for j in range(len(b)):
            m[i+1][j+1]=m[i][j]+[(i,j)] if a[i][0] in b[j] else max(m[i][j+1],m[i+1][j],key=len)
    return m[-1][-1]
def truth(s): 
    s=re.sub(r'\(iciency\)','',s); s=re.sub(r'_+(ly)?',' ',s)
    return [tuple(st(n(x)) for x in w.split('/') if n(x)) for w in s.split() if n(w)]
def read(t):
    o={}
    for m in re.finditer(r'(?mi)^\W*LINE\s*0*(\d+)\W*:\s*(.*)$',t):
        o[int(m.group(1))]=[(st(n(w)),'!' in w) for w in m.group(2).split() if n(w)]
    return o
def score(T,R,shift=0):
    k=sorted(T); r=dict(a=0,at=0,c=0,ct=0,o=0,cert=0,certok=0,blind_cert=0)
    for i,q in enumerate(k):
        t=T[q]; g=R.get(k[(i+shift)%len(k)],[]); M=lcs(g,t); hit={x for x,_ in M}
        r['at']+=len(t); r['a']+=len(M); r['ct']+=sum(w[0] not in STOP for w in t); r['c']+=sum(t[j][0] not in STOP for _,j in M)
        r['o']+=len(g); r['cert']+=sum(c for _,c in g); r['certok']+=sum(g[x][1] for x in hit)
    return r
if __name__=='__main__':
    c,f=sys.argv[1:3]; m=json.load(open(f'cases/{c}.map.json')); K=json.load(open('key-chinnery.json' if c=='chinnery' else 'key-practice.json'))
    T={int(a):truth(K[b]) for a,b in m.items()}; R=read(open(f).read()); s=score(T,R); w=[score(T,R,i) for i in range(1,len(T))]
    p=lambda a,b:f'{100*a/b:.0f}%' if b else 'n/a'
    print(f"{c} {f.split('/')[-1]}: content {s['c']}/{s['ct']} {p(s['c'],s['ct'])} | all {p(s['a'],s['at'])} | precision {p(s['a'],s['o'])} of {s['o']} | certain right {s['certok']}/{s['cert']} {p(s['certok'],s['cert'])} | wrong-line baseline content {p(sum(x['c'] for x in w)/len(w),s['ct'])} all {p(sum(x['a'] for x in w)/len(w),s['at'])}")
