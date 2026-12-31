"""rebuild.py: recompute results.csv, and numbers.json (the withdrawn four-choice ape test) from raw/. Run from the bundle folder: python3 code/rebuild.py"""
import json,re,glob,os,csv,random
from math import comb
VOID={'clip_11'}   # its video opened on one frame of the study's title card; removed for every model
key=json.load(open('raw/main/key.json')); sig=[c for c in key if key[c]['right'] and c not in VOID]; non=[c for c in key if not key[c]['right']]
A={}
for f in sorted(glob.glob('raw/main/*.txt')):
    m=re.match(r'\w+?-(open|covered|words)-(\d)-(.+)\.txt',os.path.basename(f))
    for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()):
        d=json.loads(l); A.setdefault((m[3],m[1],int(m[2])),{})[d['clip']]=d
shown=lambda d: str(d.get('subtitle','unknown')).strip().lower().strip('."')!='unknown'
tail=lambda n,k,p: sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
rows=[]; 
for (m,c,r),a in sorted(A.items()):
    s=[x for x in sig if x in a]; ok=[x for x in s if a[x]['pick'].strip()[:1]==key[x]['right']]; z=[x for x in non if x in a]
    rows.append(dict(model=m,condition=c,run=r,signal_clips_answered=len(s),signal_clips_total=len(sig),right=len(ok),percent=round(100*len(ok)/len(s),1),complete=len(s)==len(sig),p_vs_52=round(tail(len(s),len(ok),.52),4),p_vs_25=round(tail(len(s),len(ok),.25),6),subtitles_printed=sum(shown(a[x]) for x in s) if c!='words' else '',subtitles_right=sum(shown(a[x]) and x in ok for x in s) if c!='words' else '',no_signal_answered=len(z),no_signal_given_subtitle=sum(shown(a[x]) for x in z)))
with open('results.csv','w') as f: w=csv.DictWriter(f,rows[0]); w.writeheader(); w.writerows(rows)
hit=lambda m,c: {x:[int(A[m,c,r][x]['pick'].strip()[:1]==key[x]['right']) for r in (1,2) if x in A.get((m,c,r),{})] for x in sig}
def boot(h,h2=None,n=20000):
    # resample STUDIES, then keep each clip's runs together: clips from one paper are not independent
    g={}
    for x in sig: g.setdefault(key[x]['src'].split('.')[0],[]).append(x)
    ks=list(g); R=random.Random(1); v=[]
    for _ in range(n):
        xs=[x for k in R.choices(ks,k=len(ks)) for x in g[k]]; f=lambda q: sum(sum(q[x])/len(q[x]) for x in xs)/len(xs)
        v.append(f(h)-(f(h2) if h2 else 0))
    v.sort(); return [round(100*v[int(n*.025)]),round(100*v[int(n*.975)])]
N={'signal_clips':len(sig),'studies':len({key[x]['src'].split('.')[0] for x in sig})}
o,c=hit('astra','open'),hit('astra','covered')
if all(len(v)==2 for q in(o,c) for v in q.values()):
    mean=lambda q: sum(sum(v)/2 for v in q.values()); N.update(open_mean=mean(o),covered_mean=mean(c),open_range_pct=boot(o),covered_range_pct=boot(c),difference_range_pct=boot(o,c),
      clips_lost=[x for x in sig if sum(o[x])>sum(c[x])],clips_gained=[x for x in sig if sum(o[x])<sum(c[x])])
from collections import Counter
N['always_most_common']=Counter(key[x]['answer'] for x in sig).most_common(1)[0]
json.dump(N,open('numbers.json','w'),indent=1); print(json.dumps(N,indent=1))
for r in rows: print(r['model'],r['condition'],r['run'],f"{r['right']}/{r['signal_clips_answered']}",'printed',r['subtitles_printed'],'right',r['subtitles_right'],'| no-signal with words',f"{r['no_signal_given_subtitle']}/{r['no_signal_answered']}")
