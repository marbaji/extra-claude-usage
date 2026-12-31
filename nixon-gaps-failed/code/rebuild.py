"""python3 code/rebuild.py : the scores, results.csv and figures, from raw/ (see Files in paper.md for what is not rebuilt)"""
import json,re,random,collections,csv,os
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));J=lambda n:json.load(open(f'{B}/raw/{n}.json'))
STOP=set(re.search(r'STOP=set\("([^"]+)"',open(B+'/code/pairs.py').read()).group(1).split())
K={k['id']:k for k in J('key')};F=J('fills');G=J('no_sound_guesses')
norm=lambda s:[w for w in (x.lower().strip("'") for x in re.findall(r"[A-Za-z0-9'$]+",s.replace('’',"'"))) if w]
def st(w):
    for e in("'s",'ing','ed','s'):
        if w.endswith(e) and len(w)-len(e)>=3: return w[:-len(e)]
    return w
def hits(i,t):
    g=[st(w) for w in norm(t)];n=0
    for w in K[i]['content']:
        if st(w) in g: g.remove(st(w));n+=1
    return n
phrase=lambda t:len(norm(t))>=2 and any(w not in STOP for w in norm(t))
rows=[]
def one(name,ans,s):
    q=[i for i in K if K[i]['set']==s];h={i:hits(i,ans.get(i,'')) for i in q};n=sum(len(K[i]['content']) for i in q)
    e=[t for i,t in ans.items() if i.startswith(('E'+s,'R'+s))];rows.append(dict(set=s,method=name,right=sum(h.values()),of=n,share=round(sum(h.values())/n,3),invented=sum(map(phrase,e)) if e else '',empty_clips=len(e) or ''));return h
for s in('TEST','DEV'):
    for n,a in F.items():
        if any(i in K and K[i]['set']==s for i in a): one(n,a,s)
    for n,a in G.items(): one('no sound: '+n,a,s)
h=one('cohere-band',F['cohere-band'],'TEST');rows.pop();by=collections.defaultdict(list)
for i in h: by[K[i]['conversation']].append(i)
random.seed(3);b=[]
for _ in range(20000):
    s=[i for c in random.choices(list(by),k=len(by)) for i in by[c]];b.append(sum(h[i] for i in s)/sum(len(K[i]['content']) for i in s))
b.sort();print('scored method 5/46 range resampling conversations',round(b[500],3),round(b[19500],3))
csv.DictWriter(f:=open(B+'/results.csv','w',newline=''),rows[0].keys()).writeheader();w=csv.DictWriter(f,rows[0].keys());w.writerows(rows);f.close()
for r in rows:
    if r['set']=='TEST': print(r)
C={s:J('choice_'+s) for s in('DEV','TEST')};N={}
for s,q in C.items():
    N[s]={a+'_'+m:sum(x[f'{a}_{m}']==1 for x in q) for a in('real','swap','rev') for m in('all','guess','len')};N[s]['n']=len(q);print(s,N[s])
ink,mute,blue,grid='#0b0b0b','#52514e','#2a78d6','#e1e0d9'
plt.rcParams.update({'font.family':'Helvetica Neue','font.size':15,'text.color':ink})
fig,ax=plt.subplots(2,1,figsize=(10.8,12.4),facecolor='#fcfcfb',gridspec_kw=dict(height_ratios=[1.1,1],hspace=.62,left=.36,right=.95,top=.82,bottom=.085))
T={r['method']:r['right'] for r in rows if r['set']=='TEST'}
A=[('Cohere, best in practice',T['cohere-band']),('Whisper',T['whisper-raw']),('Google Carbon',T['gemini-clow']),('Google Neon',T['gemini-nlow']),('Parakeet',T['parakeet-raw']),('No sound: Claude guessing',5.5),('No sound: GPT guessing',4.5)]
def bars(a,d,mx,ttl,sub,fmt=str):
    a.set_facecolor('#fcfcfb');y=range(len(d))[::-1]
    a.barh(y,[v for _,v in d],height=.5,color=[blue if 'uess' not in n and 'chance' not in n.lower() else '#b5b3ab' for n,_ in d],zorder=3)
    for yy,(n,v) in zip(y,d): a.text(v+mx*.012,yy,fmt(v),va='center',fontsize=15)
    a.set_yticks(list(y),[n for n,_ in d]);a.set_xlim(0,mx);a.tick_params(length=0,colors=mute);a.grid(axis='x',color=grid,zorder=0)
    for s in a.spines.values(): s.set_visible(False)
    a.text(-.52,1.2,ttl,transform=a.transAxes,fontsize=19,weight='bold');a.text(-.52,1.075,sub,transform=a.transAxes,fontsize=14.5,color=mute)
bars(ax[0],A,46,'Writing down the lost words: no better than guessing','Official words recovered, out of 46, in 32 gaps with a known answer',lambda v:f'{v:g}')
ax[0].axvline(23,color=ink,lw=2,zorder=4);ax[0].text(23.6,3,'needed to pass: 23',fontsize=14.5,va='center')
t=N['TEST'];bars(ax[1],[('The real sound of the gap',t['real_all']),('Another gap’s sound swapped in',t['swap_all']),('The gap played backwards',t['rev_all']),('Pure chance',.9)],32,'Choosing from a list: the sound still knows something','Gaps, out of 32, where the sound ranks the official words first among about 35, mostly from other gaps',lambda v:f'{v:g}')
fig.text(.035,.945,'Can AI hear what Nixon’s typists could not?',fontsize=25,weight='bold')
fig.text(.035,.025,'White House tapes, 1972 and 1973, National Archives. Key: words printed in the later trial transcripts. Small pilot.',fontsize=12.5,color=mute)
fig.savefig(B+'/figures/result.png',dpi=130);print('figure written')
import numpy as np,wave
i='TEST-779-002-03';c=J('clips')[i];w=wave.open(B+'/raw/example_gap.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
a,z=c['g0']-3,c['g1']+3;y=x[int(a*sr):int(z*sr)]
fig=plt.figure(figsize=(10.8,8.2),facecolor='#fcfcfb');s=fig.add_axes([.05,.30,.90,.36]);v=fig.add_axes([.05,.665,.90,.10])
P,fr,t,_=s.specgram(y,NFFT=512,Fs=sr,noverlap=400,cmap='Blues',xextent=(a,z));P=10*np.log10(P+1e-12);s.images[0].set_clim(np.percentile(P,35),np.percentile(P,99.7));s.set_ylim(0,4000);s.set_yticks([]);s.set_xticks([])
v.plot(np.linspace(a,z,len(y)),y,color=blue,lw=.5);v.set_xlim(a,z);v.axis('off')
for q in(s,v): q.axvspan(c['g0'],c['g1'],fc='none',ec=ink,lw=2.5) if q is s else q.axvspan(c['g0'],c['g1'],color='#e1e0d9',alpha=.6,zorder=0)
for e in s.spines.values(): e.set_visible(False)
fig.text(.05,.915,'The one gap where it worked best',fontsize=25,weight='bold');fig.text(.05,.865,'Nixon, 15 September 1972. The box holds the lost words, and a few printed ones around them.',fontsize=15,color=mute)
def line(y,l,t): fig.text(.05,y,l,fontsize=14.5,color=mute);fig.text(.42,y,t,fontsize=16)
line(.235,'First official transcript','… (Unintelligible) say that publicly?');line(.185,'Later trial transcript','… Oh, he has never admitted that publicly?');line(.135,'Speech tool, sound only','“no he’s never admitted”')
fig.text(.05,.045,'Best of 32 gaps with a known answer. Over all 32 the tool got 5 of 46 words, the same as guessing without the sound.\nPicture: sound wave and spectrogram (0 to 4 kHz) of the National Archives recording.',fontsize=12.5,color=mute)
fig.savefig(B+'/figures/best_gap.png',dpi=130);print('second figure written')
