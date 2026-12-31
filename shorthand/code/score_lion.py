"""Word error rate as in Heil and Nauwerck's paper: (substitutions + deletions + insertions) / words in the reference. '_' is not a word, so a skipped mark is a deletion."""
import sys,re,json,random
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def read(t):
    o={}
    for m in re.finditer(r'(?mi)^\W*LINE\s*0*(\d+)\W*:[ \t]*(.*)$',t): o[int(m.group(1))]=[w for w in re.sub(r'([.,!?:;"-])',r' \1 ',m.group(2).lower().replace('*','')).split() if w!='_']
    return o
def run(c,f):
    m=json.load(open(f'cases/{c}.map.json')); K=json.load(open('key-lion.json')); R=read(open(f).read()); L=[]
    for a,b in m.items(): t=K[b].split(); g=R.get(int(a),[]); T=' '.join(t); G=' '.join(g); L.append((lev(t,g),len(t),lev(T,G),len(T)))
    return L
def rate(L,i=0): return sum(x[i] for x in L)/sum(x[i+1] for x in L)
def ci(L,n=4000):
    r=random.Random(1); v=sorted(rate([L[r.randrange(len(L))] for _ in L]) for _ in range(n)); return v[int(.025*n)],v[int(.975*n)]
if __name__=='__main__':
    for f in sys.argv[2:]:
        L=run(sys.argv[1],f); a,b=ci(L); print(f"{sys.argv[1]} {f.split('/')[-1]}: word error {rate(L):.1%} (95% {a:.0%} to {b:.0%}), character error {rate(L,2):.1%}, {sum(x[1] for x in L)} words; network trained on 1,224 lines, whole list: {'51.9%' if 'lh' in sys.argv[1] else '65.2%'}")
