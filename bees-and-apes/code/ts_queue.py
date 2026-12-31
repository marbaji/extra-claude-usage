"""Two at a time. Step 2 for a run is built and started only when all of that run's step 1 answers are saved."""
import subprocess,time,os,json
W='twostep-2026-12-31/'; A=[('1','astra'),('1','claude-opus-5-6'),('2','astra')]; T0=time.time(); run=[]; P='python3'
def n(j): J=json.load(open(W+('batches1.json' if j[0]=='1' else f'batches2_{j[2]}_{j[3]}.json'))); return len(J[int(j[1])-1])
def done(j): f=W+f'out/{j[0]}_{j[1]}-{j[2]}-{j[3]}.txt'; return os.path.exists(f) and open(f).read().count('"clip"')>=n(j)
s1=lambda k,m:[('1',str(b),k,m) for b in range(1,6)]
def todo():
    L=[]
    for k,m in A:
        L+=[j for j in s1(k,m) if not done(j)]
        if all(map(done,s1(k,m))):
            if not os.path.exists(W+f'batches2_{k}_{m}.json'): subprocess.run([P,'ts_prep2.py',k,m],check=True)
            L+=[j for j in (('2',str(b),k,m) for b in range(1,len(json.load(open(W+f'batches2_{k}_{m}.json')))+1)) if not done(j)]
    return L
while True:
    run=[(j,p) for j,p in run if p.poll() is None]; left=588-(time.time()-T0); L=[j for j in todo() if j not in [r[0] for r in run]]
    while len(run)<2 and L and left>160: j=L.pop(0); run.append((j,subprocess.Popen(['./ts_run.sh',*j],env={**os.environ,'LIMIT':str(int(left-6))})))
    if not run: break
    time.sleep(1)
print('left at end',len(todo()))
