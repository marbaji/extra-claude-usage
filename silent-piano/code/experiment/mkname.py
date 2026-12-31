import sys;sys.argv=['x','base','.6','film_v1']
from filmread import *
W='MODELDIR/name'
def fl(x):return np.stack([cv2.warpAffine(i,np.float32([[-1,0,49*800/52],[0,1,0]]),(800,144),borderValue=10) for i in x])
C={f'P{i}':stretch(film_strip(f'P{i}'))[:750] for i in(1,2,3,4,5,6,7,8,9)};C['C']=stretch(film_strip('C'))[:750]
for c in('bach','schubert','mozart','chopin'):C[c]=stretch(load(c,'left'))[125:750]
C['P6flip']=fl(C['P6']);C['mozartflip']=fl(C['mozart']);r=np.random.default_rng(99);I=r.permutation(len(C));M={}
for j,n in zip(I,C):
    d=f'{W}/c{j:02d}';os.makedirs(d,exist_ok=True);x=C[n];M[f'c{j:02d}']=n
    v=cv2.VideoWriter(f'{d}/clip.mp4',cv2.VideoWriter_fourcc(*'mp4v'),25,(800,144));[v.write(cv2.cvtColor(f,8)) for f in x];v.release();np.save(f'{d}/clip.npy',x);T=[]
    for i in range(0,len(x),5):f=np.zeros((160,800),np.uint8);f[16:]=x[i];cv2.putText(f,f't={i/25:.2f}s',(4,12),0,.42,255,1);T.append(f)
    for q in range(0,len(T),12):cv2.imwrite(f'{d}/img_{q//12:02d}.png',cv2.resize(np.vstack(T[q:q+12]),None,fx=1.6,fy=1.6))
json.dump(M,open(f'{ROOT}/runs/name_key.json','w'));print(M)
