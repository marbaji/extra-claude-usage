from geom import *;from scipy.optimize import minimize
S='SCRATCH';ww=800/52
sh={1:.13,4:-.13,6:.13,9:-.16,11:0.};w=0;X={}
# semitones above A: 1=A#,4=C#,6=D#,9=F#,11=G#
for k in range(88):
    if k%12 in BL:X[k]=(w+sh[k%12]*.9)*ww
    else:w+=1
tip={1:(150,940),4:(210,900),6:(250,870),9:(305,830),11:(340,805),13:(375,780),16:(430,742),18:(465,715),21:(518,682),23:(548,658),25:(580,632),28:(628,600),30:(660,575),76:(1262,140),78:(1285,125),81:(1313,100),83:(1335,88),85:(1355,70)}
ln=lambda p,q:np.cross([*p,1.],[*q,1.])
meet=lambda a,b:(lambda z:z[:2]/z[2])(np.cross(a,b))
side=[((325,660),(465,712)),((1192,70),(1285,120)),((1270,15),(1355,65)),((108,808),(250,868))];L=np.array([ln(*s)/np.linalg.norm(ln(*s)[:2]) for s in side]);L[:,2]/=1000;v=np.linalg.svd(L)[2][-1];vp=v[:2]/v[2]*1000
front=ln((272,950),(1425,92));P=[];Q=[]
for k,t in tip.items():P+=[t,meet(ln(t,vp),front)];Q+=[(X[k],62.7),(X[k],98.)]
M,_=cv2.findHomography(np.float64(P)/2,np.float64(Q));o=cv2.perspectiveTransform(np.float64([P])/2,M)[0];print('vp',vp.round(),'worst px',np.abs(o-np.float64(Q)).max(0).round(1))
c0=cv2.perspectiveTransform(np.float64([[[0,0],[800,0],[800,98],[0,98]]]),np.linalg.inv(M))[0]
g=np.minimum.reduce([cv2.cvtColor(cv2.imread(f'{ROOT}/runs/filmmed_{s}.png'),6).astype(np.float32) for s in('P6','P4','P5')]);T=cv2.GaussianBlur(template(),(0,0),2);vis=cv2.warpPerspective(np.ones_like(g),M,(800,98))>.5
def cost(p,full=False):
    s=cv2.GaussianBlur(cv2.warpPerspective(g,H(p.reshape(4,2)),(800,98)),(0,0),1.5);o=[]
    for x in range(0,800,80):
        a=s[40:92,x:x+80];b=T[40:92,x:x+80];a=a-a.mean();b=b-b.mean();o.append((a*b).sum()/(np.sqrt((a*a).sum()*(b*b).sum())+1e-3))
    return np.round(o,2) if full else -np.mean(sorted(o)[1:])+.002*np.mean((p-c0.ravel())**2)
best=None;r=np.random.default_rng(0)
for t in range(10):
    q=c0.ravel()+(r.normal(0,1.5,8) if t else 0);z=minimize(cost,q,method='Nelder-Mead',options=dict(maxiter=900,initial_simplex=np.vstack([q]+[q+1.5*e for e in np.eye(8)])))
    if best is None or z.fun<best.fun:best=z
print('start',cost(c0.ravel(),True),'\nfit  ',cost(best.x,True));M2=H(best.x.reshape(4,2));np.save(ROOT+'/runs/film_moonlight_M.npy',M2)
t=(template()*255).astype(np.uint8);z=lambda M,s:np.clip(cv2.warpPerspective(cv2.cvtColor(cv2.imread(f'{ROOT}/runs/filmmed_{s}.png'),6),M,(800,144))*1.2,0,255).astype(np.uint8)
cv2.imwrite(S+'/pg.png',cv2.resize(np.vstack([t,z(M,'P6'),t,z(M2,'P6'),t,z(M2,'P1'),z(M2,'P9')]),None,fx=2,fy=2))
