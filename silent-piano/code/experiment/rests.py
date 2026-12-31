from reader import *
for c in CL:
    t=truth(c);on=np.sort(t[:,0]);n=int(cv2.VideoCapture(path(c,'top')).get(7))/59.94
    g=np.diff(np.r_[0,on,n]);i=np.argsort(-g)[:4];print(c,f'{n:.1f}s','longest gaps without a new note:',[(round(float(np.r_[0,on][k]),1),round(float(g[k]),1)) for k in i],'last key up',round(t[:,1].max(),1))
