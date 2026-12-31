#!/usr/bin/env python3
"""python3 code/rebuild.py : data/line_counts.csv -> results.csv, summary.md, figures/. Runs score_all.py first when private/ is present."""
import os,csv,random,subprocess,sys
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(H)
if os.path.isdir('private/keys'): subprocess.run([sys.executable,'code/score_all.py'],check=True)
R=list(csv.DictReader(open('data/line_counts.csv'))); I=lambda x:float(x or 0)
M={'astra':'GPT-6.3 Astra','claude-opus-5-6':'Claude Opus 5.6','claude-fable-5-2':'Claude Fable 5.2','gemini-4-carbon-high':'Gemini 4 Carbon','gemini-4-neon-xhigh':'Gemini 4 Neon'}; CO={'astra':'OpenAI','claude-opus-5-6':'Anthropic','claude-fable-5-2':'Anthropic','gemini-4-carbon-high':'Google','gemini-4-neon-xhigh':'Google'}
def G(tests,key=lambda r:(r['model'],r['run'])):
    d={}
    for r in R:
        if r['test'] in tests: d.setdefault(key(r),[]).append(r)
    return d
S=lambda X,k:sum(I(x[k]) for x in X)
def ci(X,a,b,N=4000):
    r=random.Random(1); n=len(X); v=[]
    for _ in range(N): q=[X[r.randrange(n)] for _ in range(n)]; v.append(S(q,a)/max(1,S(q,b)))
    v.sort(); return v[int(.025*N)],v[int(.975*N)-1]
rows=[]; o=[]
def p(*a): o.append(' '.join(map(str,a)))
p('## English shorthand (Gurney): share of content words read right\n'); p('| Hidden material | Lines | Model | Run | Right | 95% | As first scored | Of all words given, right | Marked certain, right | Wrong-line baseline |\n|---|---|---|---|---|---|---|---|---|---|')
R2=['r2a','r2b','r2c','r2d','r2e']
for lab,t in (('Test 1, same writer',['2026-12-30-scored1']),('Test 2, another writer',['chinnery']),('Round 2, fresh texts',R2),('Dickens 1838 letter, agreed words',['bentley']),('Dickens 1859 letter, published words, no context given',['tav_blind2'])):
    for (m,k),X in sorted(G(t).items()):
        a,b=S(X,'content_right'),S(X,'content'); lo,hi=ci(X,'content_right','content'); p(f"| {lab} | {len(X)} | {M[m]} | {k} | {a:.0f}/{b:.0f} ({100*a/b:.0f}%) | {100*lo:.0f} to {100*hi:.0f} | {S(X,'locked_right'):.0f}/{S(X,'locked_content'):.0f} | {100*S(X,'words_right')/S(X,'words_given'):.0f}% | {S(X,'certain_right'):.0f}/{S(X,'certain'):.0f} | {100*S(X,'wrong_line_right')/b:.0f}% |")
        rows.append(dict(test=lab,model=M[m],run=k,lines=len(X),measure='content words right',value=round(a/b,4),low=round(lo,4),high=round(hi,4),count=int(a),of=int(b)))
C={}
for (m,k),X in G(R2).items(): C.setdefault(m,{t:[r for r in X if r['test']==t] for t in R2})
if len(C)>1:
    sh=[t for t in R2 if all(c.get(t) for c in C.values())]; p('\nRound 2, only the texts every listed model read ('+str(len(sh))+'):',' ; '.join(f"{M[m]} {S(sum((c[t] for t in sh),[]),'content_right'):.0f}/{S(sum((c[t] for t in sh),[]),'content'):.0f}" for m,c in C.items()))
p('\nNonsense marks (12 lines):',' ; '.join(f"{M[m]} run {k}: {S(X,'words_offered'):.0f} words offered" for (m,k),X in G(['nothing2']).items()))
p('\n## Swedish shorthand (Melin), Astrid Lindgren: words wrong (word error rate, lower is better)\n'); p('| Hidden material | Lines | Model | Words | Word error | 95% | Character error | Published network (its best, both lists together: 44.8%) |\n|---|---|---|---|---|---|---|---|')
OOD=['lion_ood']+[f'lion_ood{i}' for i in range(2,6)]
for lab,t,ref in (('The Brothers Lionheart, whole lines',['lion_lh'],'51.9% plain; best system not split by list'),('Same book, single words shuffled',['lion_mix'],'not tested; whole lines 51.9%'),('Same shuffled words, NO solved examples given',['recall0_mix'],'-'),('Her other works, first 40 lines',['lion_ood'],'-'),('Same 40 lines, NO solved examples given',['recall0_ood'],'-'),('Her other works, paper list',OOD,'65.2% plain; best system not split by list')):
    for m,X in sorted(G(t,lambda r:r['model']).items()):
        lo,hi=ci(X,'word_edits','words'); e=S(X,'word_edits')/S(X,'words'); p(f"| {lab} | {len(X)} | {M[m]} | {S(X,'words'):.0f} | {100*e:.1f}% | {100*lo:.1f} to {100*hi:.1f} | {100*S(X,'char_edits')/S(X,'chars'):.1f}% | {ref} |")
        rows.append(dict(test='Lindgren: '+lab,model=M[m],run=1,lines=len(X),measure='word error rate',value=round(e,4),low=round(lo,4),high=round(hi,4),count=int(S(X,'word_edits')),of=int(S(X,'words'))))
p('\n## Dickens to The Times, 1859: 48 marks listed as "impossible" in 2022, mixed with 30 hidden known words\n'); p('| Condition | Model | Run | Hidden known words right |\n|---|---|---|---|'); A={}
for t,lab in (('times_picture','picture'),('times_hard','picture, hardest words hidden'),('times_nopicture','no picture, sentence only')):
    for (m,k),X in sorted(G([t]).items()):
        K=[x for x in X if x['kind'].startswith('hidden')]; a=int(S(K,'right')); p(f'| {lab} | {M[m]} | {k} | {a}/{len(K)} |'); rows.append(dict(test='Times letter: '+lab,model=M[m],run=k,lines=15,measure='hidden words right',value=round(a/len(K),4),count=a,of=len(K)))
        for x in X:
            if x['kind'].startswith('unread') and x['answer'] and m in('astra','claude-opus-5-6') and k=='1': A.setdefault(t,{}).setdefault(int(x['kind'].split()[-1]),{}).setdefault(x['answer'],set()).add(CO[m])
ag={t:{j:[a for a,c in v.items() if len(c)>1] for j,v in A[t].items()} for t in A}; n=lambda t:sum(bool(v) for v in ag.get(t,{}).values())
if 'times_nopicture' in ag:
    kept=[j for j,v in ag['times_picture'].items() if v and not set(v)&set(A['times_nopicture'].get(j,{}))]
    p(f"\nAstra and Opus, first run each: the same first answer on {n('times_picture')} of 48 unread marks with the picture and on {n('times_nopicture')} without it. Agreed with the picture and guessed by neither model without it: {len(kept)}.")
g3=[r for r in R if r['model'].startswith('gemini') and r['kind'].startswith('unread') and r['answer']]
for t,l in (('times_picture','with the picture'),('times_nopicture','without it')):
    x={int(r['kind'].split()[-1]):r['answer'] for r in g3 if r['test']==t}
    if x and t in ag: both={j:v[0] for j,v in ag[t].items() if v}; p(f'\nGemini 4 Carbon, {l}: gives the Astra-Opus answer on {sum(x.get(j)==a for j,a in both.items())} of the {len(both)} marks where those two agree.')
PR={}
for t in ('times_picture','times_hard'):
    for r in R:
        if r['test']==t and r['kind'].startswith('unread'): PR.setdefault(int(r['kind'].split()[-1]),{}).setdefault((r['model'],t),r['answer'])
full=[j for j,v in PR.items() if len(v)>=4 and len({v.get((m,t)) for m in('astra','claude-opus-5-6') for t in('times_picture','times_hard')})==1]
if full: p(f'\nAll four picture runs of Astra and Opus give the same first answer on {len(full)} of 48 unread marks.'); rows.append(dict(test='Times letter: all four picture runs agree',measure='unread marks',count=len(full),of=48))
for (m,k),X in G(['nothing2']).items(): rows.append(dict(test='Nonsense marks',model=M[m],run=k,lines=12,measure='words offered',count=int(S(X,'words_offered'))))
with open('results.csv','w',newline='') as h: w=csv.DictWriter(h,['test','model','run','lines','measure','value','low','high','count','of']); w.writeheader(); w.writerows(rows)
open('summary.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o))
