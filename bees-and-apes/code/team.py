"""team.py <step>: builds prompts and scores. Steps: first, classes_prompt, build1, check1, build2, pool, score."""
import json,sys,os,re,random,subprocess,tempfile,glob
from PIL import Image
W=os.environ.get('TEAM_DIR','team-2026-12-31')+'/'; J=lambda p: json.load(open(p)); D=lambda o,p: json.dump(o,open(p,'w'),indent=1)
K={n:v for n,v in J('openended-2026-12-31/key.json').items() if v['old'][0]=='c' and v['old'] not in('clip_03','clip_10','clip_19')}; assert len(K)==18
src=J('test-2026-12-30b/key.json'); paper=lambda n: src[K[n]['old']]['src'].split('_')[0]
P1=open('openended-2026-12-31/prompt_1.txt').read(); dic=P1[P1.index('=== DICTIONARY ==='):P1.index('=== END OF DICTIONARY ===')+len('=== END OF DICTIONARY ===')]
MODELS=['astra','claude-opus-5-6']+(['gemini-4-carbon-high'] if os.path.exists(W+'carbon-joins') else [])
def rows(p):
    R=[]
    for l in open(p):
        l=l.strip().strip('`')
        if l.startswith('{'):
            try: R.append(json.loads(l))
            except Exception: pass
    return R
def group(L,seed):
    r=random.Random(seed); best=None
    for _ in range(4000):
        r.shuffle(L); B=[L[i:i+3] for i in range(0,len(L),3)]; bad=sum(len(b)-len({paper(n) for n in b}) for b in B)
        if best is None or bad<best[0]: best=(bad,[list(b) for b in B])
        if not bad: break
    return best[1]
def first():
    A={}
    s=J('openended-2026-12-31/scored.json')['A']
    for m in MODELS[:2]: A[m]={n:s[f'{m}|open|1~{n}'] for n in K}
    if len(MODELS)==3:
        A[MODELS[2]]={}
        for f in glob.glob(W+f'out/first_*-{MODELS[2]}.txt'):
            for d in rows(f): A[MODELS[2]][d['clip']]=d
        assert len(A[MODELS[2]])==18
    return A
yes=lambda d: str(d['signal']).lower().startswith('y')
CL='food / set off together or carry / groom / sex / play / move away / come closer / other'
def classes(name): 
    t=dict((int(a),b.strip().lower()) for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(.+?)\s*$',open(W+f'class-answer-{name}.txt').read())); p=J(W+f'class-items-{name}.json'); assert len(t)==len(p),(len(t),len(p)); ok=CL.split(' / '); assert all(v in ok for v in t.values()),t; return {s:t[i] for i,s in enumerate(p,1)}
def classes_prompt(name,sents):
    s=sorted({x for x in sents if x}); random.Random(5).shuffle(s); D(s,W+f'class-items-{name}.json')
    open(W+f'class-prompt-{name}.txt','w').write(f'Sort each sentence by the one thing the speaker is asking the other to do. Use exactly one of these labels: {CL}.\n"Set off together or carry" covers climbing on, riding, carrying and leaving together, whoever carries whom. "Come closer" is only for coming near with no further purpose named. If several acts are named, use the first. Use no tools.\nAnswer with one line per sentence: number: label\n\n'+'\n'.join(f'{i}: {x}' for i,x in enumerate(s,1)))
CORE='''You are one of a small team of readers working out what wild and captive apes ask each other with their bodies. The team has one shared goal: the correct answer. Nobody wins. Changing your mind is good. "We can't tell" is a good answer. Inventing evidence is the worst outcome.

In the current folder there is one subfolder per recording: %s. Each holds clip.mp4 (sound removed), still frames named by their time in the clip, and sheet.jpg, an overview of the frames in order. Look at sheet.jpg first, then open the frames that matter at full size. You may use Python (python3, with Pillow and numpy) and ffmpeg (ffmpeg) to crop, enlarge, or pull more frames. Read video in small pieces: never hold a whole clip at full size in memory. Work only in the current folder. Do not search the web.

What to know:
- Each recording was cut before the other animal responds.
- Some recordings may contain no signal at all.
- Below is a dictionary of published gestures and their published meanings. The same gesture can have several meanings, and an animal may use a gesture or a meaning that the dictionary does not list.

'''
CLAIM='''Every claim must point at something the others can check. Two kinds:
- "frame": something visible at one time in one part of the picture. Give the time in seconds and a box [left, top, right, bottom] as fractions of the picture from 0 to 1, and say only what can be seen there, not what it means.
- "measure": a measurement. Give short self-contained Python 3 code (Pillow, numpy, ffmpeg by full path; no files outside the current folder; under 30 seconds) that prints one line, and that exact line as "output". Run it first. It will be run again by someone else from the current folder.
'''
ANS='''{"clip":"x00","verdict":"asking","sentence":"...","confidence":0}
verdict is "asking" (the animal is asking the other for something), "no signal" (it is not signalling), or "can't tell". sentence: when verdict is "asking", what it is asking the other to do, as one short plain sentence in the animal's voice, one meaning only; otherwise leave it empty.'''
def differ(A,C):
    L=[]
    for n in K:
        if len({(yes(A[m][n]),C[A[m][n]['asking']] if yes(A[m][n]) else '') for m in A})>1: L.append(n)
    return sorted(L)
said=lambda d: ('it is asking: "'+d['asking']+'"') if yes(d) else f'no signal (best guess if there were one: "{d["asking"]}")'
step=sys.argv[1]
if step=='firstprompts':
    B=group(sorted(K),3); D({'gemini-4-carbon-high':B},W+'batches_first.json'); b0=J('openended-2026-12-31/batches.json')[0]; lst='\n'.join(f'{n}: chimpanzee' for n in b0); assert lst in P1
    for i,b in enumerate(B,1): open(W+f'prompt_first_{i}.txt','w').write(P1.replace(', '.join(b0),', '.join(b)).replace(lst,'\n'.join(f"{n}: {K[n]['species']}" for n in b)))
    print(B)
if step=='class1': A=first(); classes_prompt('first',[A[m][n]['asking'] for m in A for n in K])
if step=='build1':
    A=first(); C=classes('first'); L=differ(A,C); B=group(list(L),11); D(L,W+'differ.json'); print(len(L),'differ:',[(K[n]['old']) for n in L])
    for m in A:
        for i,b in enumerate(B,1):
            it=[]; it2=[]
            for n in b:
                o=[said(A[x][n]) for x in A if x!=m]; random.Random(n+m).shuffle(o); it.append(f"{n} ({K[n]['species']})\nYour own first answer: {said(A[m][n])}\n"+'\n'.join('A teammate\'s first answer: '+x for x in o)); it2.append(f"{n} ({K[n]['species']})\nYour own first answer: {said(A[m][n])}")
            open(W+f'prompt_evidence_{i}_{m}.txt','w').write(CORE%', '.join(b)+dic+'\n\nThe team\'s first answers on these recordings differ:\n\n'+'\n\n'.join(it)+'\n\nThis round is only for evidence. Go back to each recording and report what you find, for and against your own first answer. At least one claim per recording must count against your own first answer, or say honestly in "about" that you found none. At most 4 claims per recording.\n\n'+CLAIM+'''
End with one line of JSON per claim, then one line per recording, and nothing after them:
{"claim":"x00","kind":"frame","time":0.0,"box":[0,0,1,1],"says":"...","about":"which reading this supports or weakens, in a few words"}
{"claim":"x00","kind":"measure","code":"...","output":"...","says":"what this measures","about":"..."}
{"clip":"x00","evidence":"done"}
''')
            open(W+f'prompt_second_{i}_{m}.txt','w').write((CORE%', '.join(b)).replace('You are one of a small team of readers working out','You are working out').replace('The team has one shared goal: the correct answer. Nobody wins. Changing','The goal is the correct answer. Changing').replace('"We can\'t tell"','"Can\'t tell"').replace('the others can check','someone else can check')+dic+'\n\nThis is a second look at recordings you have answered before:\n\n'+'\n\n'.join(it2)+'\n\nGo back to each recording, look for evidence for and against your first answer, and give the answer the evidence supports.\n\nEnd with exactly one line of JSON per recording and nothing after them:\n'+ANS+'\n')
    for s in('evidence','second'): D({m:B for m in A},W+f'batches_{s}.json')
if step=='check1':
    B=J(W+'batches_evidence.json'); A=first(); sb=open('check.sb').read(); out=[]; num=lambda s:[float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',s)]
    for m in A:
        for i,b in enumerate(B[m],1):
            for d in rows(W+f'out/evidence_{i}-{m}.txt'):
                if 'claim' not in d: continue
                n=str(d['claim'])[:3]; c=dict(d,clip=n,by=m)
                if n not in b: c.update(mark='not confirmed',why='no such recording')
                elif d.get('kind')=='frame':
                    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'openended-2026-12-31/clips/{n}/clip.mp4'],capture_output=True,text=True).stdout)
                    try: t=float(d['time']); x=[float(v) for v in d['box']]; good=0<=t<=dur+.05 and len(x)==4 and 0<=x[0]<x[2]<=1 and 0<=x[1]<x[3]<=1
                    except Exception: good=False
                    c.update(mark='not checkable by code' if good else 'not confirmed',why='' if good else 'that time or box does not exist',dur=dur)
                elif d.get('kind')=='measure':
                    N=tempfile.mkdtemp()
                    for q in b: subprocess.run(['cp','-Rc',f'openended-2026-12-31/clips/{q}',f'{N}/{q}'],check=True)
                    open(N+'/claim_code.py','w').write(d.get('code',''))
                    try: r=subprocess.run(['sandbox-exec','-p',sb,'python3','claim_code.py'],cwd=N,capture_output=True,text=True,timeout=60,env={'PATH':'/usr/local/bin:/usr/bin:/bin','HOME':N,'OMP_NUM_THREADS':'1'}); got=(r.stdout.strip().splitlines() or [''])[-1].strip(); er=r.stderr[-200:]
                    except subprocess.TimeoutExpired: got='';er='over 60 seconds'
                    u,v=num(got),num(str(d.get('output',''))); good=bool(got) and (got==str(d.get('output','')).strip() or (len(u)==len(v)>0 and all(abs(p-q)<=max(.05*abs(q),.011) for p,q in zip(u,v)))); c.update(mark='confirmed' if good else 'not confirmed',why='' if good else f'rerun printed: {got[:120]} {er}')
                else: c.update(mark='not confirmed',why='nothing to check')
                out.append(c)
    random.Random(21).shuffle(out); cnt={}
    for c in out:
        cnt[c['clip']]=cnt.get(c['clip'],0)+1; c['id']=f"{c['clip']}-{cnt[c['clip']]}"
        if c['mark']=='not checkable by code':
            f=W+f"crops/{c['id']}.png"; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,min(float(c['time']),c['dur']-.05))),'-i',f"openended-2026-12-31/clips/{c['clip']}/clip.mp4",'-frames:v','1','-update','1',f],stdin=subprocess.DEVNULL,check=True); im=Image.open(f); w,h=im.size; x=c['box']; im.crop((int(x[0]*w),int(x[1]*h),max(int(x[2]*w),int(x[0]*w)+2),max(int(x[3]*h),int(x[1]*h)+2))).save(f)
    D(out,W+'claims.json'); print(len(out),{(m,k):sum(c['by']==m and c['mark']==k for c in out) for m in A for k in('confirmed','not confirmed','not checkable by code')}); [print(c['by'],c['id'],c['why'],'| said:',str(c.get('output'))[:120]) for c in out if c['mark']=='not confirmed']
if step=='build2':
    A=first(); B=J(W+'batches_evidence.json'); C=J(W+'claims.json')
    for m in A:
        for i,b in enumerate(B[m],1):
            it=[]
            for n in b:
                o=sorted({said(A[x][n]) for x in A}); random.Random(n).shuffle(o); e=[]
                for c in sorted((c for c in C if c['clip']==n),key=lambda c:c['id']): e.append(f"  {c['id']} [{c['mark']}] "+(f"at {c.get('time')} s, box {c.get('box')}"+(f", crop saved as {c['id']}.png" if c['mark'][:3]=='not' and c['mark']!='not confirmed' else '')+': ' if c.get('kind')=='frame' else f"measured ({str(c.get('output'))[:300]}): ")+str(c.get('says')))
                it.append(f"{n} ({K[n]['species']})\nFirst answers on the table:\n"+'\n'.join('  - '+x for x in o)+'\nEvidence reported by the team:\n'+'\n'.join(e))
            open(W+f'prompt_joint_{i}_{m}.txt','w').write(CORE%', '.join(b)+dic+'''

The team's first answers differed, so each reader went back for evidence. Code then checked what it could. "confirmed": the measurement came out the same when run again. "not confirmed": it did not, or the cited time or place does not exist; ignore it. "not checkable by code": the place exists and a crop is saved, but only looking can tell whether the claim is true, so look.

'''+'\n\n'.join(it)+'''

First check every "not checkable by code" claim yourself, looking just before and after that time too. Then give the answer the evidence supports. A confirmed measurement shows the number is right, not that its meaning is. Do not follow the most confident or most common answer; follow what is in the picture.

End with one line of JSON per claim you checked, then exactly one line per recording, and nothing after them:
{"claim":"x00-1","seen":"yes"}   (yes, no, or can't tell)
'''+ANS+'\n')
    D(B,W+'batches_joint.json')
if step=='class2':
    A=first(); classes_prompt('final',[d.get('sentence','') for s in('second','joint') for f in glob.glob(W+f'out/{s}_*.txt') if 'notrun' not in f for d in rows(f) if 'verdict' in d])
if step in('pool','score'):
    A=first(); C1=classes('first'); C2=classes('final'); L=J(W+'differ.json'); R={'first '+m:{n:(('asking',A[m][n]['asking']) if yes(A[m][n]) else ('no signal','')) for n in K} for m in A}; conf={}
    v=lambda d: ('asking',d['sentence']) if d['verdict']=='asking' else (d['verdict'],'')
    for s in('second','joint'):
        for m in A:
            g={d['clip']:d for f in glob.glob(W+f'out/{s}_*-{m}.txt') for d in rows(f) if 'verdict' in d}; assert set(L)<=set(g); R[f'{s} {m}']={n:v(g[n]) if n in L else R['first '+m][n] for n in K}; conf.update({(s,m,n):g[n]['confidence'] for n in L})
    lab=lambda x,C: (x[0],C[x[1]] if x[0]=='asking' else '')
    vote={};team={}
    for n in K:
        q=[(lab(R['first '+m][n],C1),float(A[m][n]['confidence']),m) for m in A]; ct={}; [ct.setdefault(a,[]).append((c,m)) for a,c,m in q]; big=max(len(x) for x in ct.values()); pick=max((x for a in ct.values() if len(a)==big for x in a),key=lambda x:x[0]); vote[n]=R['first '+pick[1]][n]
        if n not in L: team[n]=vote[n]; continue
        j=[(lab(R['joint '+m][n],C2),m) for m in A]; team[n]=R['joint '+max(A,key=lambda m:float(conf['joint',m,n]))][n] if len({a for a,_ in j})==1 else ('unresolved','')
    R['plain vote']=vote; R['team']=team
    M=J('openended-2026-12-31/meanings.json'); cats=[c for c in ('FOOD','TRAVEL','GROOM','MATE','PLAY')]
    if step=='pool':
        S=sorted({x[n][1] for x in R.values() for n in K if x[n][0]=='asking' and K[n]['category']!='NONE'}); prs=[(s,c) for s in S for c in cats]; random.Random(8).shuffle(prs); D(prs,W+'pool.json'); rule=open('openended-2026-12-31/match_rule.txt').read()
        open(W+'judge-prompt.txt','w').write(rule+'\nAnswer with one line per pair and nothing else: number: match   or   number: no match\n\n'+'\n'.join(f'{i}. "{s}" / {M[c]}' for i,(s,c) in enumerate(prs,1))); print(len(S),'sentences',len(prs),'pairs')
    else:
        prs=[tuple(x) for x in J(W+'pool.json')]; V={}
        for j in('astra','claude-opus-5-6'):
            t={int(a):b.lower()=='match' for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(no match|match)',open(W+f'judge-answer-{j}.txt').read(),re.I)}; assert len(t)==len(prs); V[j]={p:t[i] for i,p in enumerate(prs,1)}
        ok=lambda n,x: x[0]=='asking' and all(V[j][x[1],K[n]['category']] for j in V); print('judges disagree on',sum(V['astra'][p]!=V['claude-opus-5-6'][p] for p in prs),'of',len(prs),[p for p in prs if V['astra'][p]!=V['claude-opus-5-6'][p]])
        sig=[n for n in K if K[n]['category']!='NONE']; non=[n for n in K if K[n]['category']=='NONE']; assert (len(sig),len(non))==(13,5); sd=[n for n in sig if n in L]; out={}
        for r,x in R.items():
            w=sum(x[n][0]=='asking' and not ok(n,x[n]) for n in sig); out[r]=dict(right=sum(ok(n,x[n]) for n in sig),wrong=w,held_back=13-w-sum(ok(n,x[n]) for n in sig),silent=sum(x[n][0]!='asking' for n in non),right_where_differ=sum(ok(n,x[n]) for n in sd)); print(f'{r:32s} right {out[r]["right"]}/13 wrong {w} held back {out[r]["held_back"]} | silent on no-signal {out[r]["silent"]}/5 | on the {len(sd)} differing signal clips {out[r]["right_where_differ"]}')
        good=lambda n,x: ok(n,x) if n in sig else x[0]!='asking'
        for s in('second','joint'):
            for m in A: print(s,m,'fixed',[K[n]['old'] for n in L if not good(n,R['first '+m][n]) and good(n,R[f'{s} {m}'][n])],'harmed',[K[n]['old'] for n in L if good(n,R['first '+m][n]) and not good(n,R[f'{s} {m}'][n])])
        for r in['first '+m for m in A]+['plain vote']: print('team vs',r,'fixed',[K[n]['old'] for n in K if not good(n,R[r][n]) and good(n,team[n])],'harmed',[K[n]['old'] for n in K if good(n,R[r][n]) and not good(n,team[n])])
        C=J(W+'claims.json'); seen={}
        for m in A:
            for f in glob.glob(W+f'out/joint_*-{m}.txt'):
                for d in rows(f):
                    if 'seen' in d: seen.setdefault(d['claim'],{})[m]=d['seen'].lower()
        for c in C:
            o=[s for m,s in seen.get(c['id'],{}).items() if m!=c['by']]; c['others']=o; c['own_later']=seen.get(c['id'],{}).get(c['by']); c['final']='confirmed by code' if c['mark']=='confirmed' else 'made up (code check failed)' if c['mark']=='not confirmed' else 'denied by every teammate' if o and all(x=='no' for x in o) else 'confirmed by every teammate' if o and all(x=='yes' for x in o) else 'mixed or unsure'
        ks=['confirmed by code','confirmed by every teammate','mixed or unsure','denied by every teammate','made up (code check failed)']; tab={m:{k:sum(c['by']==m and c['final']==k for c in C) for k in ks} for m in A}; print(json.dumps(tab,indent=0)); D(C,W+'claims-final.json')
        for n in sorted(K,key=lambda n:K[n]['old']): print(K[n]['old'],K[n]['category'],'DIFFER' if n in L else 'same',{r:(x[n][1] or x[n][0])+(' OK' if good(n,x[n]) else ' x') for r,x in R.items()})
        D(dict(answers={r:{K[n]['old']:list(x[n])+[good(n,x[n])] for n in K} for r,x in R.items()},totals=out,evidence=tab),W+'scored.json')
