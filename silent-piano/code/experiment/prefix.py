from namepiece import *
L,LF=loadlib();s=sys.argv[1];T=float(sys.argv[2]);e=np.load(f'{ROOT}/runs/pad_v1/n_{s}.npy');ok=isHR if s>'P2' else is53;O=[]
for t in np.arange(3,T+.01,1.):
    q=e[e[:,0]<t];r=search(q,t,LF);seen=[];
    for c,i,_ in r:
        n=(L[i][0].split('/')[0].strip(),L[i][1])
        if n[0] not in [z[0]+z[1][:12] for z in seen] and (n[0],n[1][:14]) not in [(z[0],z[1][:14]) for z in seen]:seen.append((n[0],n[1],c))
        if len(seen)==4:break
    rk=min(k+1 for k,(c,i,_) in enumerate(r) if ok(L[i]));O.append(dict(t=float(t),n=len(q),rank=rk,top=seen));print(t,len(q),'rank of right piece',rk,[(a.split()[-1],b[:26],round(c,3)) for a,b,c in seen[:3]],flush=True)
json.dump(O,open(f'{ROOT}/runs/prefix_{s}.json','w'))
