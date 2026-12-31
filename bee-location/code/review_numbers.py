"""Checks prompted by the independent review: exact cut boundaries, and an end-mark test whose window does not use either end mark's time."""
import sys,math,json,csv,numpy as np
sys.path.insert(0,'location-2026-12-31'); import feasibility as f
from scipy.signal import sosfiltfilt,butter
SUN=[140.3,141.1,142,143,143.9]
for R_ in (310,338):
    for k in ('e1','e2'):
        ms=[];ts=[]
        for p in range(5):
            L=118 if p==4 else 119; r=[q for q in f.R if p*7200<=q['s'] and q[k]<=(p*120+L)*60 and math.hypot(sum(q['x'])/2-640,sum(q['y'])/2-360)<R_]
            g=np.radians([q['ang'] for q in r]); a=math.degrees(math.atan2(np.sin(g).mean(),np.cos(g).mean()))+SUN[p]; t=np.mean([(q[k]-q['s'])/60 for q in r]); d=700*(t-.29); ts.append(t); ms.append(math.hypot(d*math.sin(math.radians(a))-230,d*math.cos(math.radians(a))))
        print('radius',R_,k,'pin miss',round(np.mean(ms)),'time',round(np.mean(ts),3))
F=[x for x in csv.DictReader(open('location-2026-12-31/results.csv')) if x['test']=='feeder']
for lab,T in (('fixed 0.60 s',.6),('fixed 0.62 s',.62)): print(lab,{m+r:round(np.mean([math.hypot(700*(T-.29)*math.sin(math.radians(float(x['field_bearing'])))-230,700*(T-.29)*math.cos(math.radians(float(x['field_bearing'])))) for x in F if x['model']==m and x['run']==r])) for m,r in (('astra','1'),('astra','2'),('claude-opus-5-6','1'))})
