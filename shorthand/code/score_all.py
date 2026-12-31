#!/usr/bin/env python3
"""Step 1. Raw answers + answer keys -> data/line_counts.csv (one row per line and run). Needs private/, which is not for publication (see README)."""
import os,sys,json,csv,re,glob
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(H); sys.path.insert(0,'code'); sys.argv=sys.argv[:1]
from score import truth,read,lcs,STOP,STOP_LOCKED,n,st
from score_lion import lev,read as readl
J=lambda f:json.load(open('private/keys/'+f)); R=[]
def add(test,model,run,line,**k): R.append(dict(test=test,model=model,run=run,line=line,**k))
KEY={'2026-12-30-scored1':'key-practice.json','chinnery':'key-chinnery.json','bentley':'key-bentley.json','tav_blind2':'key-tavistock.json',**{f'r2{x}':'key-round2.json' for x in 'abcde'}}
for c,k in KEY.items():
    K=J(k); T={int(a):truth(K[b].replace('_',' ')) for a,b in J(c+'.map.json').items()}; q=sorted(T)
    for f in sorted(glob.glob(f'raw/{c}-[0-9]-*.txt')):
        m=re.match(rf'raw/{re.escape(c)}-(\d)-(.+)\.txt',f); A=read(open(f).read())
        for i,l in enumerate(q):
            t=T[l]; g=A.get(l,[]); M=lcs(g,t); h={x for x,_ in M}; w=sum(sum(t[j][0] not in STOP for _,j in lcs(A.get(q[(i+s)%len(q)],[]),t)) for s in range(1,len(q)))/(len(q)-1)
            add(c,m[2],m[1],l,content=sum(x[0] not in STOP for x in t),content_right=sum(t[j][0] not in STOP for _,j in M),locked_content=sum(x[0] not in STOP_LOCKED for x in t),locked_right=sum(t[j][0] not in STOP_LOCKED for _,j in M),words_given=len(g),words=len(t),words_right=len(M),certain=sum(x for _,x in g),certain_right=sum(g[x][1] for x in h),wrong_line_right=round(w,4))
for f in sorted(glob.glob('raw/nothing2-*.txt')):
    m=re.match(r'raw/nothing2-(\d)-(.+)\.txt',f); A=read(open(f).read())
    for l in range(1,13): add('nothing2',m[2],m[1],l,words_offered=len(A.get(l,[])),certain=sum(x for _,x in A.get(l,[])))
K=J('key-lion3.json')
for f in sorted(glob.glob('private/raw_lindgren/lion_*.txt')+glob.glob('private/raw_lindgren/recall0_*.txt')):
    m=re.match(r'private/raw_lindgren/((?:lion|recall0)_[a-z]+\d*)-(\d)-(.+)-prompt_[a-z0-9]+\.txt',f)
    if not m: continue
    A=readl(open(f).read())
    for a,b in J(m[1].replace('recall0_','lion_')+'.map.json').items(): t=K[b].split(); g=A.get(int(a),[]); add(m[1],m[3],m[2],int(a),words=len(t),word_edits=lev(t,g),chars=len(' '.join(t)),char_edits=lev(' '.join(t),' '.join(g)))
W=lambda s:[st(n(x)) for x in re.split(r'[\s/]+',s) if n(x)]
for cond,k,pat in (('times_picture','key-tavfill.json','raw/tav_fill2-*-prompt_fill.txt'),('times_hard','key-tavhard.json','raw/tav_hard-*-prompt_fill.txt'),('times_nopicture','key-tavfill.json','raw/recall_text-*-recall_text.txt')):
    K=J(k)
    for f in sorted(glob.glob(pat)):
        m=re.match(r'raw/[a-z_0-9]+-(\d)-(.+)-(?:prompt_fill|recall_text)\.txt',f); r={int(x[1]):(x[2].strip(' *`'),int(x[3])) for x in re.finditer(r'(?m)^\W*\[(\d+)\]\s*([^|\n]*)\|\s*(\d+)',open(f).read())}; u=0
        for i,v in K.items():
            a,p=r.get(int(i),('',0)); u+=v['kind']=='u'
            add(cond,m[2],m[1],int(i),kind={'k':'hidden known word','u':f'unread mark {u}'}[v['kind']],right=int(W(a)==W(v['word'])) if v['kind']=='k' else '',answer=' '.join(W(a)),probability=p)
F=['test','model','run','line','kind','content','content_right','locked_content','locked_right','words_given','words','words_right','certain','certain_right','wrong_line_right','words_offered','word_edits','chars','char_edits','right','answer','probability']
with open('data/line_counts.csv','w',newline='') as h: w=csv.DictWriter(h,F); w.writeheader(); w.writerows(R)
print(len(R),'rows')
