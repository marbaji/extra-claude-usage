import json,sys,io,contextlib;sys.path.insert(0,'code');from tune2 import decide
J=lambda f:json.load(open(f));S={x['id']:x for x in J('test2/synth.json')+J('test2/scholars.json')};out={}
for p in 'WOM':
    R=J(f'out/ref-{p}.json');c,q=J(f'out/wit-cohere-{p}.json'),J(f'out/wit-parakeet-{p}.json')
    for i in R:
        v=[decide(R[i]['real'],0,2,2),c[i]['real'][0],q[i]['real'][0]];a,b=v.count('A'),v.count('B');out[i]=(None if a==b else 'A' if a>b else 'B',v)
    k=[out[i][0] for i in R];print({'W':'voice says White House wording','O':'voice says investigators wording','M':'real tape, places settled by Miller'}[p],len(k),'| chose investigators',k.count('A'),'| chose White House',k.count('B'),'| cannot tell',k.count(None))
    if p!='O':
        for i in R:
            if (p=='W' and out[i][0]!='B') or p=='M': print('   ',i,S[i]['official'],'//',S[i]['wh'],out[i])
json.dump(out,open('out/flip.json','w'),indent=1)
