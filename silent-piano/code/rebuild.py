#!/usr/bin/env python3
"""python3 code/rebuild.py  ->  results.csv, numbers.md, figures/*.png, from raw/ alone. Needs numpy and matplotlib."""
import csv,json,random,warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings('ignore',message='loadtxt')
B=Path(__file__).resolve().parent.parent;RAW=B/'raw';rows=[];out=[]
say=lambda s='':(print(s),out.append(s))
def load(p):
    if not (RAW/p).exists() and (B/'ask-first'/Path(p).name).exists():p=B/'ask-first'/Path(p).name
    a=np.loadtxt(RAW/p,delimiter=',',skiprows=1,ndmin=2);return a.reshape(-1,2)
def hits(t,e,tol=.1):
    """right = same key, start within tol, one to one"""
    h=0
    for k in set(t[:,1]):
        a=np.sort(t[t[:,1]==k,0]);b=np.sort(e[e[:,1]==k,0]) if len(e) else [];i=j=0
        while i<len(a) and j<len(b):
            if abs(a[i]-b[j])<=tol+1e-6:h+=1;i+=1;j+=1
            elif a[i]<b[j]:i+=1
            else:j+=1
    return h
f1=lambda h,t,e:200*h/max(1,t+e)
def wilson(k,n,z=1.96):
    p=k/n;d=1+z*z/n;c=p+z*z/2/n;w=z*((p*(1-p)+z*z/4/n)/n)**.5;return 100*(c-w)/d,100*(c+w)/d
def guess(t,n=200):
    r=np.random.default_rng(0);v=[]
    for _ in range(n):e=t.copy();e[:,1]=r.choice(t[:,1],len(t));v.append(100*hits(t,e)/len(t))
    return float(np.mean(v))
say('# Numbers rebuilt from raw outputs');say()
P=('bach','schubert','mozart','chopin');EX={}
say('## 1. Known pianists: 4 held-out performances, 3 by pianists the reader never saw, 1 (Chopin) by one it trained on; one piano, one room')
HAVE=all((RAW/f'keys/heldout_{p}.csv').exists() or (B/'ask-first'/f'heldout_{p}.csv').exists() for p in P)
if not HAVE:say('- skipped: the four answer keys in ask-first/ are not here (they come from SKY-Piano, see README)')
for v in(('top','left','right') if HAVE else ()):
    H=[]
    for p in P:
        t,e=load(f'keys/heldout_{p}.csv'),load(f'readings/heldout_{p}_{v}.csv');h=hits(t,e);H.append((h,len(t),len(e)));g=guess(t)
        rows.append(dict(test='held-out performances',item=p,condition=v,right=h,true=len(t),read=len(e),score=round(f1(*H[-1]),1),simple_guess=round(g,1)))
    H=np.array(H);a,b,c=H.sum(0);R=random.Random(1);bs=[]
    for _ in range(4000):q=H[[R.randrange(4) for _ in P]].sum(0);bs.append(f1(*q))
    EX[v]=(f1(a,b,c),*np.percentile(bs,[2.5,97.5]),[f1(*x) for x in H]);say(f'- {v}: score {f1(a,b,c):.1f} (range {EX[v][1]:.0f} to {EX[v][2]:.0f} when whole performances are resampled; only 4, so rough); found {a} of {b} = {100*a/b:.1f}%, invented {c-a} of {c} = {100-100*a/c:.1f}%')
if HAVE:say(f'- simple guess, handed the true rhythm: {np.average([guess(load(f"keys/heldout_{p}.csv")) for p in P],weights=[len(load(f"keys/heldout_{p}.csv")) for p in P]):.1f}')
for l in open(RAW/'heldout_exam_log.txt'):
    if l.startswith(('LINE-UP','RESTING','POOLED film','POOLED mirror')):say('- copied from the exam log: '+l.strip())
say();say('## 2. Film shots against their own sound')
N=dict(film_v1='untaught, first film test',film_rubCD='taught on Rubinstein shots 3 and 4',film_rubCDx='control: taught with sound moved 7 s',film_detF='taught on Rubinstein and Detour 1',film_detG='taught on Rubinstein and Detour 2',pad_v1='untaught',film_padCh='taught on Paderewski shots 1 and 2',film_padChx='control: taught with sound moved 7 s',gim_v1='untaught')
WHO=dict(A='Rubinstein 1',B='Rubinstein 2',C='Rubinstein 3',D='Rubinstein 4',E='Rubinstein 5',F='Detour 1',G='Detour 2',**{f'P{i}':f'Paderewski {i}' for i in range(1,10)},Q1='Gimpel 1',Q2='Gimpel 2',Q3='Gimpel 3')
for d,n in N.items():
    J=json.load(open(RAW/f'lineup_{d}.json'));T=np.zeros(3)
    for r in J:
        s=r['shot'];e=load(f'readings/{d}_{s}.csv');t=load(f'keys/sound_{s}.csv');e[:,0]+=r['slip'];h=hits(t,e);T+=[h,len(t),len(e)]
        rows.append(dict(test='film line-up',item=WHO[s],condition=n,right=h,true=len(t),read=len(e),score=round(f1(h,len(t),len(e)),1),simple_guess=r['decoy_mid'],beats_decoys_pct=r['beats'],passed=r['beats']>=99))
    k=sum(r['beats']>=99 for r in J);say(f"- {', '.join(sorted({WHO[r['shot']].rsplit(' ',1)[0] for r in J}))} ({n}): {k} of {len(J)} shots beat at least 99% of 200 decoys; {int(T[0])} of {int(T[2])} named notes are in the sound = {100*T[0]/max(1,T[2]):.0f}%")
say();say('## 3. Naming the piece among 1,276 recordings')
C=list(csv.DictReader(open(RAW/'naming_costs.csv')));HR=[('Liszt' in r['composer'] and 'Hungarian Rhapsody No. 2' in r['title']) for r in C];PO=[('Chopin' in r['composer'] and 'Polonaise' in r['title'] and '53' in r['title']) for r in C];RK={}
col=lambda k:np.array([float(r[k]) for r in C])
def rank(c,ok):o=np.argsort(c);p=np.empty(len(c),int);p[o]=np.arange(1,len(c)+1);return int(min(p[np.array(ok)])),C[o[0]]
for w in('untaught','taught'):
    F=[]
    for i in range(1 if w=='untaught' else 3,10):
        k,f=rank(col(f'{w}_P{i}'),PO if i<3 else HR);F.append(k);rows.append(dict(test='name the piece (matcher)',item=f'Paderewski {i}',condition=w,rank=k,passed=k==1,first=f['composer']+': '+f['title']))
    RK[w]=F;k=sum(x==1 for x in F);lo,hi=wilson(k,len(F));say(f'- {w}: right piece first on {k} of {len(F)} shots, ranks {F} (95% range {lo:.0f} to {hi:.0f}% if shots were independent; they are not: one film, one pianist, two pieces)')
    for n,ss,ok in(('shots 1-2, Chopin op. 53',(1,2),PO),('shots 3-9, Liszt Hungarian Rhapsody No. 2',range(3,10),HR)):
        if w=='taught' and ss==(1,2):continue
        k,f=rank(np.mean([col(f'{w}_P{i}') for i in ss],0),ok);rows.append(dict(test='name the piece (matcher)',item='Paderewski '+n,condition=w+', pooled',rank=k,passed=k==1));say(f'  - pooled {n}: rank {k}')
Q=json.load(open(RAW/'naming_control.json'))
for n in('taught, shots 3-9','untaught, shots 1-2'):v=[q[0][0] for k,q in Q.items() if k.startswith(n+' moved')];say(f'- control, {n}, notes moved 1 to 6 keys either way: right piece first in {sum(x==1 for x in v)} of {len(v)}')
S=json.load(open(RAW/'second_route.json'));say(f"- second method, no shared code: first on {sum(S[f'P{i}'][0]==1 for i in range(1,10))} of 9 shots; pooled ranks {S['shots 1-2'][0]} and {S['shots 3-9'][0]}")
V=json.load(open(RAW/'review_fixes.json'));q=V['moved_keys_single_shots'];say(f"- copied: single untaught shots with keys moved: right piece first in {sum(x==1 for r in q for x in r)} of {sum(map(len,q))}")
def only(drop):
    k=[i for i,r in enumerate(C) if not (HR[i] and (('Horowitz' in r['composer']+r['title'])==drop))];o=[]
    for i in range(1,10):c=col(f'untaught_P{i}')[k];ok=[(PO if i<3 else HR)[j] for j in k];z=np.argsort(c);o.append(1+min(int(np.flatnonzero(z==j)[0]) for j,a in enumerate(ok) if a))
    return o
for n,dr in(('standard Liszt recording only',True),('Horowitz arrangement only',False)):z=only(dr);say(f'- library with {n}: ranks {z}, first on {sum(x==1 for x in z)} of 9')
m=np.mean([col(f'untaught_P{i}') for i in range(1,10)],0);z=np.argsort(m)[:5];say('- all nine shots averaged with no grouping, first five: '+'; '.join(f"{C[i]['composer'].split()[-1]}: {C[i]['title'][:34]}" for i in z))
for i in range(1,10):
    c=col(f'untaught_P{i}');ok=np.array(PO if i<3 else HR);say(f'  - shot {i}: match cost of right piece {c[ok].min():.3f}, best wrong piece {c[~ok].min():.3f}')
say('- copied, stricter decoys (same film only, similar number of notes), share beaten: '+', '.join(f"{WHO[k]} {v['beats']}%" for k,v in V['same_film_decoys'].items()))
for n,ks in(('Rubinstein','ABCDE'),('Detour','FG'),('Paderewski',[f'P{i}' for i in range(1,10)]),('Gimpel',['Q1','Q2','Q3'])):
    x=[r for r in rows if r['test']=='film line-up' and r['item'].startswith(n) and r['condition'].startswith('untaught')];h=sum(r['right'] for r in x);t=sum(r['read'] for r in x);c=sum(V['same_film_decoys'][k]['chance_hits'] for k in ks);say(f'- {n}, untaught: {h} of {t} named notes in the sound = {100*h/t:.0f}%; same reading shifted in time, best slip again (copied): {100*c/t:.0f}%')
E_=json.load(open(RAW/'needle.json'));say(f"- haystack (own film's sound hidden in the library): Gimpel {sum(x['hit'] for x in E_ if x['shot'][0]=='Q')} of 3, Paderewski {sum(x['hit'] for x in E_ if x['shot'][0]=='P')} of 9")
mf=RAW/'models'/'naming_scored.json'
if mf.exists():
    say();say('## 4. A general AI model names the piece, given no library and no note reader');M=json.load(open(mf))
    for m in M:rows.append(dict(test='name the piece (general model)',item=m['clip'],condition=m['model'],passed=m['right'],first=m['first']))
    r=[m for m in M if not m['trap']];t=[m for m in M if m['trap']];k=sum(m['right'] for m in r);lo,hi=wilson(k,len(r));say(f'- right piece first on {k} of {len(r)} real clips (95% range {lo:.0f} to {hi:.0f}% if clips were independent)')
    for g in sorted({m['group'] for m in r}):q=[m for m in r if m['group']==g];say(f"  - {g}: {sum(m['right'] for m in q)} of {len(q)}")
    k85=[m for m in M if m['sure'] and m['sure']>=85];say(f"- answers given at 85% or surer (cut-off chosen afterwards): {sum(m['right'] for m in k85 if not m['trap'])} of {sum(not m['trap'] for m in k85)} right on real clips")
    say(f"- traps (mirrored clips): named the original in {sum(not m['right'] for m in t)} of {len(t)}")
K=sorted({k for r in rows for k in r},key=['test','item','condition','right','true','read','score','simple_guess','beats_decoys_pct','rank','first','passed'].index)
with open(B/'results.csv','w') as f:w=csv.DictWriter(f,K);w.writeheader();w.writerows(rows)
(B/'numbers.md').write_text('\n'.join(out)+'\n')
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'font.family':'sans-serif'});a,g='#b8660b','#8a857b'
fig,x=plt.subplots(figsize=(7.5,4.2))
for i,(v,n) in enumerate((('top','from above'),('left','over left shoulder'),('right','over right shoulder')) if HAVE else ()):m,lo,hi,pp=EX[v];x.bar(i,m,.55,color=a);x.scatter([i]*4,pp,color='#222',zorder=3,s=22);x.text(i,3,f'{m:.0f}',ha='center',color='white',fontsize=16,weight='bold')
x.axhline(12.7,color=g,ls='--');x.set_xticks(range(3),['from above','over left shoulder','over right shoulder']);x.set_ylim(0,100);x.set_ylabel('note score');x.set_title('Held-out performances: the film-like angle costs little\n(dots: the four performances; dashed line: a guess handed the true rhythm)',loc='left',fontsize=12);fig.tight_layout();HAVE and fig.savefig(B/'figures/angle.png',dpi=160)
fig,x=plt.subplots(figsize=(7.5,4.2));y=RK['untaught'];x.bar(range(1,10),y,color=[a if v==1 else g for v in y]);[x.text(i+1,v+.3,str(v),ha='center') for i,v in enumerate(y)];x.set_ylim(0,15);x.set_xticks(range(1,10));x.set_xlabel('shot of his hands (1-2 Chopin, 3-9 Liszt)');x.set_ylabel('rank of the right piece');x.set_title('Sound off: where the right piece ranked among 1,276 recordings\n(reader never shown a film; 1 is a hit)',loc='left',fontsize=12);fig.tight_layout();fig.savefig(B/'figures/naming.png',dpi=160)
