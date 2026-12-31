import json,sys,itertools;sys.path.insert(0,'code');from ana2 import R,S
def decide(q,a,b,c):
    raw=q['A']-q['B'];net=raw-(q['sA']-q['sB']);fr=q['free']-max(q['A'],q['B'])
    if fr>a or abs(net)<b or abs(raw)<c or raw*net<=0: return None
    return 'A' if raw>0 else 'B'
if __name__=='__main__':
    P={k:[(i,r) for i,r in R.items() if i.startswith(k)] for k in('D','FD')};g=[]
    for a,b,c in itertools.product((0,.5,1,2,3,99),(0,1,2,3,4,5,6),(0,1,2,3,4,5)):
        d=[decide(r['real'],a,b,c) for _,r in P['D']];w=[decide(r['swap'],a,b,c) for _,r in P['D']];f=[decide(r['real'],a,b,c) for _,r in P['FD']]
        n=sum(x is not None for x in d);k=sum(x=='A' for x in d)
        if n: g.append((k/n,n,sum(x is not None for x in f),len(f),sum(x is not None for x in w),len(w),(a,b,c)))
    ok=[x for x in g if x[2]<=.1*x[3] and x[4]<=.1*x[5]];ok.sort(key=lambda x:(-x[1],-x[0]))
    print('settings meeting both false-choice limits on practice:',len(ok));[print(f'  right {x[0]:.0%} of {x[1]} | fakes {x[2]}/{x[3]} wrong sound {x[4]}/{x[5]} | {x[6]}') for x in ok[:8]]
    g.sort(key=lambda x:-x[1]);print('loosest:',g[0]);[print('  ',x) for x in g if x[6] in((0,2,2),(1,2,2),(0,0,0),(0,3,0))]
