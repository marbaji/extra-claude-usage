import json,subprocess,sys,time,os
K=json.load(open('test/key.json')); m=sys.argv[1]; T0=time.time(); need=int(sys.argv[2]) if len(sys.argv)>2 else 300
done=lambda n,r: os.path.exists(f'test/out/{n}-{r}-{m}.txt') and 'bearing' in open(f'test/out/{n}-{r}-{m}.txt').read()
todo=[(n,r) for r in (1,2) for n in sorted(K) if not done(n,r)]; run=[]; print('left',len(todo),flush=True)
while todo or run:
    run=[p for p in run if p.poll() is None]; left=590-(time.time()-T0)
    while len(run)<2 and todo and left>need:
        n,r=todo.pop(0); run.append(subprocess.Popen(['./bee_run.sh','test',n,str(K[n]['told_sun']),str(K[n]['dur']),str(r),m],env={**os.environ,'LIMIT':str(int(left-6))}))
    if not run and left<=need: break
    time.sleep(1)
print('left at end',len(todo))
