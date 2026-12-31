import sys,json,re,os;W='MODELDIR/out'
from reader import *
key_=np.load(f'{ROOT}/runs/models_key_X.npy');N={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def parse(t):
    for m in reversed([m.start() for m in re.finditer(r'\{\s*"X"',t)]):
        try:return json.JSONDecoder().raw_decode(t[m:])[0]
        except Exception:pass
def notes_(l):
    o=[]
    for t,k in l:
        m=re.match(r'([A-G]#?)(-?\d)',k);o.append([t,t+.1,N[m[1]]+12*(int(m[2])+1),64])
    return np.array(o,float).reshape(-1,4)
for f in sorted(os.listdir(W)):
    if not re.match(r'(opus|astra|carbon)-\d\.(json|txt)$',f) or not os.path.getsize(f'{W}/{f}'):continue
    t=open(f'{W}/{f}').read();u=''
    if f.endswith('json'):j=json.loads(t);t=j.get('result','');u=f"turns {j.get('num_turns')} min {j.get('duration_ms',0)/6e4:.0f}"
    a=parse(t)
    if not a:print(f,'no answer',t[-300:]);continue
    e=notes_(a['X']);b=max((score(key_,e+np.array([z,z,0,0]))['f1'],round(float(z),2)) for z in np.arange(-.2,.21,.02));print(f,u,'X',score(key_,e),'at 0.05',score(key_,e,.05)['f1'],'best with slip',b,'| guess',guess(key_),'| invented in Y',len(a['Y']),'| Z',a['Z'],a.get('Z_reason','')[:300])
