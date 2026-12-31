"""rebuild_bees.py: recompute results_bees.csv, numbers_bees.json and figures/bees.svg from raw/. Run from the bundle folder."""
import json,re,glob,csv,math,os
g=lambda a,b:(a-b+180)%360-180
cm=lambda A: math.degrees(math.atan2(sum(math.sin(math.radians(q)) for q in A),sum(math.cos(math.radians(q)) for q in A)))%360
rows=[];N={}
for s in ('bees_tuning','bees_feeder','bees_hand_reading'):
    K=json.load(open(f'raw/{s}/key.json'))
    for f in sorted(glob.glob(f'raw/{s}/*-*.txt')):
        n,r,m=re.match(r'(\w+)-(\d)-(.+)\.txt',os.path.basename(f)).groups(); d=json.loads(re.findall(r'\{"bearing".*\}',open(f).read())[-1]); k=K[n]
        row=dict(stage=s,piece=n,run=int(r),model=m,said=d['bearing'],truth=k['answer'],subtitle=d['subtitle'],confidence=d['confidence'],mirrored=k['mirror'],note=k.get('note',''))
        if k['answer'] is not None: row['miss']=round(g(d['bearing'],k['answer'])*(-1 if k['mirror'] else 1),1)
        if s=='bees_feeder' and k['answer'] is not None: a=(d['bearing']-k['told_sun']-k['turn'])%360; a=-a%360 if k['mirror'] else a; row['real_field_bearing']=round((k['true_sun']+a)%360,1)
        rows.append(row)
F=['stage','piece','run','model','said','truth','miss','real_field_bearing','subtitle','confidence','mirrored','note']
with open('results_bees.csv','w') as f: w=csv.DictWriter(f,F); w.writeheader(); w.writerows(rows)
for s in ('bees_feeder','bees_hand_reading'):
    for m in sorted({r['model'] for r in rows if r['stage']==s}):
        for u in sorted({r['run'] for r in rows if r['stage']==s and r['model']==m}):
            q=[r for r in rows if r['stage']==s and r['model']==m and r['run']==u]; e=[r['miss'] for r in q if r.get('miss') is not None]; z=[r for r in q if r['truth'] is None]; ab=sorted(map(abs,e)); n=len(ab)
            N[f'{s} | {m} | run {u}']=dict(pieces=n,within_30=sum(x<=30 for x in ab),within_15=sum(x<=15 for x in ab),average_signed_miss=round(sum(e)/n,1),typical_miss=(ab[n//2] if n%2 else (ab[n//2-1]+ab[n//2])/2),smallest=ab[0],largest=ab[-1],empty_pieces={r['piece']+': '+r['note'][:40]:(r['subtitle'],r['said'],r['confidence']) for r in z})
            if s=='bees_feeder': N[f'{s} | {m} | run {u}']['average_real_field_bearing_feeder_is_90']=round(cm([r['real_field_bearing'] for r in q if r.get('real_field_bearing') is not None]),1)
json.dump(N,open('numbers_bees.json','w'),indent=1); print(json.dumps(N,indent=1))
R=[r for r in rows if r['stage']=='bees_feeder' and r['truth'] is not None]; X=lambda b,l:(330+l*math.sin(math.radians(b)),300-l*math.cos(math.radians(b)))
s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 600" font-family="Helvetica,Arial,sans-serif"><rect width="720" height="600" fill="#fff"/><text x="20" y="32" font-size="20" font-weight="700">Where the AIs said the food was, and where it was</text><circle cx="330" cy="300" r="230" fill="#f5f6f3" stroke="#ccc"/>'
for r in R: x,y=X(r['real_field_bearing'],230); s+=f'<line x1="330" y1="300" x2="{x:.1f}" y2="{y:.1f}" stroke="{"#c89a00" if r["model"]=="astra" else "#8a3ab0" if "fable" in r["model"] else "#3b6fb6"}" stroke-width="2"/>'
s+='<circle cx="560" cy="300" r="10" fill="#2a9d5c"/><text x="576" y="305" font-size="16">feeder, 230 m</text><text x="330" y="325" font-size="15" text-anchor="middle">hive</text><text x="330" y="62" font-size="15" text-anchor="middle">N</text>'
s+=f'<text x="20" y="572" font-size="14" fill="#444">{len(R)} answers from five two-minute videos.</text><text x="20" y="554" font-size="14" fill="#444">Gold: GPT-6.3 Astra, twice. Blue: Claude Opus 5.6, twice. Purple: Claude Fable 5.2, once.</text><text x="20" y="590" font-size="14" fill="#444">Each video had been secretly turned; answers are turned back to the real field here.</text></svg>'; open('figures/bees.svg','w').write(s)
