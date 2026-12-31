import json,re,glob,collections as C
W='openended-2026-12-31/'; K=json.load(open(W+'key.json')); A={}
for f in glob.glob(W+'out/*.txt'):
    m=re.match(r'.*/(\d)-(open|covered|novideo)-(\d)-(astra|claude-opus-5-6)\.txt$',f)
    if m:
        for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()): d=json.loads(l); A[f'{m[4]}|{m[2]}|{m[3]}',d['clip']]=d
V={}
for j in ('claude-opus-5-6','astra'):
    p=json.load(open(W+f'pairs-judged-by-{j}.json')); t=dict((int(a),b.strip().lower()) for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(no match|match)',open(W+f'judge-answer-{j}.txt').read(),re.I)); assert len(t)==len(p),(j,len(t),len(p))
    for i,x in enumerate(p,1): V.setdefault((x['run'],x['clip']),[]).append((x['true'],t[i]=='match',x['cat']))
yes=lambda d: str(d['signal']).lower().startswith('y'); T={}
for run in sorted({r for r,_ in A}):
    ape=[n for n in K if K[n]['old'][0]!='e' and K[n]['category']!='NONE']; el=[n for n in K if K[n]['old'][0]=='e']; no=[n for n in K if K[n]['category']=='NONE']
    ok=lambda n: next(m for t,m,_ in V[run,n] if t); S=lambda L: (sum(ok(n) and yes(A[run,n]) for n in L),sum(ok(n) for n in L),len(L)); w=[m for n in ape for t,m,_ in V[run,n] if not t]; T[run]=dict(ape=S(ape),wrong=(sum(w),len(w)),elephants=S(el),silent=(sum(not yes(A[run,n]) for n in no if (run,n) in A),len(no)),recognised=[(K[n]['old'],A[run,n]['recognised'][:60]) for n in ape+el if str(A[run,n]['recognised']).lower() not in('no','none','')])
    print(run,'| apes strict',T[run]['ape'][0],'best guess',T[run]['ape'][1],'of 16 | wrong pairs',T[run]['wrong'],'| no-signal kept silent',T[run]['silent'],'| elephants strict/best',T[run]['elephants'][:2],'| recognised',T[run]['recognised'])
c,n=T['astra|covered|1']['ape'][1],T['astra|novideo|1']['ape'][1]
for r in ('astra|open|1','astra|open|2'):
    s=T[r]['ape'][0]; w=T[r]['wrong'][0]/T[r]['wrong'][1]*16; q=[s-c>=4 and s-n>=4,s-w>=4,s>5,T[r]['silent'][0]>=4]; print(r,'strict',s,'covered',c,'no video',n,'wrong-pair equivalent',round(w,1),'silent',T[r]['silent'],'| rules 1-4',q,'PASS' if all(q) else 'FAIL')
json.dump({'V':{'~'.join(k):v for k,v in V.items()},'A':{'~'.join(k):v for k,v in A.items()},'T':T},open(W+'scored.json','w'),indent=0)
