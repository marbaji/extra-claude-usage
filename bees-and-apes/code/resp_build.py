import json,os,random,subprocess,glob
from PIL import Image
W='response-2026-12-31'; O=W+'/clips'; os.makedirs(O); K=json.load(open('test-2026-12-30b/key.json')); I={i['id']:i for i in json.load(open('items-2026-12-30c.json'))['items']}
# clip: whole start, whole end, response-only start
T={'clip_04':(0,38.4,32),'clip_05':(6,58,50.5),'clip_06':(.9,20,4.3),'clip_08':(0,4.9,2.6),'clip_12':(0,6.8,1.1),'clip_13':(0,5.6,1.6),'clip_14':(0,10.25,7.3),'clip_15':(0,2.15,1.4),'clip_16':(0,5.55,4.35),'clip_18':(0,12,7.0),'clip_21':(22,54,37),'clip_17':(11.4,18.4,None),'clip_20':(13.5,26.4,None),'clip_22':(30,48,None)}
r=random.SystemRandom(); J=[(c,'whole',a,b) for c,(a,b,s) in T.items()]+[(c,'after',s,b) for c,(a,b,s) in T.items() if s is not None]; ids=r.sample([f'{x}{n}' for x in 'bcdfghjkmnpqrstvwxz' for n in range(10,99)],len(J)); key={}
FF=['ffmpeg','-v','error','-threads','1']
for (c,m,a,b),n in zip(J,ids):
    d=f'{O}/{n}'; os.makedirs(d); s=K[c]['src']; cr=I[c]['crop']; vf=(f'crop={cr},' if cr else '')+"scale='min(960,iw)':-2,format=yuv420p"
    src='clips/raw/'+s
    seek=['-i',src,'-ss',str(a)] if s.endswith('mpg') else ['-ss',str(a),'-i',src]
    if 'PMC11450076' in s: seek=['-hwaccel','videotoolbox']+seek
    subprocess.run(FF+seek+['-t',str(round(b-a,2)),'-an','-map_metadata','-1','-vf',vf,'-r','30' if 'PMC11450076' in s else '25','-c:v','libx264','-threads','1','-crf','18','-preset','veryfast',d+'/clip.mp4'],check=True,stdin=subprocess.DEVNULL)
    fps=min(5,36/(b-a)); subprocess.run(FF+['-i',d+'/clip.mp4','-vf',f'fps={fps:.4f},format=yuvj420p','-strict','unofficial','-q:v','3',d+'/t%03d.jpg'],check=True,stdin=subprocess.DEVNULL)
    for k,f in enumerate(sorted(glob.glob(d+'/t*.jpg'))): os.rename(f,f'{d}/frame_{k+1:02d}_at_{k/fps:05.2f}s.jpg')
    ims=[Image.open(x).convert('RGB') for x in sorted(glob.glob(d+'/frame_*.jpg'))]; w=360;h=int(ims[0].height*w/ims[0].width); S=Image.new('RGB',(w*6,h*-(-len(ims)//6)))
    for k,x in enumerate(ims): S.paste(x.resize((w,h)),((k%6)*w,(k//6)*h))
    S.save(d+'/sheet.jpg',quality=88); key[n]=dict(old=c,mode=m,species=I[c]['species'],category=K[c]['answer'],start=a,end=b,frames=len(ims))
json.dump(key,open(W+'/key.json','w'),indent=1); print({v['old']+' '+v['mode']:v['frames'] for v in key.values()})
