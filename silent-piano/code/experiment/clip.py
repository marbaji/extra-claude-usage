"""Vertical clip. Everything drawn comes from saved outputs: runs/pad_v1 (reading) and runs/prefix_P5.json (live ranking)."""
import sys,subprocess,json,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT='WORKDIR';OUT=sys.argv[1]
A0,T1,T2=848.2,14.,10.;F=30;W,Ht=1080,1920;BG=(16,15,13);INK=(243,238,228);DIM=(150,143,130);AMB=(255,178,62)
ft=lambda s,b=True:ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',s,index=0 if b else 5)
M=np.load(ROOT+'/runs/film_moonlight_M.npy');Mi=np.linalg.inv(M);e=np.load(ROOT+'/runs/pad_v1/n_P5.npy');R=json.load(open(ROOT+'/runs/prefix_P5.json'));P=np.load(ROOT+'/runs/pad_v1/p_P5.npy')
NM='C C# D D# E F F# G G# A A# B'.split();BL={1,4,6,9,11};SHf={1:.13,4:-.13,6:.13,9:-.16,11:0.};ww=800/52
def poly(k):
    w=sum(1 for i in range(k) if i%12 not in BL);x0,x1,y0,y1=((w+SHf[k%12]*.9-.29)*ww,(w+SHf[k%12]*.9+.29)*ww,8,62) if k%12 in BL else (w*ww,(w+1)*ww,62,98)
    q=np.c_[[x0,x1,x1,x0],[y0,y0,y1,y1],np.ones(4)]@Mi.T;return q[:,:2]/q[:,2:]
CX,CY,CW,CH=10,4,700,472;SX,SY=1080/CW,810/CH;FY=430   # crop of the 720x480 frame, shown at 4:3
def end(n):   # key lights until the reader's own hold signal drops
    i=int(n[0]*25);k=int(n[2])-21
    while i<len(P)-1 and i<n[0]*25+20 and (P[i,1,k]>.5 or i<n[0]*25+4):i+=1
    return i/25
N=[(n[0],max(end(n),n[0]+.22),int(n[2])) for n in e]
cap=cv2.VideoCapture(ROOT+'/data/films/moonlight.mp4');cap.set(0,A0*1000);FR=[]
while len(FR)<(max(T1,T2)+1)*30:
    ok,x=cap.read();FR.append((cap.get(0)/1000-A0,x))
ts=np.array([t for t,_ in FR])
def frame(t):return FR[max(0,int(np.searchsorted(ts,t,'right'))-1)][1]
def footage(t,draw=True,dim=1.):
    x=frame(t)[CY:CY+CH,CX:CX+CW];x=cv2.cvtColor(cv2.resize(x,(1080,810),interpolation=cv2.INTER_CUBIC),4).astype(np.float32);x=np.clip((x-18)*1.35,0,255)*dim;im=Image.fromarray(np.clip(x,0,255).astype(np.uint8))
    if draw:
        o=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(o);act=[n for n in N if n[0]<=t<n[1]+.15]
        for a,b,p in act:
            q=(poly(p-21)-[CX,CY])*[SX,SY];f=1. if t<b else max(0,1-(t-b)/.15);d.polygon([tuple(z) for z in q],fill=AMB+(int(150*f),),outline=AMB+(int(255*f),))
            if t-a<.55:   # a line from the key to its name, along the key, away from the player
                g=1-max(0,(t-a-.35)/.2);b0=q[:2].mean(0);u=q[:2].mean(0)-q[2:].mean(0);u/=np.linalg.norm(u);far=b0+u*(95+(p%3)*58);d.line([tuple(b0),tuple(far)],fill=AMB+(int(230*g),),width=4);s=NM[p%12]+str(p//12-1);w=d.textlength(s,font=ft(34));d.rounded_rectangle([far[0]-w/2-10,far[1]-46,far[0]+w/2+10,far[1]-2],9,fill=(16,15,13,int(225*g)));d.text((far[0]-w/2,far[1]-46),s,font=ft(34),fill=AMB+(int(255*g),))
        im=Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
    return im
def short(a,b):
    a=a.split()[-1];b=b.replace('"','').replace(' in C-sharp Minor, S. 244/2','');b=b.split(',')[0];return a,(b[:30]+'…' if len(b)>31 else b)
def center(d,y,s,f,c=INK):d.text(((W-d.textlength(s,font=f))/2,y),s,font=f,fill=c)
def page(kind,t):
    im=Image.new('RGB',(W,Ht),BG);d=ImageDraw.Draw(im)
    cred='Film: Moonlight Sonata (1937), Ignacy Paderewski. Keys lit by a note-reading AI that sees only the picture.'
    d.text((60,1858),cred,font=ft(20,False),fill=DIM)
    if kind=='title':
        im.paste(footage(0,False,.55),(0,FY));d=ImageDraw.Draw(im);d.text((60,120),'1937. The sound is off.',font=ft(76),fill=INK);d.text((60,222),'Can an AI tell what',font=ft(76),fill=INK);d.text((60,312),'he is playing?',font=ft(76),fill=AMB)
    if kind=='read':
        im.paste(footage(t),(0,FY));d=ImageDraw.Draw(im);d.text((60,150),'Sound off',font=ft(76),fill=INK);n=sum(1 for z in N if z[0]<=t);d.text((60,262),f'{n} notes read from his fingers',font=ft(48),fill=DIM)
        d.text((60,1290),'Closest of 1,276 piano recordings',font=ft(42),fill=DIM);r=[z for z in R if z['t']<=t]
        if not r:d.text((60,1380),'watching…',font=ft(56),fill=DIM)
        else:
            z=r[-1]
            for i,(a,b,c) in enumerate(z['top'][:3]):
                a,b=short(a,b);y=1370+i*150;L=max(.02,(.62-c)/.16);col=AMB if i==0 else DIM;d.text((60,y),f'{i+1}  {a}: {b}',font=ft(48 if i==0 else 42),fill=INK if i==0 else DIM);d.rounded_rectangle([60,y+70,60+int(960*min(1,L)),y+88],9,fill=col)
    if kind=='name':
        im.paste(footage(T1,True,.45),(0,FY));d=ImageDraw.Draw(im);d.text((60,150),'Its answer:',font=ft(60),fill=DIM);d.text((60,1300),'Liszt',font=ft(120),fill=AMB);d.text((60,1450),'Hungarian Rhapsody',font=ft(84),fill=INK);d.text((60,1550),'No. 2',font=ft(84),fill=INK);d.text((60,1690),'first of 1,276 recordings',font=ft(48),fill=DIM)
    if kind=='sound':
        im.paste(footage(t),(0,FY));d=ImageDraw.Draw(im);d.text((60,150),'Sound on',font=ft(76),fill=AMB);d.text((60,262),'Is it right? Listen.',font=ft(48),fill=DIM);d.text((60,1310),'Liszt, Hungarian Rhapsody No. 2',font=ft(56),fill=INK);d.text((60,1410),'You know it from Tom and Jerry.',font=ft(46),fill=DIM)
    if kind=='end':
        d.multiline_text((60,1660),'Both pieces were in its library. With only a rearranged Liszt\nin there: 4 of 9. On Rubinstein’s 1947 film it failed.',font=ft(32,False),fill=DIM,spacing=10)
        for i,(a,b) in enumerate((('7 of 9','silent shots of his hands: right piece first.\nThis AI had never been shown a film.'),('9 of 14','silent clips named by a general AI model,\nwith no library to search'),('4 in 10','single notes right. It misreads a lot,\nbut the pattern gives the piece away'))):
            y=260+i*430;d.text((60,y),a,font=ft(120),fill=AMB if i<2 else INK);d.multiline_text((60,y+160),b,font=ft(46),fill=DIM,spacing=8)
    return im
PH=[('title',2.8),('read',T1),('name',2.8),('sound',T2),('end',5.)]
if __name__=='__main__':
    if len(sys.argv)>2:
        ims=[page(k,t) for k,t in(('title',0),('read',5.2),('read',12.4),('name',0),('sound',6.),('end',0))];s=Image.new('RGB',(W*3,Ht*2));[s.paste(i,((j%3)*W,(j//3)*Ht)) for j,i in enumerate(ims)];s.resize((1620,1920)).save(OUT);sys.exit()
    t0=PH[0][1]+T1+PH[2][1];tot=sum(x for _,x in PH)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{Ht}','-r',str(F),'-i','-','-ss',str(A0),'-t',str(T2),'-i',ROOT+'/data/films/moonlight.mp4','-filter_complex',f'[1:a]afade=t=in:d=0.15,afade=t=out:st={T2-.5}:d=0.5,loudnorm=I=-16,adelay={int(t0*1000)}:all=1,apad=whole_dur={tot}[a]','-map','0:v','-map','[a]','-t',str(tot),'-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for k,D in PH:
        still=page(k,0).tobytes() if k in('title','name','end') else None
        for i in range(int(D*F)):ff.stdin.write(still or page(k,i/F).tobytes())
    ff.stdin.close();print('exit',ff.wait(),tot)
