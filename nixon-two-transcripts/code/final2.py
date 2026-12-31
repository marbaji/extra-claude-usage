import json,sys,random,collections;sys.path.insert(0,'code');from ana2 import R,S;from tune2 import decide
W={m:{} for m in('cohere','parakeet')}
for m in W:
    for p in('T','FT','D','FD'): W[m].update(json.load(open(f'out/wit-{m}-{p}.json')))
def votes(i,k): return dict(whisper=decide(R[i][k],0,2,2),cohere=W['cohere'][i][k][0],parakeet=W['parakeet'][i][k][0])
def pick(i,k):
    v=list(votes(i,k).values());a,b=v.count('A'),v.count('B');return None if a==b else 'A' if a>b else 'B'
r=lambda f:(lambda t:json.loads(t[t.index('{'):t.rindex('}')+1]))(open(f).read())
PO={};
for pre in('','more_'):
    o=json.load(open(f'test2/{pre}print_order.json'));p=r(f'test2/{pre}print_astra.txt');PO.update({k:p['P'+k[1:]]==v for k,v in o.items()})
if __name__=='__main__':
    Wh=json.load(open('test2/where.json'))
    for t,f in(('D','FD'),('T','FT')):
        I=[i for i in Wh if i.startswith(t)];G=[i for i in Wh if i.startswith(f)];assert all(i in R for i in I+G)
        c={i:pick(i,'real') for i in I};q=[i for i in I if c[i]];n=len(q);k=sum(c[i]=='A' for i in q);fk=[i for i in G if pick(i,'real')];sw=[i for i in I if pick(i,'swap')]
        print(f"\n== {'PRACTICE' if t=='D' else 'TEST'}: disputes {len(I)}; confident {n}; right {k} = {k/n:.0%} | print-only on the same {sum(PO[i] for i in q)}/{n} = {sum(PO[i] for i in q)/n:.0%} | fakes {len(fk)}/{len(G)} | wrong sound {len(sw)}/{len(I)}")
        by=collections.defaultdict(list);[by[S[i]['conv']].append(i) for i in q];random.seed(4);b=[]
        for _ in range(20000):
            s=[i for z in random.choices(list(by),k=len(by)) for i in by[z]];b.append(sum(c[i]=='A' for i in s)/len(s))
        b.sort();print('95% range, whole conversations resampled',round(b[500],2),round(b[19500],2));print({z:f"{sum(c[i]=='A' for i in v)}/{len(v)}" for z,v in by.items()})
        ln=lambda i:len(S[i]['official'])-len(S[i]['wh']);
        for nm,h in(('official longer',lambda i:ln(i)>1),('about equal',lambda i:abs(ln(i))<=1),('official shorter',lambda i:ln(i)<-1)): z=[i for i in q if h(i)];print('  ',nm,sum(c[i]=='A' for i in z),'/',len(z))
        for m in('whisper','cohere','parakeet'): v=[votes(i,'real')[m] for i in I];print('  ',m,'alone',v.count('A'),'right',v.count('B'),'wrong')
        print('   votes for it 1/2/3:',[(sum(c[i]=='A' for i in z),len(z)) for z in [[i for i in q if list(votes(i,'real').values()).count(c[i])==j] for j in(1,2,3)]])
        print('   sided with the White House:');[print('     ',i,S[i]['conv'],'...',' '.join(S[i]['pre'][-6:]),'[[',S[i]['official'],'//',S[i]['wh'],']]',' '.join(S[i]['post'][:4]),{a:b for a,b in votes(i,'real').items() if b}) for i in q if c[i]=='B'];print('   fakes chosen:',[(S[i]['truth'],S[i]['a'],S[i]['b'],pick(i,'real')) for i in fk],'wrong-sound choices:',[(i,S[i]['official'],S[i]['wh'],pick(i,'swap')) for i in sw])
