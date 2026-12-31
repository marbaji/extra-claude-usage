"""Detour, 1945: key map from (a) 16 white-key separators on the front lip, (b) first three-group = F#1, (c) direction of depth."""
import numpy as np,cv2;from scipy.optimize import least_squares
from geom import template,ROOT
S='SCRATCH';ww=800/52
tx=np.array([125,187.5,250,309,365,417,467,513,558,600,640,680,718,757,795,828]);E=2+np.arange(16)
f=lambda p,m:p[0]-p[1]/(m+p[2])
for end in(None,1490):
    r=least_squares(lambda p:np.r_[f(p,E)-tx,[] if end is None else [(f(p,52)-end)]],[2300,60000,25]);print('end',end,'worst separator error px (enlarged)',np.abs(f(r.x,E)-tx).max().round(1),'treble end',f(r.x,52).round(0))
yf=lambda x:1132+(x-125)*(352-1132)/(1490-125);vp=(-6074,46)
line=lambda p,q:np.cross([*p,1.],[*q,1.])
def meet(a,b): z=np.cross(a,b);return z[:2]/z[2]
base=line((212,967),(1092,512));P=[];Q=[]
for e in(2,18,34,52):
    x=f(r.x,e);a=(x,yf(x));P+=[a,tuple(meet(line(a,vp),base))];Q+=[(e*ww,98.),(e*ww,62.7)]
M,_=cv2.findHomography(np.float64(P)/2.5,np.float64(Q));np.save(ROOT+'/runs/film_detour_M.npy',M)
img=cv2.resize(cv2.imread(S+'/dm.png'),(640,480));t=cv2.cvtColor((template()*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
cv2.imwrite(S+'/frect3.png',cv2.resize(np.vstack([t,cv2.warpPerspective(img,M,(800,144),flags=cv2.INTER_CUBIC)]),None,fx=2,fy=2))
