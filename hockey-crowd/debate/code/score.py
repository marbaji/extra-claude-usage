"""Rebuilds debate/results.csv, debate/rescore.csv and debate/summary.json. Run: python code/score.py (needs numpy)"""
import json,csv,glob,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from debate import SEAT,saved,H
PIC,RINK=.97,.23;FT=3.28084;KEY={s:np.array([(float(t),v[0]) for t,v in k.items()]).T for s,k in json.load(open(H+'/key_new.json')).items()}
O={}
for r in csv.DictReader(open(H+'/../data/puck_marks.csv')):O.setdefault(r['clip'],[]).append((float(r['second']),float(r['metres_along_rink'])))
OLD={}
for c,P in O.items():
    o=[]
    for i,(t,x) in enumerate(P):
        o.append((t,x))
        if i+1<len(P) and P[i+1][0]-t==1:o.append((t+.5,(x+P[i+1][1])/2))
    OLD[c]=np.array(o).T
def at(pos,t):
    p=np.array([np.nan if v is None else v for v in pos],float);q=np.clip(np.asarray(t)+RINK-PIC,0,30);a=np.floor(q).astype(int);b=np.minimum(a+1,30);w=q-a;return np.where(w==0,p[a],p[a]*(1-w)+p[b]*w)
def miss(pos,K):
    t,x=K;e=np.abs(at(pos,t)-x);g=np.isfinite(e);return (float(e[g].mean()) if g.any() else None),int(g.sum()),len(t)
# ---- 1. saved answers and simple guesses on both keys
rs=[]
for f in sorted(glob.glob(H+'/../raw/*.json')):
    j=json.load(open(f))
    if j['clip'] in KEY:rs.append([j['clip'],j['block'],j['model'],j['run'],round(miss(j['position'],OLD[j['clip']])[0]*FT,1),round(miss(j['position'],KEY[j['clip']])[0]*FT,1)])
G=[]
for c in KEY:
    def row(n,f):G.append([c,'-',n,'']+[round(float(np.abs(f(K[0])-K[1]).mean())*FT,1) for K in(OLD[c],KEY[c])])
    row('always the middle',lambda t:0*t);row('development average, first marks',lambda t:0*t-19.8)
    b=[min(np.arange(-30,30.1,.5),key=lambda v:np.abs(v-K[1]).mean()) for K in(OLD[c],KEY[c])];G.append([c,'-',f'best fixed spot, hindsight ({b[0]:.1f} / {b[1]:.1f} m)','']+[round(float(np.abs(v-K[1]).mean())*FT,1) for v,K in zip(b,(OLD[c],KEY[c]))])
    M=[(float(r['second']),float(r['from_human_head_labels']),float(r['from_face_finder'])) for r in csv.DictReader(open(H+'/../data/measured_route.csv')) if r['clip']==c];M=np.array(M).T
    row('fixed rule, human head labels',lambda t:np.interp(t,M[0],M[1]));row('fixed rule, face finder',lambda t:np.interp(t,M[0],M[2]))
with open(H+'/rescore.csv','w',newline='') as h:w=csv.writer(h);w.writerow('clip,crowd_block,method,run,miss_first_key_ft,miss_new_key_ft'.split(','));w.writerows(G+rs)
S=[r for r in rs if r[0]=='046'];sm=dict(saved_046_runs=len(S),first_key_mean_ft=round(np.mean([r[4] for r in S]),1),new_key_mean_ft=round(np.mean([r[5] for r in S]),1),new_key_range_ft=[min(r[5] for r in S),max(r[5] for r in S)],guesses_046={r[2]:r[4:] for r in G if r[0]=='046'},key_seconds={c:len(KEY[c][0]) for c in KEY})
K=KEY['046'];t,x=K;m=lambda f:float(np.abs(np.array([f(v) for v in t])-x).mean())*FT
st=[m(lambda v,d=d:np.interp(v,[0,d,17],[x[0],0,26])) for d in range(1,17)];A6=[json.load(open(f)) for f in sorted(glob.glob(H+'/../raw/046-*.json'))]
sm['more_046_new_key_ft']=dict(always_right_goal=round(m(lambda v:26),1),made_up_story_mean=round(float(np.mean(st)),1),made_up_story_best=round(min(st),1),runs_beating_best_fixed_spot=sum(miss(j['position'],K)[0]*FT<min(r[5] for r in G if r[0]=='046' and 'best fixed' in r[2]) for j in A6),runs_beating_best_story=sum(miss(j['position'],K)[0]*FT<min(st) for j in A6),correct_half_percent=[round(100*float(np.mean(np.sign(at(j['position'],t))==np.sign(x)))) for j in A6],fixed_spot_correct_half_percent=round(100*float((x>0).mean())),key_leftmost_m=float(x.min()),seen_by_both=sum(1 for r in csv.DictReader(open(H+'/marks_all.csv')) if r['clip']=='046' and r['astra_basis']==r['opus_basis']=='puck seen'))
Z=(t>=7.5)&(t<=13);sm['more_046_new_key_ft']['ai_miss_during_swing']=round(float(np.mean([np.abs(at(j['position'],t)-x)[Z].mean() for j in A6]))*FT,1);sm['more_046_new_key_ft']['ai_miss_elsewhere']=round(float(np.mean([np.abs(at(j['position'],t)-x)[~Z].mean() for j in A6]))*FT,1)
# ---- 2. debate table
NOTE={('118','claude-opus-5-6'):True,('118','gpt-6.3-astra'):True,('046','claude-opus-5-6'):True,('046','gpt-6.3-astra'):True,('026','gemini-4-carbon-high'):True,('321','claude-fable-5-2'):True,('046','gemini-4-carbon-high'):True} # goals read from the notes of saved answers, as counted in the paper
def norm(v):return 'yes' if v in('yes',True) else "can't tell" if v=="can't tell" else 'no'
rows=[];R=lambda k,c,m:json.load(open(f'{H}/raw/{k}-{c}-{m}.json')) if os.path.exists(f'{H}/raw/{k}-{c}-{m}.json') else None
def add(cond,c,m,j,goal):
    q=miss(j['position'],KEY[c]) if c in KEY else (None,0,0);lv=sum(v is True for v in j['in_play']);rows.append([cond,c,m,goal,'' if q[0] is None else round(q[0]*FT,1),q[1],q[2],lv])
def merge(A):  # middle value; more than half of all readers for live and goal
    n=len(A);P=[[a['position'][s] for a,_ in A if a['position'][s] is not None] for s in range(31)]
    return dict(position=[float(np.median(p)) if p else None for p in P],in_play=[sum(a['in_play'][s] is True for a,_ in A)>n/2 for s in range(31)]),'yes' if sum(g=='yes' for _,g in A)>n/2 else 'no'
for c in('046','118','321','026'):
    sv=[(saved(c,m,r),'yes' if NOTE.get((c,m)) else 'no') for m,r,_ in SEAT[c]]
    for(m,r,d),(j,g) in zip(SEAT[c],sv):add('a alone' if d and m!='gemini-4-carbon-high' else 'a alone, silent reader',c,m,j,g)
    add('c vote of saved',c,'merge',*merge(sv))
    for k,n in(('look','b second look'),('r2','d1 argue'),('t2','d2 team')):
        A=[]
        for m in('claude-opus-5-6','gpt-6.3-astra'):
            j=R(k,c,m)
            if not j:continue
            g=norm(j['goal']) if k=='t2' else('yes' if j.get('goal_second') is not None else 'no');add(n,c,m,j,g);A.append((j,g))
        if A and k!='look':add(n+', merged',c,'merge',*merge(A))
with open(H+'/results.csv','w',newline='') as h:w=csv.writer(h);w.writerow('condition,clip,model,goal,miss_ft,seconds_covered,seconds_in_key,live_seconds_called'.split(','));w.writerows(rows)
NO=('118','321','026');T={}
for n in('a alone','b second look','d2 team'):
    q=[r for r in rows if r[0]==n];T[n]=dict(invented=sum(r[3]=='yes' for r in q if r[1] in NO),cant_tell=sum(r[3]=="can't tell" for r in q if r[1] in NO),chances=sum(r[1] in NO for r in q),real_goal=sum(r[3]=='yes' for r in q if r[1]=='046'),miss_046={r[2]:r[4:7] for r in q if r[1]=='046'})
for n in('c vote of saved','d2 team, merged'):q=[r for r in rows if r[0]==n];T[n]=dict(invented=sum(r[3]=='yes' for r in q if r[1] in NO),chances=3,real_goal=sum(r[3]=='yes' for r in q if r[1]=='046'),miss_046=[r[4:7] for r in q if r[1]=='046'])
C=[x for c in SEAT for x in json.load(open(f'{H}/raw/checked-{c}.json'))];sm['table']=T;sm['claims']=dict(made=len(C),confirmed=sum(x['mark']=='confirmed' for x in C),not_confirmed=sum(x['mark']=='not confirmed' for x in C),not_checkable=sum(x['mark']=='not checkable' for x in C),made_up=sum(x['made_up'] for x in C))
json.dump(sm,open(H+'/summary.json','w'),indent=1);print(json.dumps(sm,indent=1))
