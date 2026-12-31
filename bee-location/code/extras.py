import csv,numpy as np,math,sys,os
sys.path.insert(0,'.'); R=[x for x in csv.DictReader(open('results.csv'))]; F=[x for x in R if x['test']=='feeder']
print('answers',len(F),'miss range',min(int(x['miss_m']) for x in F),max(int(x['miss_m']) for x in F),'degrees',min(abs(float(x['degrees_off'])) for x in F),max(abs(float(x['degrees_off'])) for x in F),'distance',min(int(x['real_m']) for x in F),max(int(x['real_m']) for x in F))
print('stated range holds 230 m:',sum(int(x['range_low'])<=230<=int(x['range_high']) for x in F))
rng=np.random.default_rng(2); ps=sorted({x['piece'] for x in F})
for m,r in (('astra','1'),('astra','2'),('claude-opus-5-6','1')):
    v={x['piece']:int(x['miss_m']) for x in F if x['model']==m and x['run']==r}; b=[np.mean([v[p] for p in rng.choice(ps,5)]) for _ in range(5000)]; print(m,r,'95% over pieces',np.percentile(b,[2.5,97.5]).round())
A=np.mean([[math.sin(math.radians(float(x['field_bearing'])))*int(x['real_m']),math.cos(math.radians(float(x['field_bearing'])))*int(x['real_m'])] for x in F],0); print('centre of all pins: miss',round(math.hypot(A[0]-230,A[1])),'m')
os.chdir('..'); sys.path.insert(0,'location-2026-12-31'); import feasibility as f
SUN=[140.3,141.1,142,143,143.9]; ms=[]
for p in range(5):
    r=[q for q in f.R if p*7200<=q['s']<(p+1)*7200 and math.hypot(sum(q['x'])/2-640,sum(q['y'])/2-360)<310]
    g=np.radians([q['ang'] for q in r]); a=math.degrees(math.atan2(np.sin(g).mean(),np.cos(g).mean()))+SUN[p]
    for nm,k in (('first',('e1')),('final',('e2'))):
        t=np.mean([(q[k]-q['s'])/60 for q in r]); d=700*(t-.29); ms.append((nm,math.hypot(d*math.sin(math.radians(a))-230,d*math.cos(math.radians(a))),t))
for nm in ('first','final'): print('scientists own readings,',nm,'end marks: average pin miss',round(np.mean([m[1] for m in ms if m[0]==nm])),'m, time',round(np.mean([m[2] for m in ms if m[0]==nm]),3))
Y=[x for x in csv.DictReader(open('location-2026-12-31/results.csv')) if x['test']=='hand reading']; print('yard: off by over 25%:',[(x['piece'],round(float(x['shaking_s'])/float(x['hand_median_s'])-1,2)) for x in Y if abs(float(x['shaking_s'])/float(x['hand_median_s'])-1)>.25],'constant guess of the overall median, typical miss',round(np.median([abs(np.median([float(q['hand_median_s']) for q in Y])/float(x['hand_median_s'])-1) for x in Y]),2),'max degrees',max(abs(float(x['degrees_off'])) for x in Y))
