import json,random,math,os
assert not os.path.exists('key.json'); rnd=random.SystemRandom(); OLD=json.load(open('../round2/key.json')); K={}
def f(): return round(math.exp(rnd.uniform(math.log(.45),math.log(2.2))),3)
SUN={0:140.3,1:141.1,2:142.0,3:143.0,4:143.9}
names=['ash','elm','fir','oak','yew']; rnd.shuffle(names); mir=[0,0,0,1,1]; rnd.shuffle(mir)
for p,n in enumerate(names):
    g=f(); turn=rnd.randrange(20,341); s=rnd.randrange(360); c=(90-SUN[p])%360; c=-c if mir[p] else c; comb=round((c+turn)%360)
    K[n]=dict(stage='feeder',video='Record_2022-6-21_12-49-15_csi0.mp4',start=p*120,dur=118 if p==4 else 119,turn=turn,mirror=mir[p],told_sun=s,factor=g,told_k=round(700*g),true_sun=SUN[p],comb_angle=comb,answer=(comb+s)%360,true_m=230)
for n,k in OLD.items():
    if n=='yard_bo': continue
    g=f(); s=rnd.randrange(360); a=k['answer']
    K[n]=dict(stage='yard',video=k['video'],start=k['start'],dur=k['dur'],turn=k['turn'],mirror=k['mirror'],told_sun=s,factor=g,told_k=round(700*g),answer=None if a is None else (a-k['told_sun']+s)%360,**({'note':k['note']} if 'note' in k else {}))
for n in ('piece_a','piece_b'):
    g=f(); K[n]=dict(stage='tune',dur=119,told_sun=rnd.randrange(360),factor=g,told_k=round(700*g))
json.dump(K,open('key.json','w'),indent=1); print(len(K))
