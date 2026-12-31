"""Rebuilds results.csv, summary.json and figures/path.png from raw/ and data/. Run: python code/build.py  (needs numpy, matplotlib)"""
import csv,json,glob,os,numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Measured from the files: the picture labelled second k shows k+0.97 s; the rink still behind the mark for second k shows k+0.23 s.
PIC,RINK=.97,.23
M={}
for r in csv.DictReader(open(R+'/data/puck_marks.csv')): M.setdefault(r['clip'],[]).append((float(r['second']),float(r['metres_along_rink'])))
def halves(c):  # one mark a second, plus the midpoint wherever two marks are one second apart
    P=M[c];o=[]
    for i,(t,x) in enumerate(P):
        o.append((t,x))
        if i+1<len(P) and P[i+1][0]-t==1:o.append((t+.5,(x+P[i+1][1])/2))
    return np.array(o).T
dev=[np.array(M[c]).T for c in('118','321')];DEV=round(float(np.concatenate([d[1] for d in dev]).mean()),1)
per,ph=min(((p,f) for p in np.arange(8,61,2) for f in np.arange(0,2*np.pi,.2)),key=lambda q:sum(np.abs(20*np.sin(2*np.pi*t/q[0]+q[1])-x).sum() for t,x in dev))
rows=[]
def add(clip,block,who,run,f,live=''):
    if clip in M:
        t,x=halves(clip);q=np.array([f(v) for v in t]);rows.append([clip,block,who,run,round(float(np.abs(q-x).mean()),1),round(100*float(np.mean(np.sign(q)==np.sign(x)))),live])
    else:rows.append([clip,block,who,run,'','',live])
for c in('118','321','046'):
    for n,f in(('always the middle',lambda v:0),('development average',lambda v:DEV),('steady beat',lambda v:20*np.sin(2*np.pi*v/per+ph))):add(c,'-',n,'',f)
# added after seeing results, as the hardest simple guess: one fixed spot, chosen with hindsight for the scored clip
_t,_x=halves('046');_c=np.arange(-30,30.1,.5);BEST=float(_c[np.argmin([np.abs(v-_x).mean() for v in _c])]);add('046','-',f'best fixed spot with hindsight ({BEST} m)','',lambda v:BEST)
E={}
for r in csv.DictReader(open(R+'/data/measured_route.csv')):E.setdefault(r['clip'],[]).append([float(r[k]) for k in('second','from_human_head_labels','from_face_finder')])
for c in('118','321','046'):
    a=np.array(E[c]).T
    for k,n in((1,'fixed rule on human head labels'),(2,'fixed rule on face finder')):add(c,'B',n,'',lambda v:np.interp(v,a[0],a[k]))
A=[json.load(open(f)) for f in sorted(glob.glob(R+'/raw/*.json'))]
UN={}
for j in A:
    add(j['clip'],j['block'],j['model'],j['run'],lambda v:np.interp(v+RINK-PIC,range(31),j['position']),sum(map(bool,j['in_play'])))
    if j['clip'] in M:t,x=halves(j['clip']);UN[len(rows)-1]=round(float(np.abs(np.interp(t,range(31),j['position'])-x).mean()),1)
rows=[r+[UN.get(i,'')] for i,r in enumerate(rows)]
with open(R+'/results.csv','w',newline='') as h:
    w=csv.writer(h);w.writerow('clip,crowd_block,method,run,mean_miss_m,correct_half_percent,seconds_called_live_of_31,miss_before_timing_fix_m'.split(','));w.writerows(rows)
S=[r for r in rows if r[0]=='046' and r[3]!=''];last=[max(i for i,v in enumerate(j['in_play']) if v) for j in A if j['clip']=='046']
t,x=halves('046');q=lambda f:round(float(np.abs(np.array([f(v) for v in t])-x).mean()),1)
story=[q(lambda v,d=d:np.interp(v,[0,d,17],[20,0,26])) for d in range(1,17)]
real=np.array(M['046']).T;rm=[float(np.abs(np.interp(real[0]+RINK-PIC,range(31),j['position'])-real[1]).mean()) for j in A if j['clip']=='046']
s=dict(scored_runs=len(S),miss_mean_before_timing_fix=round(float(np.mean([r[7] for r in S])),1),always_right_goal=q(lambda v:26),made_up_story_mean=round(float(np.mean(story)),1),made_up_story_each_dip_second=story,real_marks_only_ai_mean=round(float(np.mean(rm)),1),real_marks_only_best_spot=round(float(np.abs(real[1]-BEST).mean()),1),runs_above_guess_on_correct_half=[r[5] for r in S],miss_min=min(r[4] for r in S),miss_max=max(r[4] for r in S),miss_mean=round(float(np.mean([r[4] for r in S])),1),best_fixed_spot_hindsight=[r[4] for r in rows if 'hindsight' in r[2]][0],leftmost_second_each_run=sorted(int(np.argmin(j['position'][:17])) for j in A if j['clip']=='046'),leftmost_metres_each_run=sorted(round(min(j['position'][:17])) for j in A if j['clip']=='046'),middle=[r[4] for r in rows if r[0]=='046' and r[2]=='always the middle'][0],last_live_second=sorted(set(last)),dead_clips={f"{j['clip']} {j['model']} run {j['run']}":sum(map(bool,j['in_play'])) for j in A if j['clip'] in('026','345')})
json.dump(s,open(R+'/summary.json','w'),indent=1);print(json.dumps(s,indent=1))
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8,4.5));SX=np.arange(18)+PIC-RINK;P=np.array([j['position'][:18] for j in A if j['clip']=='046'])
ax.fill_between(SX,P.min(0),P.max(0),color='orange',alpha=.25,label=f'all {len(P)} AI runs');ax.plot(SX,np.median(P,0),color='darkorange',lw=3,label='middle run')
KN=json.load(open(R+'/debate/key_new.json'))['046'];t=np.array([float(k) for k in KN]);x=np.array([v[0] for v in KN.values()])
for a,b,c,d in zip(t,t[1:],x,x[1:]):
    if b-a<=.51:ax.plot([a,b],[c,d],'k-',lw=2)
ax.plot(t,x,'ko',ms=5,label='puck, marked from the rink camera');ax.axhline(0,color='grey',ls=':',label='always the middle');ax.set(xlabel='second',ylabel='metres along the rink (right end = +30)',ylim=(-31,31),title='18 seconds of live play: the puck, and AI that saw only the fans');ax.legend(loc='lower left',fontsize=8);fig.tight_layout();fig.savefig(R+'/figures/path.png',dpi=160)
