"""oe_pairs.py: make shuffled, unlabelled answer/meaning pairs for each judge. Run once all answers are in."""
import json,re,glob,random
W='openended-2026-12-31/'; K=json.load(open(W+'key.json')); M=json.load(open(W+'meanings.json')); r=random.Random(2026); P={'claude-opus-5-6':[],'astra':[]}
for f in sorted(glob.glob(W+'out/*.txt')):
    m=re.match(r'.*/(\d)-(open|covered|novideo)-(\d)-(astra|claude-opus-5-6)\.txt$',f)
    if not m: continue
    for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()):
        d=json.loads(l); k=K[d['clip']]
        if k['category']=='NONE': continue
        others=[K[n]['category'] for n in K if K[n]['category'] not in ('NONE',k['category'])]; w=[]
        while len(w)<2:
            c=r.choice(others)
            if c not in w: w.append(c)
        for c in [k['category']]+w: P['claude-opus-5-6' if m[4]=='astra' else 'astra'].append(dict(run=f'{m[4]}|{m[2]}|{m[3]}',clip=d['clip'],true=c==k['category'],cat=c,answer=d['asking']))
for j,p in P.items():
    r.shuffle(p); json.dump(p,open(W+f'pairs-judged-by-{j}.json','w'),indent=0)
    open(W+f'judge-prompt-{j}.txt','w').write(open(W+'match_rule.txt').read()+'\nPairs:\n'+'\n'.join(f'{i}. ANSWER: "{x["answer"]}" / PUBLISHED MEANING: {M[x["cat"]]}' for i,x in enumerate(p,1))+f'\n\nReply with one line per pair, all {len(p)} of them, in the form "number: match" or "number: no match", and nothing else.\n'); print(j,len(p))
