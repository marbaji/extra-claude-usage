import json,re,glob,math,sys
K=json.load(open('test/key.json')); g=lambda a,b:(a-b+180)%360-180
for m in sorted({f.split('/')[-1].split('-',2)[2][:-4] for f in glob.glob('test/out/rec_*-*.txt')}):
    for r in '12':
        E=[]; 
        for n,k in K.items():
            try: d=json.loads(re.findall(r'\{"bearing".*\}',open(f'test/out/{n}-{r}-{m}.txt').read())[-1])
            except Exception: print(m,r,n,'no answer'); continue
            if k['answer'] is None: print(m,r,n,'SHUFFLED ->',d['subtitle'],d['bearing'],'confidence',d['confidence']); continue
            e=g(d['bearing'],k['answer']); E.append(e); print(m,r,n,'answer',d['bearing'],'truth',k['answer'],'error',e,'|',d['subtitle'],d['confidence'],'dances',d['dances_used'],'mirrored' if k['mirror'] else '')
        if E: print(f'== {m} run {r}: average error {sum(E)/len(E):.1f}, within 30: {sum(abs(e)<=30 for e in E)}/{len(E)}, typical miss {sorted(map(abs,E))[len(E)//2]}')
