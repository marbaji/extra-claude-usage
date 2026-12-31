import json,re,math,os,csv,sys
import numpy as np
K=json.load(open('key.json')); g=lambda a,b:(a-b+180)%360-180
sys.path.insert(0,'.')
def ans(f):
    try: return json.loads(re.findall(r'\{"bearing".*\}',open(f).read())[-1])
    except Exception: return None
def pin(d,k):
    e=g(d['bearing'],k['answer']); e=-e if k['mirror'] else e; r=d['distance_m']/k['factor'] if d['pin']!='unknown' else 0
    b=90+e; x=r*math.sin(math.radians(b)); y=r*math.cos(math.radians(b)); return e,r,b,math.hypot(x-230,y)
rng=np.random.default_rng(1); base_b=np.abs(np.arange(100,1701)-230).mean(); base_a=np.hypot(230*np.cos(np.linspace(0,2*np.pi,3601)[:-1])-230,230*np.sin(np.linspace(0,2*np.pi,3601)[:-1])).mean()
print(f'baselines: random direction {base_a:.0f} m, random distance {base_b:.0f} m, the hive 230 m')
rows=[]
for m in ('astra','claude-opus-5-6'):
    for r in '12':
        E=[]
        for n,k in K.items():
            if k['stage']!='feeder': continue
            d=ans(f'out/{n}-{r}-{m}.txt')
            if not d: continue
            e,dist,b,miss=pin(d,k); t=d['mean_shaking_s']; r2=390*t; miss2=math.hypot(r2*math.sin(math.radians(b))-230,r2*math.cos(math.radians(b)))
            ok=math.isclose(d['distance_m'],k['told_k']*(t-.29),rel_tol=.08); E.append((miss,e,dist,t,miss2))
            rows.append(dict(test='feeder',piece=n,run=r,model=m,said_bearing=d['bearing'],true_bearing=k['answer'],degrees_off=round(e,1),field_bearing=round(b,1),said_m=d['distance_m'],told_k=k['told_k'],real_m=round(dist),range_low=round(d['distance_low']/k['factor']),range_high=round(d['distance_high']/k['factor']),shaking_s=t,runs=d['runs_used'],miss_m=round(miss),miss_m_authors_conversion=round(miss2),pin=d['pin'],confidence=d['confidence'],arithmetic_ok=ok))
            x=rows[-1]; print(m,r,n,{q:x[q] for q in ('degrees_off','real_m','range_low','range_high','shaking_s','runs','miss_m','miss_m_authors_conversion','pin','confidence','arithmetic_ok')})
        if E: a=np.array(E); print(f'== {m} run {r}: n {len(E)}, average miss {a[:,0].mean():.0f} m, nearer than the hive {(a[:,0]<230).sum()} of {len(E)}, average distance {a[:,2].mean():.0f} m, average time {a[:,3].mean():.2f} s, average degrees {a[:,1].mean():.1f}; with 390 m/s {a[:,4].mean():.0f} m')
R=[x for x in csv.DictReader(open('../database/database/runs-with-coordinates.csv')) if '2022-6-28' in x['file_path'] and x['start_x'] and x['angle'] and x['type']=='linear' and x['clearness']=='clear']
A=[]
for n,k in K.items():
    if k['stage']!='yard': continue
    t=[float(x['_run_time']) for x in R if k['video'] in x['file_path'] and k['start']*60<=int(x['start_frame'])<(k['start']+k['dur'])*60 and math.hypot((float(x['start_x'])+float(x['end_x']))/2-640,(float(x['start_y'])+float(x['end_y']))/2-360)<310]
    for m,r in (('astra','1'),('astra','2'),('claude-opus-5-6','1')):
        d=ans(f'out/{n}-{r}-{m}.txt')
        if not d: continue
        if k['answer'] is None: rows.append(dict(test='no dance marked',piece=n,run=r,model=m,said_bearing=d['bearing'],said_m=d['distance_m'],shaking_s=d['mean_shaking_s'],runs=d['runs_used'],pin=d['pin'],confidence=d['confidence'])); print('NO DANCE',m,r,n,d); continue
        e=g(d['bearing'],k['answer']); e=-e if k['mirror'] else e
        rows.append(dict(test='hand reading',piece=n,run=r,model=m,degrees_off=round(e,1),shaking_s=d['mean_shaking_s'],hand_median_s=round(float(np.median(t)),2),hand_mean_s=round(float(np.mean(t)),2),hand_runs=len(t),runs=d['runs_used'],pin=d['pin'],confidence=d['confidence'])); print({q:v for q,v in rows[-1].items() if q!='test'}); A.append((d['mean_shaking_s'],np.median(t),np.mean(t)))
if len(A)>3:
    a=np.array(A); rk=lambda v:np.argsort(np.argsort(v)); print(f'== second check n {len(a)}: rank correlation with hand median {np.corrcoef(rk(a[:,0]),rk(a[:,1]))[0,1]:.2f}, typical miss {np.median(abs(a[:,0]/a[:,1]-1))*100:.0f}% | with hand mean {np.corrcoef(rk(a[:,0]),rk(a[:,2]))[0,1]:.2f}, {np.median(abs(a[:,0]/a[:,2]-1))*100:.0f}%')
for f in sorted(os.listdir('out')):
    if f.startswith('rules_') and f.endswith('.txt'):
        d=ans('out/'+f); n,r,m=f[6:-4].split('-',2); 
        if d:
            k=K[n]; e,dist,b,miss=pin(d,k); rows.append(dict(test='rules only, no video',piece=n,run=r,model=m,degrees_off=round(e,1),said_m=d['distance_m'],told_k=k['told_k'],real_m=round(dist),shaking_s=d['mean_shaking_s'],miss_m=round(miss),pin=d['pin'],confidence=d['confidence'])); print('RULES ONLY',{q:v for q,v in rows[-1].items() if q!='test'})
cols=[]; [cols.append(c) for x in rows for c in x if c not in cols]
w=csv.DictWriter(open('results.csv','w'),cols); w.writeheader(); w.writerows(rows)
