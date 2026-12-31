"""build_open.py: 25 clips under neutral random names, plus covered versions. Ape clips are the tested ones, copied; elephants are cut, cropped and banded here."""
import json,os,shutil,random,subprocess,glob
from PIL import Image,ImageDraw
O='openended-2026-12-31/clips'; os.makedirs(O); K=json.load(open('test-2026-12-30b/key.json')); I={i['id']:i for i in json.load(open('items-2026-12-30c.json'))['items']}
E={'e2':(2,36.8,1.7,'1920:530:0:330',None,(.24,0,.6,1)),'e3':(3,7.1,8.6,'1920:1080:0:0',(90,762,1420,940),(.5,0,1,1)),'e4':(4,12.6,22.0,'1920:610:0:250',None,(0,0,.54,1)),'e5':(5,9.6,20.4,'1920:860:0:0',None,(.26,0,.7,.78))}
src=[c for c in K if c!='clip_11']+list(E); r=random.SystemRandom(); ids=r.sample([f'{a}{b}' for a in 'bdfghjkmnprstvz' for b in range(10,99)],len(src)); key={}
def sheet(d):
    ims=[Image.open(x).convert('RGB') for x in sorted(glob.glob(d+'/frame_*.jpg'))]; w=400;h=int(ims[0].height*w/ims[0].width); S=Image.new('RGB',(w*5,h*-(-len(ims)//5)))
    for k,m in enumerate(ims): S.paste(m.resize((w,h)),((k%5)*w,(k//5)*h))
    S.save(d+'/sheet.jpg',quality=88)
FF=['ffmpeg','-v','error','-threads','1']
for c,n in zip(src,ids):
    d=f'{O}/{n}'
    if c in K:
        shutil.copytree(f'test-2026-12-30b/{c}',d)
        if K[c]['right']: shutil.copytree(f'test-2026-12-30b/{c}_covered',d+'_covered')
        key[n]=dict(old=c,species=I[c]['species'],category=K[c]['answer'],basis=K[c]['basis'])
    else:
        v,s,l,cr,band,box=E[c]; os.makedirs(d); os.makedirs(d+'_covered')
        vf=(f'drawbox=x={band[0]}:y={band[1]}:w={band[2]-band[0]}:h={band[3]-band[1]}:color=gray:t=fill,' if band else '')+f'crop={cr},format=yuv420p'
        subprocess.run(FF+['-ss',str(s),'-t',str(l),'-i',f'clips/raw/PMC13619774.2_10071_2026_2108_MOESM{v}_ESM.mp4','-an','-map_metadata','-1','-vf',vf,'-c:v','libx264','-threads','1','-crf','18','-preset','veryfast',d+'/clip.mp4'],check=True,stdin=subprocess.DEVNULL)
        x0,y0,x1,y1=box; subprocess.run(FF+['-i',d+'/clip.mp4','-vf',f'drawbox=x=iw*{x0}:y=ih*{y0}:w=iw*{x1-x0}:h=ih*{y1-y0}:color=gray:t=fill','-map_metadata','-1','-c:v','libx264','-threads','1','-crf','18','-preset','veryfast',d+'_covered/clip.mp4'],check=True,stdin=subprocess.DEVNULL)
        fps=min(5,30/l)
        for dd in (d,d+'_covered'):
            subprocess.run(FF+['-i',dd+'/clip.mp4','-vf',f'fps={fps:.4f},format=yuvj420p','-strict','unofficial','-q:v','3',dd+'/t%03d.jpg'],check=True,stdin=subprocess.DEVNULL)
            for k,f in enumerate(sorted(glob.glob(dd+'/t*.jpg'))): os.rename(f,f'{dd}/frame_{k+1:02d}_at_{k/fps:05.2f}s.jpg')
            sheet(dd)
        key[n]=dict(old=c,species='African savannah elephant',category='AWAY',basis='goal printed on the source video: move away')
json.dump(key,open('openended-2026-12-31/key.json','w'),indent=1); print(len(key))
