from namepiece import *;sys.argv=['x','base','.6','film_v1'];import filmread as FR
L,LF=loadlib();O={}
def cost(e,T):
    q=feat(e[:,[0,2]],T);return np.array([dtw(1-q@F.T)[0] for F in LF])
def rk(c,ok):o=np.argsort(c);r=[int(np.flatnonzero(o==i)[0])+1 for i in range(len(L)) if ok(L[i])];return sorted(r),L[o[0]][0].split()[-1]+' '+L[o[0]][1][:30]
D={'taught, shots 3-9':('film_padCh',range(3,10),isHR),'untaught, shots 1-2':('pad_v1',(1,2),is53)}
for n,(d,ss,ok) in D.items():
    for z in(-6,-5,-4,-3,-2,-1,1,2,3,4,5,6):
        C=[]
        for s in ss:
            a,b=FR.SH[f'P{s}'][1:];e=np.load(f'{ROOT}/runs/{d}/n_P{s}.npy').copy();e[:,2]+=z;e=e[(e[:,2]>=21)&(e[:,2]<=108)];C.append(cost(e,b-a))
        O[f'{n} moved {z}']=r=rk(np.mean(C,0),ok);print(n,'moved',z,'keys: right piece ranked',r[0],'first:',r[1],flush=True)
for n,d,ss in(('Rubinstein untaught, 5 shots','film_v1','ABCDE'),('Rubinstein taught, shots 1 2 5','film_rubCD','ABE'),('Detour untaught, 2 shots','film_v1','FG')):
    C=[cost(np.load(f'{ROOT}/runs/{d}/n_{s}.npy'),FR.SH[s][2]-FR.SH[s][1]) for s in ss];c=np.mean(C,0);print(n,rk(c,is53),[L[i][0].split()[-1]+' '+L[i][1][:30]+f' {c[i]:.3f}' for i in np.argsort(c)[:4]]);O[n]=rk(c,is53)
print('Brahms waltzes in library:',[l[1] for l in L if 'Brahms' in l[0] and ('39' in l[1] or 'Waltz' in l[1])][:5],'different pieces (by title):',len({(l[0],l[1]) for l in L}))
json.dump(O,open(f'{ROOT}/runs/naming_control.json','w'))
