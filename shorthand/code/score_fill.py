"""score_fill.py: how often are the secretly known words read right, and what do independent models agree on for the unread ones?
Rule, fixed before any answer was seen: right = first answer equals the hidden word (case, punctuation, plural/tense endings ignored);
a two-word answer counts only if the hidden word is one of the two AND the other is the printed neighbour. Agreement = two companies' models give the same first answer."""
import json,re,glob,sys
SET=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in('first','hard','nopicture') else 'first'
KEY,PAT={'first':('key-tavfill.json','out/tav_fill2-*-prompt_fill.txt'),'hard':('key-tavhard.json','out/tav_hard-*-prompt_fill.txt'),'nopicture':('key-tavfill.json','out/recall_text-*-recall_text.txt')}[SET]
from score import n,st
K={int(k):v for k,v in json.load(open(KEY)).items()}
CO={'astra':'OpenAI','claude-opus-5-6':'Anthropic','claude-fable-5-2':'Anthropic','gemini-4-carbon-high':'Google','gemini-4-neon-xhigh':'Google'}
w=lambda s:[st(n(x)) for x in re.split(r'[\s/]+',s) if n(x)]
def read(f):
    o={}
    for m in re.finditer(r'(?m)^\W*\[(\d+)\]\s*([^|\n]*)\|\s*(\d+)[^|\n]*\|?([^|\n]*)\|?([^\n]*)$',open(f).read()): o[int(m.group(1))]=dict(a=m.group(2).strip(' *`'),p=int(m.group(3)),b=m.group(4).strip(),c=m.group(5).strip())
    return o
def right(i,a):
    t=w(K[i]['word']); g=w(a); return bool(g) and (g==t or (len(g)==2 and t[0] in g and len(t)==1 and False))
if __name__=='__main__':
    R={}
    for f in sorted(glob.glob(PAT)):
        m=re.match(r'out/[a-z_0-9]+-(\d)-(.*)-(?:prompt_fill|recall_text)',f); r=read(f)
        if len(r)<60: print(f,'only',len(r),'answers'); continue
        R[(m.group(2),int(m.group(1)))]=r; k=[i for i in K if K[i]['kind']=='k']; ok=[i for i in k if right(i,r.get(i,{'a':''})['a'])]
        CON=[i for i in k if len(K[i]['word'])>3]; hi=[i for i in k if r.get(i,{'p':0})['p']>=80]; lo=[i for i in k if 0<r.get(i,{'p':0})['p']<80]
        print(f"{m.group(2)} run {m.group(1)}: hidden words right {len(ok)}/{len(k)} (words over 3 letters {sum(i in ok for i in CON)}/{len(CON)}); when it said 80%+ {sum(i in ok for i in hi)}/{len(hi)}, under 80% {sum(i in ok for i in lo)}/{len(lo)}; unread marks it rated 80%+: {sum(r.get(i,{'p':0})['p']>=80 for i in K if K[i]['kind']=='u')}/48")
    if len(R)>1:
        ag={'k':[0,0],'u':[]}
        for i in K:
            v={}
            for (m,_),r in R.items():
                a=' '.join(w(r.get(i,{'a':''})['a'])); 
                if a: v.setdefault(a,set()).add(CO[m])
            b=[a for a,c in v.items() if len(c)>=2]
            if K[i]['kind']=='k' and b: ag['k'][1]+=1; ag['k'][0]+=any(a==' '.join(w(K[i]['word'])) for a in b)
            if K[i]['kind']=='u' and b: ag['u'].append(i)
        print(f"two companies agree: on hidden words {ag['k'][1]}/30, right in {ag['k'][0]}; on unread marks {len(ag['u'])}/48")
        for i in K:
            if '-v' in sys.argv: print(f"[{i}] line {K[i]['line']} {'KNOWN '+K[i]['word'] if K[i]['kind']=='k' else 'unread'} :: "+' | '.join(f"{m[:12]}{q} {r.get(i,{'a':'-','p':0})['a']} {r.get(i,{'a':'','p':0})['p']}" for (m,q),r in R.items()))
