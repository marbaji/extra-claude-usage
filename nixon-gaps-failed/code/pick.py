import json,sys;sys.path.insert(0,'code');from score import *
def pick(r,lam,thr,ml):
    f=lambda x:x['real']+lam*(x['real']-x['silent'])
    e=f(next(x for x in r if x['c']==''));c=[x for x in r if x['c'] and len(x['c'].split())<=ml]
    if not c: return ''
    b=max(c,key=f);return b['c'] if f(b)-e>thr else ''
if __name__=='__main__':
    R=json.load(open('out/prop-dev.json'));D={i:r for i,r in R.items() if i in K and i.startswith('DEV')};N={i:r for i,r in R.items() if i not in K}
    print('ceiling, best content words offered by any candidate:',sum(max(len(hits(i,x['c'])) for x in r) for i,r in D.items()),'/36 over',len(D),'gaps')
    print('exact phrase offered:',sum(any(norm(x['c'])==norm(K[i]['key']) for x in r) for i,r in D.items()))
    g=[]
    for l in(0,.25,.5,1,2,4):
        for t in(-5,0,3,6,10,15,20):
            for ml in(4,6,8):
                h=sum(len(hits(i,pick(r,l,t,ml))) for i,r in D.items());v=sum(phrase(pick(r,l,t,ml)) for r in N.values());g.append((h,-v,l,t,ml))
    g.sort(reverse=True);print('right, invented, lam, thr, maxwords; nothing-to-find clips',len(N));[print(' ',x[0],-x[1],x[2:]) for x in g[:6]]
    _,_,l,t,ml=g[0]
    for i,r in D.items(): print(i,'| key',K[i]['key'],'| picked',pick(r,l,t,ml))
