from geom import *;from scipy.optimize import least_squares,minimize
S='SCRATCH';ww=800/52
E=[2,5,9,12,16,19,23,26,30,33,37,40,44,47]   # white-key edge at B|C and E|F, from B0|C1 up to E7|F7
V=dict(Q3=dict(far=[(262,125),(316,150),(395,195),(452,228),(545,270),(625,308),(725,365),(790,402),(905,462),(995,515),(1130,585),(1235,645),(1390,732),(1505,795)],
 near=[(165,160),(218,188),(298,240),(355,275),(450,325),None,(615,430),None,(790,525),(895,580),(1025,655),(1130,715),(1275,805),(1395,875)],front=[(75,180),(240,288),(460,425),(900,700),(1400,1017)]),
 Q1=dict(far=[(55,320),(145,333),(265,352),(358,364),(483,384),(575,397),(702,416),(797,431),(927,450),(1020,463),(1152,486),(1250,498),(1385,519),(1480,534)],
 near=[(20,425),(107,433),(231,455),(325,468),(452,487),(548,502),None,None,(905,557),(1003,572),(1140,592),(1240,607),(1376,628),(1478,645)],front=[(20,487),(115,503),(740,605),(1100,662),(1520,728)]))
T=cv2.GaussianBlur(template(),(0,0),2);t=(template()*255).astype(np.uint8);out=[]
def pr(M,p):p=np.array(p,float);q=np.c_[p,np.ones(len(p))]@M.T;return q[:,:2]/q[:,2:]
for s,v in V.items():
    g=cv2.cvtColor(cv2.imread(f'{ROOT}/runs/filmmed_{s}.png'),6).astype(np.float32);sc=1/1.6;X=np.array(E)*ww
    f=np.array(v['far'])*sc;ni=[i for i,p in enumerate(v['near']) if p];n=np.array([v['near'][i] for i in ni])*sc;fr=np.array(v['front'])*sc
    M0,_=cv2.findHomography(np.r_[f,n],np.r_[np.c_[X,np.full(len(X),5.)],np.c_[X[ni],np.full(len(ni),62.7)]])
    def res(m):M=np.r_[m,1].reshape(3,3);return np.r_[pr(M,f)[:,0]-X,(pr(M,n)-np.c_[X[ni],np.full(len(ni),62.7)]).ravel(),pr(M,fr)[:,1]-98]
    r=least_squares(res,(M0/M0[2,2]).ravel()[:8],loss='soft_l1',x_scale='jac',max_nfev=4000);M=np.r_[r.x,1].reshape(3,3);print(s,'worst residual px',np.abs(res(r.x)).max().round(1),'median',np.median(np.abs(res(r.x))).round(2))
    c0=pr(np.linalg.inv(M),[(0,0),(800,0),(800,98),(0,98)])
    sat=np.clip(g,0,200)
    def cost(p,full=False):
        z=cv2.GaussianBlur(cv2.warpPerspective(sat,H(p.reshape(4,2)),(800,98)),(0,0),1.5);o=[]
        for x in range(0,800,80):
            a=z[30:92,x:x+80];b=T[30:92,x:x+80];a=a-a.mean();b=b-b.mean();o.append((a*b).sum()/(np.sqrt((a*a).sum()*(b*b).sum())+1e-3))
        return np.round(o,2) if full else -np.mean(sorted(o)[2:])+.002*np.mean((p-c0.ravel())**2)
    best=None;R=np.random.default_rng(0)
    for k in range(8):
        q=c0.ravel()+(R.normal(0,1.5,8) if k else 0);z=minimize(cost,q,method='Nelder-Mead',options=dict(maxiter=900,initial_simplex=np.vstack([q]+[q+1.5*e for e in np.eye(8)])))
        if best is None or z.fun<best.fun:best=z
    print(' start',cost(c0.ravel(),True),'\n fit  ',cost(best.x,True));M2=H(best.x.reshape(4,2));np.save(f'{ROOT}/runs/film_gimpel_{s}_M.npy',M2)
    w=lambda M,q:np.clip(cv2.warpPerspective(cv2.cvtColor(cv2.imread(f'{ROOT}/runs/filmmed_{q}.png'),6),M,(800,144))*.9,0,255).astype(np.uint8);out+=[t,w(M2,s)]+([w(M2,'Q2')] if s=='Q3' else [])
cv2.imwrite(S+'/gg.png',cv2.resize(np.vstack(out),None,fx=2,fy=2))
