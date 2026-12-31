import sys,json,re,difflib,collections;sys.path.insert(0,'code')
import disagree;_o=dict(disagree.C);import more;disagree.C.update(_o)
from sites import known,key,FILL
from disagree import C,toks;from pairs import STOP;from sites2 import syl,one
import os
PA=[(c,a,b,'trial version','earlier official version') for c,(a,b) in C.items() if b]
PA+=[('741-002','exhibit_01','wspf/741-002','trial version','earlier official version'),('343-036','exhibit_03','wspf/343-036','trial version','earlier official version'),('741-002','exhibit_01','miller/741-002a.clean','trial version','Miller Center')]
r=[];seen=set()
for c,a,b,na,nb in PA:
    if c in('ex19','x19'): continue
    t,w=[[q[0] for q in toks(f'transcripts/{f}.txt')] for f in(a,b)];ops=difflib.SequenceMatcher(None,t,w,autojunk=False).get_opcodes()
    for q in range(1,len(ops)-1):
        tag,i1,i2,j1,j2=ops[q];p,n=ops[q-1],ops[q+1]
        if tag!='replace' or p[2]-p[1]<2 or n[2]-n[1]<2: continue
        A,B=t[i1:i2],w[j1:j2];x,y=' '.join(A),' '.join(B)
        if not(len(A)<=6 and len(B)<=6 and abs(len(A)-len(B))<=1) or 'GAP' in A+B or not all(map(known,A+B)): continue
        if one.search(x) or one.search(y) or re.search(r'\d',x+y) or abs(syl(x)-syl(y))>1 or re.search(r'\b(president|dean|haldeman|ehrlichman|deleted|unintell\w*)\b',x+' '+y): continue
        s=difflib.SequenceMatcher(None,''.join(map(key,A)),''.join(map(key,B))).ratio()
        if s>.75 or (set(A)|set(B))<=FILL or not any(u not in STOP for u in A+B): continue
        k=(c,' '.join(t[i1-3:i1]),x,y)
        if k in seen: continue
        seen.add(k);r.append(dict(id=f'U{len(r):03d}',set='UNSETTLED',conv=c,i=i1,frac=i1/len(t),official=x,wh=y,nameA=na,nameB=nb,pre=t[max(0,i1-14):i1],post=t[i2:i2+6]))
json.dump(r,open('test2/unsettled_raw.json','w'),indent=1);print(len(r),collections.Counter(x['conv'] for x in r))
for x in r: print(x['id'],x['conv'],x['nameB'][:6],'|',' '.join(x['pre'][-9:]),'[[',x['official'],'//',x['wh'],']]',' '.join(x['post'][:6]))
