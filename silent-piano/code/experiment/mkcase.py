import sys;sys.argv=['x','base','.6','film_v1']
from filmread import *
W='MODELDIR/case'
def put(n,x,step):
    v=cv2.VideoWriter(f'{W}/clip_{n}.mp4',cv2.VideoWriter_fourcc(*'mp4v'),25,(800,144));[v.write(cv2.cvtColor(f,cv2.COLOR_GRAY2BGR)) for f in x];v.release();np.save(f'{W}/clip_{n}.npy',x)
    T=[]
    for i in range(0,len(x),step):
        f=np.zeros((160,800),np.uint8);f[16:]=x[i];cv2.putText(f,f'clip {n}  t={i/25:.2f}s',(4,12),0,.42,255,1);T.append(f)
    for j in range(0,len(T),12):cv2.imwrite(f'{W}/img_{n}_{j//12:02d}.png',cv2.resize(np.vstack(T[j:j+12]),None,fx=1.6,fy=1.6))
q=np.load(f'{ROOT}/runs/key/mozart.npy');R={r['piece']:r for r in __import__('csv').DictReader(open(f'{ROOT}/runs/exam_v1/results.csv')) if r['test']=='angle' and r['view']=='left'}
f0=250;s=float(R['mozart']['shift']);x=stretch(load('mozart','left'));put('X',x[f0:f0+125],2)
k=q-[f0/25*.999+s]*2+[0,0] if False else None
t=q.copy();t[:,:2]=(t[:,:2]-s)/.999-f0/25;t=t[(t[:,0]>=0)&(t[:,0]<5)];np.save(f'{ROOT}/runs/models_key_X.npy',t);print('X notes',len(t))
s=float(R['chopin']['shift']);a=int((102.35-s)/.999*25);y=stretch(load('chopin','left'))[a:a+62];put('Y',y,2);c=np.load(f'{ROOT}/runs/key/chopin.npy');print('Y new notes inside:',((c[:,0]>102.35)&(c[:,0]<104.83)).sum())
put('Z',stretch(film_strip('P6')),5)
e=np.load(f'{ROOT}/runs/exam_v1/n_mozart_left.npy');e[:,:2]=(e[:,:2]-float(R['mozart']['shift']))/.999-f0/25;e=e[(e[:,0]>=0)&(e[:,0]<5)];print('specialist on X',score(t,e),'guess',guess(t))
