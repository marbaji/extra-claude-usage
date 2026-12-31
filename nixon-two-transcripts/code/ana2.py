import json,sys
S={x['id']:x for x in json.load(open('test2/key.json'))+json.load(open('test2/fakes.json'))}
import glob
R={}
for f in glob.glob('out/ref-*.json'): R.update(json.load(open(f)))
if __name__=='__main__':
    P=sys.argv[1]
    for k in('real','swap'):
        d=[(i,r[k]) for i,r in R.items() if i.startswith(P)]
        n=len(d);raw=sum(q['A']>q['B'] for _,q in d);s=sum(q['A']-q['sA']>q['B']-q['sB'] for _,q in d);sil=sum(q['sA']>q['sB'] for _,q in d)
        print(P,k,'n',n,'official chosen: raw',raw,'minus silence',s,'| silence alone',sil)
    if '-v' in sys.argv:
        for i,r in R.items():
            if i.startswith(P):
                q=r['real'];x=S[i];print(i,'|',x.get('official') or x['a'],'//',x.get('wh') or x['b'],'| raw',round(q['A']-q['B'],1),'net',round(q['A']-q['sA']-q['B']+q['sB'],1),'| free',q['free_text'],'better than best by',round(q['free']-max(q['A'],q['B']),1))
