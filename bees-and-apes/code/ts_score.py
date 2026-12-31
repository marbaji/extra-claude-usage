import json,re,glob
from ts_lib import *
O={v['old']:v for v in json.load(open('openended-2026-12-31/key.json')).values()}; RK=json.load(open('response-2026-12-31/key.json')); old={n:v['old'] for n,v in RK.items()}; T=table(); GAP={'clip_05','clip_06','clip_16','clip_21'}; C11=sorted(v['old'] for v in RK.values() if v['mode']=='after'); out={}
for k,m in (('1','astra'),('2','astra'),('1','claude-opus-5-6')):
    S=json.load(open(f'{W}step1-{k}-{m}.json')); E={}
    for f in glob.glob(f'{W}out/2_*-{k}-{m}.txt'):
        for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()): d=json.loads(l); E[old[d['clip']]]=d
    n1=n2=rnd=top=0; rows=[]; inv=0
    for c in C11:
        s=S[c]; g=GOALS[O[c]['category']]; L=s['list']; low={norm(x):x for x in L}; a=low.get(norm(s['meaning'])); e=E.get(c); b=low.get(norm(e['meaning'])) if e else None; inv+= (s['form'] is not None and a is None)+(e is not None and b is None and norm(e['meaning'])!='none of these')
        cnt=T[O[c]['species']][s['form']] if s['form'] else {}; t=max(sorted(cnt),key=cnt.get) if cnt else None; r1,r2=a in g,b in g; n1+=r1;n2+=r2;rnd+=sum(x in g for x in L)/len(L) if L else 0;top+=t in g
        rows.append(dict(clip=c,truth=O[c]['category'],gap=c in GAP,form=s['form'] or 'not listed',listlen=len(L),reachable=any(x in g for x in L),first=a or s['meaning'],right1=r1,second=(b or e['meaning']) if e else 'no list',right2=r2,happens=e['happens'] if e else '',common=t))
    q=[r for r in rows if not r['gap']]; sil=[S[c]['signal'].lower()[0]!='y' for c in ('clip_17','clip_20','clip_22')]; out[f'{m}-{k}']=rows
    print(f"== {m} run {k}: gesture only {n1}/11 | narrowed by the ending {n2}/11 | list lengths {[r['listlen'] for r in rows]} | random pick {rnd:.1f} | most common {top} | published meaning on the list {sum(r['reachable'] for r in rows)} | without the 4 gaps: {sum(r['right1'] for r in q)} then {sum(r['right2'] for r in q)} of {len(q)} | invalid {inv} | silent {sum(sil)}/3 | recognised {[c for c in S if norm(S[c]['recognised'])!='no']}")
    for r in rows: print('  ',r['clip'],r['truth'],'GAP' if r['gap'] else '','|',r['form'],f"({r['listlen']})",'|',r['first'],'OK' if r['right1'] else 'x','->',r['second'],'OK' if r['right2'] else 'x','|',r['happens'][:120])
json.dump(out,open(W+'scored.json','w'),indent=1)
# earlier design, judged
D='response-2026-12-31/'; A={}
for f in glob.glob(D+'out/*.txt'):
    m=re.match(r'.*/(\d)-open-(\d)-(astra|claude-opus-5-6)\.txt$',f)
    if m:
        for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()): d=json.loads(l); A[f'{m[3]}|open|{m[2]}',d['clip']]=d
V={}
for j in ('claude-opus-5-6','astra'):
    p=json.load(open(D+f'pairs-judged-by-{j}.json')); t=dict((int(a),b.lower()) for a,b in re.findall(r'(?m)^\s*(\d+)\s*[:.]\s*(no match|match)',open(D+f'judge-answer-{j}.txt').read(),re.I)); assert len(t)==len(p)
    for i,x in enumerate(p,1): V.setdefault((x['run'],x['clip']),[]).append((x['true'],t[i]=='match'))
sc=json.load(open('openended-2026-12-31/scored.json')); on={v['old']:n for n,v in json.load(open('openended-2026-12-31/key.json')).items()}; res={}
for r in ('astra|open|1','astra|open|2','claude-opus-5-6|open|1'):
    z={}
    for m in ('whole','after'): z[m]={old[n]:(next(b for a,b in V[r,n] if a),A[r,n]['asking'],A[r,n]['signal']) for n in RK if RK[n]['mode']==m and RK[n]['category']!='NONE'}
    w=[b for n in RK for a,b in V.get((r,n),[]) if not a]; g=sum(next(x for t,x,_ in sc['V'][r+'~'+on[c]] if t) for c in C11); si=[A[r,n]['signal'].lower()[0]!='y' for n in RK if RK[n]['category']=='NONE']
    print('EARLIER',r,'gesture only (free words)',g,'| whole scene',sum(v[0] for v in z['whole'].values()),'| ending only',sum(v[0] for v in z['after'].values()),'of 11 | wrong pairs',sum(w),len(w),'| silent on longer no-signal clips',sum(si),'/3'); res[r]=z
json.dump(res,open(D+'scored.json','w'),indent=1)
for c in C11: print(c,{r[:12]+r[-1]:(('OK ' if z['after'][c][0] else 'x ')+z['after'][c][1]) for r,z in res.items()})
