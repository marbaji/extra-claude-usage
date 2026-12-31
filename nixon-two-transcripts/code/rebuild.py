"""python3 code/rebuild.py : recomputes the Whisper votes from scores, tallies all votes, and writes results.csv and the figure"""
import json,os,csv,random,collections,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=json.load(open(B+'/raw/disputes.json'))
def whisper(q):
    raw=q['A']-q['B'];net=raw-(q['sA']-q['sB'])
    if q['free']>max(q['A'],q['B']) or abs(raw)<2 or abs(net)<2 or raw*net<=0: return None
    return 'A' if raw>0 else 'B'
def pick(d,k):
    v=d['votes_real' if k=='real' else 'votes_wrong_sound'];w=whisper(d['scores'][k]);assert w==v['whisper'],d['id']
    v=[w,v['cohere'],v['parakeet']];a,b=v.count('A'),v.count('B');return (None if a==b else 'A' if a>b else 'B'),v
rows=[];N={}
for s in('PRACTICE','TEST'):
    P=[d for d in D if d['set']==s and d['placed']];q=[d for d in P if d['kind']=='dispute'];f=[d for d in P if d['kind']=='fake']
    c={d['id']:pick(d,'real')[0] for d in P}
    for d in P:
        d['c']=c[d['id']]
        vv=d['votes_wrong_sound'];x=[whisper(d['scores']['swap']),vv['cohere'],vv['parakeet']];a,b=x.count('A'),x.count('B');d['w']=None if a==b else 'A' if a>b else 'B'
        rows.append(dict(set=s,kind=d['kind'],id=d['id'],conversation=d['conversation'],reading_A=d['reading_A'],reading_B=d['reading_B'],choice=d['c'] or 'cannot tell',choice_wrong_sound=d['w'] or 'cannot tell',print_only_right=d['print_only_right']))
    y=[d for d in q if d['c']];ok=[d for d in y if d['c']=='A'];by=collections.defaultdict(list);[by[d['conversation']].append(d) for d in y];random.seed(4);b=[]
    for _ in range(20000):
        z=[d for g in random.choices(list(by),k=len(by)) for d in by[g]];b.append(sum(d['c']=='A' for d in z)/len(z))
    b.sort();N[s]=dict(all_disputes=sum(d['set']==s and d['kind']=='dispute' for d in D),placed=len(q),chosen=len(y),right=len(ok),range=(round(b[500],2),round(b[19500],2)),print_only=sum(d['print_only_right'] for d in y),fakes=len(f),fakes_chosen=sum(bool(d['c']) for d in f),wrong_sound_chosen=sum(bool(d['w']) for d in q))
    ln=lambda d:len(d['reading_A'])-len(d['reading_B'])
    N[s]['longer/equal/shorter']=[(sum(d['c']=='A' for d in z),len(z)) for z in([d for d in y if ln(d)>1],[d for d in y if abs(ln(d))<=1],[d for d in y if ln(d)<-1])]
    N[s]['by_conversation']={k:f"{sum(d['c']=='A' for d in v)}/{len(v)}" for k,v in by.items()}
    for m in('whisper','cohere','parakeet'): v=[d['votes_real'][m] for d in q];N[s][m]=(v.count('A'),v.count('B'))
    print(s,N[s])
w=csv.DictWriter(open(B+'/results.csv','w',newline=''),rows[0].keys());w.writeheader();w.writerows(rows)
U=json.load(open(B+'/raw/unsettled.json'));print('unsettled',len(U),'leaning',sum(bool(u['choice']) for u in U),'all three votes',sum(max(u['votes'])==3 for u in U))
CK={}
for n,v in json.load(open(B+'/raw/checks.json')).items():
    c=[]
    for x in v:
        z=[whisper(x['scores']),x['cohere'][0],x['parakeet'][0]];a,b=z.count('A'),z.count('B');c.append(None if a==b else 'A' if a>b else 'B')
    CK[n]=dict(places=len(c),chose_A=c.count('A'),chose_B=c.count('B'),cannot_tell=c.count(None));print(n,CK[n])
t=N['TEST'];H=CK['invented_readings_at_disputed_places'];ink,mute,blue,gray='#0b0b0b','#52514e','#2a78d6','#b5b3ab';plt.rcParams.update({'font.family':'Helvetica Neue','text.color':ink})
fig=plt.figure(figsize=(10.8,13.5),facecolor='#fcfcfb');T=lambda x,y,s,z,**k:fig.text(x,y,s,fontsize=z,**k)
T(.05,.945,'Two transcripts, one tape. Who heard it right?',27,weight='bold');T(.05,.905,'In 1974 the White House and the investigators typed the same Nixon tapes differently.\nI let AI listen to the disputed seconds and pick a side, or say it could not tell.',15.5,color=mute,va='top')
E=[('16 April 1973, Nixon','I don’t think it is gaining us anything by …','pissing on the Dean Report','dumping on the Dean Report','T346'),('16 April 1973, Nixon','If it’s no commitment, I’ve got a right to …','sit here','say here','T336'),('21 March 1973, Dean','He agrees. We’ve got some tough …','calls down the road','problems down the road','T049')]
y=.815
for h,l,a,b,i in E:
    d=[d for d in D if d['id']==i][0];n=sum(v=='A' for v in d['votes_real'].values());T(.05,y,h,13.5,color=mute);T(.05,y-.026,l,17)
    T(.07,y-.056,'Investigators',14.5,color=mute);T(.27,y-.056,a,17,weight='bold');T(.70,y-.056,f'{n} of 3 AI listeners',14.5)
    T(.07,y-.082,'White House',14.5,color=mute);T(.27,y-.082,b,17);T(.70,y-.082,f"{sum(v=='B' for v in d['votes_real'].values())} of 3",14.5,color=mute);y-=.128
ax=fig.add_axes([.40,.10,.52,.255],facecolor='#fcfcfb');R=[('With the tape',t['right']/t['chosen'],blue,f"{t['right']} of {t['chosen']}"),('Judging from print alone (GPT)',t['print_only']/t['chosen'],gray,f"{t['print_only']} of {t['chosen']}"),('Took a side when the sound\nwas swapped for another place',t['wrong_sound_chosen']/t['placed'],gray,f"{t['wrong_sound_chosen']} of {t['placed']}"),('Took a side when both\nreadings were invented',(H['chose_A']+H['chose_B'])/H['places'],gray,f"{H['chose_A']+H['chose_B']} of {H['places']}")]
ax.barh(range(4)[::-1],[r[1] for r in R],height=.5,color=[r[2] for r in R]);ax.set_xlim(0,1.18);ax.set_yticks(range(4)[::-1],[r[0] for r in R],fontsize=14.5);ax.set_xticks([]);ax.tick_params(length=0,colors=ink);[s.set_visible(False) for s in ax.spines.values()]
for k,r in zip(range(4)[::-1],R): ax.text(r[1]+.015,k,f'{r[1]:.0%}  ({r[3]})',va='center',fontsize=15)
T(.05,.392,'How often it sided with the investigators',18,weight='bold')
T(.05,.035,f"Disputes where both investigators’ versions agree; it answered {t['chosen']} of {t['placed']} it could find on tape and said “cannot tell” on the rest.\nThose two versions share a draft. Examples are chosen, not typical. Tapes: National Archives. A small pilot, not proof.",12.5,color=mute)
fig.savefig(B+'/figures/referee.png',dpi=130)
