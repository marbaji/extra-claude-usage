import json,re,sys
sys.path.insert(0,'code');from pairs import STOP
K={k['id']:k for k in json.load(open('test/key.json'))}
def norm(s): return [w for w in (x.lower().strip("'") for x in re.findall(r"[A-Za-z0-9'$]+",s.replace('’',"'"))) if w]
def st(w):
    for e in ("'s",'ing','ed','s'):
        if w.endswith(e) and len(w)-len(e)>=3: return w[:-len(e)]
    return w
def hits(i,text):
    g=[st(w) for w in norm(text)];n=[]
    for w in K[i]['content']:
        if st(w) in g: g.remove(st(w));n.append(w)
    return n
def score(ans,which,show=False):
    tot=hit=0
    for i,k in K.items():
        if k['set']!=which: continue
        h=hits(i,ans.get(i,''));tot+=len(k['content']);hit+=len(h)
        if show: print(f"  {i} key[{k['key']}] heard[{ans.get(i,'')}] {len(h)}/{len(k['content'])}")
    return hit,tot
def phrase(text):
    g=norm(text);return len(g)>=2 and any(w not in STOP for w in g)
