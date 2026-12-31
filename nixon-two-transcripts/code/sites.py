import sys,json,difflib,re;sys.path.insert(0,'code')
from disagree import *
FILL=set("uh um ah oh well yeah yes no now so and but the a that this i you he she it we they to of in on at is was".split())
voc=set(w.strip().lower() for w in open('/usr/share/dict/words'));T={}
for c,(a,b) in C.items():
    T[c]=[t[0] for t in toks(f'transcripts/{a}.txt')]
import collections
cnt=collections.Counter(w for t in T.values() for w in t);known=lambda w:w.isdigit() or cnt[w]>=2 or w in voc or re.sub(r"('s|s|ed|ing|n't|'ll|'re|'ve|'d|d)$",'',w) in voc
key=lambda w:re.sub(r"[^a-z0-9]",'',w)
def sites():
    out=[]
    for c,(a,b) in C.items():
        t=T[c];r=region(t);w=wh[r[0]:r[1]];two=None
        if b: two=[x[0] for x in toks(f'transcripts/{b}.txt')];tj=' '.join(two)
        ops=difflib.SequenceMatcher(None,t,w,autojunk=False).get_opcodes()
        for q in range(1,len(ops)-1):
            tag,i1,i2,j1,j2=ops[q]
            if tag!='replace': continue
            A,B=t[i1:i2],w[j1:j2];p,n=ops[q-1],ops[q+1]
            if p[0]!='equal' or n[0]!='equal' or p[2]-p[1]<2 or n[2]-n[1]<2: continue
            if not(1<=len(A)<=6 and 1<=len(B)<=6 and abs(len(A)-len(B))<=1): continue
            if {'GAP','EXPDEL'}&set(A+B) or not all(map(known,A+B)): continue
            sa,sb=''.join(map(key,A)),''.join(map(key,B))
            if sa==sb or (set(A)|set(B))<=FILL: continue
            sim=difflib.SequenceMatcher(None,sa,sb).ratio()
            if sim>.8: continue
            if not any(x not in STOP for x in A) or not any(x not in STOP for x in B): continue
            pre,post=t[max(0,i1-14):i1],t[i2:i2+6]
            ag=None
            if two is not None: ag=' '.join(t[i1-2:i2+2]) in tj
            out.append(dict(conv=c,i=i1,frac=i1/len(t),official=' '.join(A),wh=' '.join(B),pre=pre,post=post,both_official=ag,sim=round(sim,2)))
    return out
if __name__=='__main__':
    s=sites();print(len(s),collections.Counter(x['conv'] for x in s));print('printed the same in both official versions',sum(x['both_official'] is True for x in s),'differs',sum(x['both_official'] is False for x in s),'only one version',sum(x['both_official'] is None for x in s))
    json.dump(s,open('out/sites.json','w'),indent=1)
    import random;random.seed(2)
    for x in random.sample(s,min(60,len(s))): print(x['conv'],x['both_official'],'|',' '.join(x['pre'][-6:]),'[[',x['official'],'//',x['wh'],']]',' '.join(x['post'][:5]))
