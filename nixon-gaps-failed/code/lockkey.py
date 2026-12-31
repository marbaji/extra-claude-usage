import sys,json,difflib;sys.path.insert(0,'code')
from gaps import toks;from pairs import P,STOP
EXCL={('421-018','itself'):'misaligned speaker heading',('421-018','unintel'):'scanned word unintelligible split in two'}
out=[]
for n,a,b in P:
  if n.endswith('n') or n in('882-012','422-020','741-010','885-007','428-019'): continue
  A,B=toks(f'transcripts/{a}.txt'),toks(f'transcripts/{b}.txt')
  for lab,x,y,src in (('TEST',A,B,a),('DEV',B,A,b)):
    k=0
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[t[0] for t in x],['GAP_B' if t[0]=='GAP' else t[0] for t in y],autojunk=False).get_opcodes():
      Y=[t[0] for t in y[j1:j2]]
      if 'GAP' in [t[0] for t in x[i1:i2]] and j2>j1 and j2-j1<=15 and 'GAP' not in Y and any(w not in STOP for w in Y):
        if (n,Y[0]) in EXCL: continue
        k+=1; f=lambda L:' '.join('___' if t[0]=='GAP' else t[1] for t in L)
        out.append(dict(id=f'{lab}-{n}-{k:02d}',set=lab,conv=n,frac=i1/len(x),speaker=x[i1][2],gapside=f(x[i1:i2]),pre=[t[0] for t in x[max(0,i1-25):i1]],post=[t[0] for t in x[i2:i2+25]],pre_text=f(x[max(0,i1-60):i1]),post_text=f(x[i2:i2+60]),key=f(y[j1:j2]),content=[w for w in Y if w not in STOP]))
json.dump(out,open('test/key.json','w'),indent=1)
for s in('TEST','DEV'):
  q=[o for o in out if o['set']==s];print(s,len(q),'items',sum(len(o['content']) for o in q),'content words');print([(o['id'],o['content']) for o in q])
