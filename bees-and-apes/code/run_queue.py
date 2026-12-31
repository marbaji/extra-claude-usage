"""queue.py <jobs file>: at most two model runs at a time; starts a run only if it can finish inside this call. Skips finished ones."""
import subprocess,sys,time,os
T0=time.time(); need={'claude-fable-5-2':230,'astra':330,'claude-opus-5-6':480,'gemini-4-carbon-high':400,'gemini-4-neon-xhigh':400}
jobs=[l.split() for l in open(sys.argv[1]) if l.strip()]; run=[]
todo=[j for j in jobs if not (os.path.exists(f'{j[0]}/out/{j[1]}-{j[2]}-{j[3]}-{j[4]}.txt') and '"clip"' in open(f'{j[0]}/out/{j[1]}-{j[2]}-{j[3]}-{j[4]}.txt').read())]
print('left at start',len(todo),flush=True)
while todo or run:
    run=[p for p in run if p.poll() is None]; left=585-(time.time()-T0)
    while len(run)<2:
        k=next((j for j in todo if need[j[4]]<=left),None)
        if not k: break
        todo.remove(k); f=f'{k[0]}/out/{k[1]}-{k[2]}-{k[3]}-{k[4]}'
        for x in ('.txt','.jsonl','.err','.log'):   # keep any earlier unfinished attempt under a new name
            if os.path.exists(f+x): os.rename(f+x,f+f'.noanswer{int(T0)}{x}')
        run.append(subprocess.Popen(['./run4.sh',*k],env={**os.environ,'LIMIT':str(int(left-8)),'EFFORT':'high' if 'fable' in k[4] else 'max'}))
    if not run and not any(need[j[4]]<=left for j in todo): break
    time.sleep(1)
print('left at end',len(todo))
