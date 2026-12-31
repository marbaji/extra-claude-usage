from geom import *;from scipy.optimize import least_squares
S='SCRATCH';ww=800/52;M0=np.load(ROOT+'/runs/film_carnegie_M.npy');Z=np.diag([4,1,1.])
n=np.array([1,2,3,4,5,6,7,8,9,12,14,16,19]);x=np.array([38,102,165,232,297,357,420,488,552,738,862,988,1178.])/4
f=lambda p,k:(p[0]+p[1]*k)/(1+p[2]*k)
r=least_squares(lambda p:f(p,n)-x,[0,16,0.]);print('worst line error px',np.abs(r.fun).max().round(2),'predicted treble end (seen at about 797-800):',f(r.x,52).round(1))
np.random.seed(0);print('treble end if one line is left out:',[round(float(f(least_squares(lambda p:f(p,np.delete(n,i))-np.delete(x,i),r.x).x,52)),1) for i in range(len(n))])
r2=least_squares(lambda p:np.r_[f(p,n)-x,f(p,52)-798.5],r.x);print('with the treble end added: worst error',np.abs(r2.fun).max().round(2))
p=r2.x
# strip x -> true key coordinate, exact inverse of a 1-D projective map, y untouched on the key-front line (y=98)
A=np.array([[1,0,-p[0]],[0,0,0],[-p[2],0,p[1]]],float);s0=1/(p[1]-p[2]*400)
K=np.array([[ww,0,-p[0]*ww],[0,0,0],[-p[2],0,p[1]]],float)
y0=98.;m=np.array([[ww,0,-p[0]*ww],[-p[2]*y0,p[1]-p[2]*400,p[2]*400*y0+0],[-p[2],0,p[1]]],float)
q=np.array([[[a,98.]] for a in x]);o=cv2.perspectiveTransform(q,m)[:,0];print('lines land on keys:',(o[:,0]/ww).round(2),'height kept',o[:,1].round(1)[[0,-1]])
M=m@M0;np.save(ROOT+'/runs/film_carnegie_M3.npy',M)
t=(template()*255).astype(np.uint8);g=lambda s:cv2.cvtColor(cv2.imread(f'{ROOT}/runs/filmmed_{s}.png'),6).astype(np.float32)
cv2.imwrite(S+'/ff3.png',cv2.resize(np.vstack([np.vstack([t[40:],np.clip(cv2.warpPerspective(g(s),M,(800,144))*1.9,0,255).astype(np.uint8)]) for s in 'EDB']),None,fx=2,fy=2))
