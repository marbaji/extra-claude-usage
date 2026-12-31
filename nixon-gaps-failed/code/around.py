# positive control: share of printed content words within 12 words of the gap that the recogniser also wrote anywhere in the clip
import json,sys,glob;sys.path.insert(0,'code');from score import *
K={k['id']:k for k in json.load(open('test/key.json'))}
for f in sorted(glob.glob('out/hear/*.json')):
    r=json.load(open(f));h=t=0
    for i,v in r.items():
        if i in K and i.startswith(sys.argv[1]):
            g=[st(w) for w in norm(v['all'])]
            for w in K[i]['pre'][-12:]+K[i]['post'][:12]:
                if w in STOP or w=='gap': continue
                t+=1
                if st(w) in g: g.remove(st(w));h+=1
    if t: print(f.split('/')[-1],'printed words around the gap also heard',h,'/',t,round(h/t,2))
