import subprocess,sys,time,os,json
B=json.load(open('openended-2026-12-31/batches.json')); W='openended-2026-12-31/out/'; T0=time.time(); need={'astra':int(sys.argv[1]),'claude-opus-5-6':int(sys.argv[2])}
J=[(b,c,k,'astra') for c,k in (('open',1),('open',2),('covered',1),('novideo',1)) for b in range(1,10)]; O=[(b,'open',1,'claude-opus-5-6') for b in range(1,10)]
for i,o in enumerate(O): J.insert(4*i+1,o)
def done(j): f=W+f'{j[0]}-{j[1]}-{j[2]}-{j[3]}.txt'; return os.path.exists(f) and open(f).read().count('"clip"')>=len(B[j[0]-1])
todo=[j for j in J if not done(j)]; run=[]; print('left',len(todo),flush=True)
while todo or run:
    run=[p for p in run if p.poll() is None]; left=588-(time.time()-T0)
    while len(run)<2:
        j=next((j for j in todo if (90 if j[1]=='novideo' else need[j[3]])<=left),None)
        if not j: break
        todo.remove(j); f=W+f'{j[0]}-{j[1]}-{j[2]}-{j[3]}'
        for x in('.txt','.log','.jsonl','.err'):
            if os.path.exists(f+x): os.rename(f+x,f+f'.noanswer{int(T0)}{x}')
        run.append(subprocess.Popen(['./oe_run.sh',*map(str,j)],env={**os.environ,'LIMIT':str(int(left-6))}))
    if not run: break
    time.sleep(1)
print('left at end',len(todo))
