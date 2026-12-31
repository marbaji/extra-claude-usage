"""oe4.py pairs <set> | score : judging and table for the four-model dictionary test. Same pairing as oe_pairs.py. Judge: Astra (another company than all of these)."""
import json,re,glob,random,sys,os
W='openended-2026-12-31b/'; O='openended-2026-12-31/'; K=json.load(open(O+'key.json')); M=json.load(open(O+'meanings.json')); NAME={'open1':'1','open2':'2','carbon1':'1','carbon2':'2'}
def ans():
    A={}
    for f in sorted(glob.glob(W+'out/*.txt')):
        m=re.fullmatch(r'(open1|open2|carbon1|carbon2)_(\d)-(.+)\.txt',os.path.basename(f))
        if not m or 'notrun' in f: continue
        for l in open(f):
            l=l.strip().strip('`')
            if l.startswith('{') and '"clip"' in l:
                try: d=json.loads(l)
                except Exception: continue
                A.setdefault((m[3],NAME[m[1]]),{})[d['clip']]=d
    return A
A=ans()
if sys.argv[1]=='pairs':
    s=sys.argv[2]; r=random.Random(2027); p=[]
    for (m,k),a in sorted(A.items()):
        if (m[:6]=='gemini')!=(s=='carbon'): continue
        for n,d in sorted(a.items()):
            k0=K[n]
            if k0['category']=='NONE': continue
            others=[K[x]['category'] for x in K if K[x]['category'] not in('NONE',k0['category'])]; w=[]
            while len(w)<2:
                c=r.choice(others)
                if c not in w: w.append(c)
            p+=[dict(run=f'{m}|{k}',clip=n,true=c==k0['category'],cat=c,answer=d['asking']) for c in [k0['category']]+w]
    r.shuffle(p); json.dump(p,open(W+f'pairs-{s}.json','w'),indent=0)
    open(W+f'judge-prompt-{s}.txt','w').write(open(O+'match_rule.txt').read()+'\nPairs:\n'+'\n'.join(f'{i}. ANSWER: "{x["answer"]}" / PUBLISHED MEANING: {M[x["cat"]]}' for i,x in enumerate(p,1))+f'\n\nReply with one line per pair, all {len(p)} of them, in the form "number: match" or "number: no match", and nothing else.\n'); print(len(p),{k:len(v) for k,v in A.items()})
else:
    V={}
    for s in('claude','carbon'):
        if not os.path.exists(W+f'judge-answer-{s}.txt'): continue
        p=json.load(open(W+f'pairs-{s}.json')); t={int(a):b.lower()=='match' for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(no match|match)',open(W+f'judge-answer-{s}.txt').read(),re.I)}; assert len(t)==len(p),(len(t),len(p))
        for i,x in enumerate(p,1): V.setdefault((x['run'],x['clip']),[]).append((x['true'],t[i]))
    Z=json.load(open(O+'scored.json')); R={}
    for r in('astra|open|1','astra|open|2','claude-opus-5-6|open|1'):
        R[r.replace('|open','')]=({n:Z['A'][r+'~'+n] for n in K if r+'~'+n in Z['A']},{n:[tuple(x[:2]) for x in Z['V'][r+'~'+n]] for n in K if r+'~'+n in Z['V']})
    for (m,k),a in A.items(): R[f'{m}|{k}']=(a,{n:V[f'{m}|{k}',n] for n in a if (f'{m}|{k}',n) in V})
    old=lambda n:K[n]['old']; fair=[n for n in K if old(n)[0]=='c' and K[n]['category']!='NONE' and old(n) not in('clip_03','clip_10','clip_19')]; non=[n for n in K if K[n]['category']=='NONE']; yes=lambda d:str(d['signal']).lower().startswith('y'); T={}
    for r,(a,v) in sorted(R.items()):
        f=[n for n in fair if n in v]; ok=lambda n: next(b for t,b in v[n] if t); q=[n for n in non if n in a]
        if not f: continue
        T[r]=dict(right=sum(ok(n) and yes(a[n]) for n in f),of=len(f),words=sum(ok(n) for n in f),wrong=sum(b for n in f for t,b in v[n] if not t),wrong_of=2*len(f),silent=sum(not yes(a[n]) for n in q),silent_of=len(q),recognised=[(old(n),a[n]['recognised'][:70]) for n in f+q if str(a[n]['recognised']).lower().strip('.') not in('no','none','')]); print(r,T[r])
    for n in sorted(fair+non,key=old): print(old(n),K[n]['category'],{r.replace('claude-','')[:9]+r[-2:]:(('OK ' if n in v and next(b for t,b in v[n] if t) else '')+('' if yes(a[n]) else '(no signal) ')+a[n]['asking']) for r,(a,v) in sorted(R.items()) if n in a})
    json.dump(T,open(W+'scored.json','w'),indent=1)
