"""rebuild_apes.py: recompute every ape number in the paper from raw/ on the 12 clean clips (and on 13, before clip 15 was dropped). Standard library only.
Run from the bundle folder: python3 code/rebuild_apes.py
Writes results_dictionary.csv, results_two_numbers.csv, results_all_models.csv, results_team.csv, numbers_apes.json."""
import json,re,glob,os,csv
NOT_SHOWN={'clip_03','clip_10','clip_19'}   # our cuts never showed the gesture the scientists marked
J=lambda p: json.load(open(p)); norm=lambda s: re.sub(r'\s+',' ',str(s)).strip().lower().strip('."\'')
def answers(d,pat):
    A={}
    for f in sorted(glob.glob(f'raw/{d}/*.txt')):
        m=re.fullmatch(pat,os.path.basename(f))
        if m:
            for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()): x=json.loads(l); A.setdefault(m.groups(),{})[x['clip']]=x
    return A
def verdicts(d):
    V={}
    for j in ('claude-opus-5-6','astra'):
        p=J(f'raw/{d}/pairs-judged-by-{j}.json'); t={int(a):b.lower()=='match' for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(no match|match)',open(f'raw/{d}/judge-answer-{j}.txt').read(),re.I)}
        assert len(t)==len(p),(d,j,len(t),len(p))
        for i,x in enumerate(p,1): V.setdefault((x['run'],x['clip']),[]).append((x['true'],t[i]))
    return V
LEAK='clip_15'   # its last two frames show the food already in the air
yes=lambda x: str(x['signal']).lower().startswith('y'); N={}
# 1. full dictionary, own words
K=J('raw/dictionary_test/key.json'); A=answers('dictionary_test',r'\d-(open|covered|novideo)-(\d)-(astra|claude-opus-5-6)\.txt'); V=verdicts('dictionary_test')
ape=sorted((n for n in K if K[n]['old'].startswith('clip') and K[n]['category']!='NONE'),key=lambda n:K[n]['old']); fair=[n for n in ape if K[n]['old'] not in NOT_SHOWN]; clean=[n for n in fair if K[n]['old']!=LEAK]; none=[n for n in K if K[n]['category']=='NONE']; el=[n for n in K if K[n]['old'][0]=='e']; assert (len(ape),len(fair),len(none),len(el))==(16,13,5,4)
rows=[]
for (c,k,m),a in sorted(A.items()):
    run=f'{m}|{c}|{k}'; ok=lambda n: next(v for t,v in V[run,n] if t); st=lambda n: ok(n) and yes(a[n]); wr=[v for n in fair for t,v in V[run,n] if not t]
    N[run]=dict(right_of_12=sum(map(st,clean)),right_of_13=sum(map(st,fair)),right_words_whatever_it_said_about_a_signal=sum(map(ok,fair)),right_of_the_original_16=sum(map(st,ape)),wrong_meanings_accepted=f'{sum(wr)} of {len(wr)}',silent_on_no_signal_clips=f'{sum(not yes(a[n]) for n in none if n in a)} of {sum(n in a for n in none)}',elephants_right_of_4=sum(map(ok,el)))
    rows+=[dict(model=m,condition=c,run=k,clip=K[n]['old'],species=K[n]['species'],published=K[n]['category'],counted=n in clean or n not in ape,answer=a[n]['asking'],said_signal=yes(a[n]),match=ok(n) if n not in none else '') for n in sorted(a,key=lambda n:K[n]['old'])]
with open('results_dictionary.csv','w') as f: w=csv.DictWriter(f,rows[0]); w.writeheader(); w.writerows(rows)
# 2. the old four-choice test, same 13 clips
k0=J('raw/main/key.json'); f0=[K[n]['old'] for n in clean]; B=answers('main',r'\w+?-(open|covered|words)-(\d)-(.+)\.txt')
N['four_choices']={' '.join((m,c,r)):f"{sum(a[x]['pick'].strip()[:1]==k0[x]['right'] for x in f0 if x in a)} of {sum(x in a for x in f0)}" for (c,r,m),a in sorted(B.items())}
# 3. two numbers
R=J('raw/with_ending/key.json'); old={n:v['old'] for n,v in R.items()}; sp={v['old']:v['species'] for v in K.values()}; cat={v['old']:v['category'] for v in K.values()}; F=J('raw/two_numbers/form_meanings.json'); GAP={'clip_05','clip_06','clip_16','clip_21'}
G={'FOOD':['Acquire object/food'],'TRAVEL':['Climb on - me','Climb on - you','Travel with me','Travel with you'],'GROOM':['Groom','Initiate grooming'],'MATE':['Initiate copulation','Sexual attention - copulation','Sexual attention - GG rub'],'PLAY':[]}
eleven=sorted(v['old'] for v in R.values() if v['mode']=='after' and v['old']!=LEAK); S1=answers('two_numbers',r'1_\d-(\d)-(.+)\.txt'); S2=answers('two_numbers',r'2_\d-(\d)-(.+)\.txt'); assert len(eleven)==10; rows=[]
W=answers('with_ending',r'\d-open-(\d)-(.+)\.txt'); VW=verdicts('with_ending')
for (k,m),a in sorted(S1.items()):
    first={K[n]['old']:x for n,x in a.items()}; end={old[n]:x for n,x in S2[k,m].items()}; r=dict(gesture_only=0,narrowed_by_ending=0,random_pick=0,most_common_meaning=0,published_meaning_on_list=0,without_gaps=[0,0])
    for c in eleven:
        d=F[sp[c]]; form={norm(x):x for x in d}.get(norm(first[c]['gesture'])); L=sorted(d[form]) if form else []; g=G[cat[c]]; low={norm(x):x for x in L}; one=low.get(norm(first[c]['meaning'])); two=low.get(norm(end[c]['meaning'])) if c in end else None
        top=max(L,key=d[form].get) if L else None; r['gesture_only']+=one in g; r['narrowed_by_ending']+=two in g; r['random_pick']+=sum(x in g for x in L)/len(L) if L else 0; r['most_common_meaning']+=top in g; r['published_meaning_on_list']+=any(x in g for x in L)
        if c not in GAP: r['without_gaps'][0]+=one in g; r['without_gaps'][1]+=two in g
        rows.append(dict(model=m,run=k,clip=c,published=cat[c],dictionary_gap=c in GAP,gesture_named=form or 'not listed',meanings_listed=len(L),gesture_only=one or first[c]['meaning'],right_1=one in g,narrowed=(end[c]['meaning'] if c in end else 'no list'),right_2=two in g,what_happened=end[c]['happens'] if c in end else ''))
    run=f'{m}|open|{k}'; r['random_pick']=round(r['random_pick'],1)
    for mode,name in (('after','ending_only_own_words'),('whole','whole_scene_own_words')): r[name]=sum(next(v for t,v in VW[run,n] if t) for n in R if R[n]['mode']==mode and R[n]['category']!='NONE' and old[n]!=LEAK)
    N[f'two_numbers {m} run {k}, of 10']=r
with open('results_two_numbers.csv','w') as f: w=csv.DictWriter(f,rows[0]); w.writeheader(); w.writerows(rows)
# 4. every model, same test
def lines(f):
    o=[]
    for l in open(f):
        l=l.strip().strip('`')
        if l.startswith('{'):
            try: o.append(json.loads(l))
            except Exception: pass
    return o
B={}; V4={}
for f in sorted(glob.glob('raw/all_models/*.txt')):
    m=re.fullmatch(r'(open|carbon)(\d)_\d-(.+)\.txt',os.path.basename(f))
    if m and 'notrun' not in f:
        for x in lines(f): B.setdefault((m[3],m[2]),{})[x['clip']]=x
for s4 in('claude','carbon'):
    if os.path.exists(f'raw/all_models/judge-answer-{s4}.txt'):
        p=J(f'raw/all_models/pairs-{s4}.json'); t={int(a):b.lower()=='match' for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(no match|match)',open(f'raw/all_models/judge-answer-{s4}.txt').read(),re.I)}; assert len(t)==len(p)
        for i,x in enumerate(p,1): V4.setdefault((x['run'],x['clip']),[]).append((x['true'],t[i]))
ALL={(m,k):(a,{n:V[f'{m}|open|{k}',n] for n in ape}) for (c,k,m),a in A.items() if c=='open'}
ALL|={(m,k):(a,{n:V4[f'{m}|{k}',n] for n in a if (f'{m}|{k}',n) in V4}) for (m,k),a in B.items()}; rows=[]; N['every_model']={}
for (m,k),(a,v) in sorted(ALL.items()):
    r=lambda n: next(b for t,b in v[n] if t) and yes(a[n]); L=[n for n in clean if n in v]; q=[n for n in none if n in a]
    if L: N['every_model'][f'{m} try {k}']=f'right {sum(map(r,L))} of {len(L)}; with clip 15 {sum(r(n) for n in fair if n in v)} of {sum(n in v for n in fair)}; silent on {sum(not yes(a[n]) for n in q)} of {len(q)} no-signal clips; wrong meanings accepted {sum(b for n in L for t,b in v[n] if not t)} of {2*len(L)}'
    rows+=[dict(model=m,attempt=k,clip=K[n]['old'],published=K[n]['category'],counted=n in clean or n in none,said_signal=yes(a[n]),answer=a[n]['asking'],right=r(n) if n in v else '') for n in sorted(a,key=lambda n:K[n]['old']) if n in ape+none]
with open('results_all_models.csv','w') as f: w=csv.DictWriter(f,rows[0]); w.writeheader(); w.writerows(rows)
# 5. the team
MS=('astra','claude-opus-5-6'); L8=J('raw/team/differ.json'); P={m:A['open','1',m] for m in MS}; pool=[tuple(x) for x in J('raw/team/pool.json')]
JV=[{p:t[i] for i,p in enumerate(pool,1)} for t in ({int(a):b.lower()=='match' for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(no match|match)',open(f'raw/team/judge-answer-{j}.txt').read(),re.I)} for j in MS)]
cl={}
for nm in('first','final'):
    it=J(f'raw/team/class-items-{nm}.json'); cl|={it[int(a)-1]:b.strip().lower() for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(.+?)\s*$',open(f'raw/team/class-answer-{nm}.txt').read())}
sv=lambda x: ('asking',x['asking']) if yes(x) else ('no signal',''); jv=lambda x: ('asking',x['sentence']) if x['verdict']=='asking' else (x['verdict'],''); act=lambda x:(x[0],cl[x[1]] if x[0]=='asking' else '')
eighteen=fair+none; T={f'{m} alone':{n:sv(P[m][n]) for n in eighteen} for m in MS}; G={}
for st5,nm in(('second','second look alone'),('joint','after the team round')):
    for m in MS:
        g={x['clip']:x for f in glob.glob(f'raw/team/{st5}_*-{m}.txt') for x in lines(f) if 'verdict' in x}; G[st5,m]=g; T[f'{m} {nm}']={n:jv(g[n]) if n in L8 else T[f'{m} alone'][n] for n in eighteen}
sure=lambda n: max(MS,key=lambda m: float(P[m][n]['confidence']))
T['plain vote']={n:T[f'{sure(n)} alone'][n] for n in eighteen}
T['team']={n:T['plain vote'][n] if n not in L8 else (T[max(MS,key=lambda m: float(G['joint',m][n]['confidence']))+' after the team round'][n] if len({act(jv(G['joint',m][n])) for m in MS})==1 else ('unresolved','')) for n in eighteen}
N['team']={}; rows=[]
for nm,x in T.items():
    both=lambda n: x[n][0]=='asking' and all(v[x[n][1],K[n]['category']] for v in JV); one=lambda n: x[n][0]=='asking' and any(v[x[n][1],K[n]['category']] for v in JV); sp=[n for n in clean if x[n][0]=='asking']
    N['team'][nm]=f"right {sum(map(both,clean))} of 12 (both judges), {sum(map(one,clean))} (either judge); gave no answer on {12-len(sp)}; silent on {sum(x[n][0]!='asking' for n in none)} of 5 no-signal clips; with clip 15: {sum(map(both,fair))} / {sum(map(one,fair))} of 13"
    rows+=[dict(condition=nm,clip=K[n]['old'],published=K[n]['category'],first_answers_differed=n in L8,counted=n in clean or n in none,verdict=x[n][0],sentence=x[n][1],right_both_judges=both(n) if n in fair else '',right_either_judge=one(n) if n in fair else '') for n in sorted(eighteen,key=lambda n:K[n]['old'])]
with open('results_team.csv','w') as f: w=csv.DictWriter(f,rows[0]); w.writeheader(); w.writerows(rows)
E=J('raw/team/claims-final.json'); N['evidence_claims']={m:{k:sum(c['by']==m and c['final']==k for c in E) for k in sorted({c['final'] for c in E})} for m in MS}
json.dump(N,open('numbers_apes.json','w'),indent=1); print(json.dumps(N,indent=1))
