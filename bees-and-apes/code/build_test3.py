"""build_test.py <items.json> <outdir>: cut, crop and strip each clip; write frames, a covered-animal version, options and key.
Every video call uses 2 threads. Audio is removed (the test is about movement). Metadata is stripped."""
import json,sys,os,subprocess,random,hashlib,glob
from PIL import Image,ImageDraw
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out)   # refuses to overwrite
M=spec['meanings']; rnd=random.Random(20261230)
ODIR=sys.argv[3]; OLD=json.load(open(ODIR+'/key.json'));
import shutil
key={}; sig=[i for i in spec['items'] if i['answer']!='NONE']
pos=[k%4 for k in range(len(spec['items']))]; rnd.shuffle(pos)
for it,p in zip(spec['items'],pos):
    d=f"{out}/{it['id']}"; c=d+'_covered'; os.makedirs(d); os.makedirs(c)
    vf=(f"crop={it['crop']}," if it.get('crop') else '')+"scale='min(960,iw)':-2,format=yuv420p"
    clip=d+'/clip.mp4'
    old=OLD.get(it['id'],{}); same=old.get('start')==it['start'] and old.get('end')==it['end']
    if same: shutil.copy(ODIR+'/'+it['id']+'/clip.mp4',clip)
    else: subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(it['start']),'-t',str(round(it['end']-it['start'],2)),'-i','clips/raw/'+it['src'],'-an','-map_metadata','-1','-vf',vf,'-c:v','libx264','-threads','1','-crf','18','-preset','fast',clip],check=True,stdin=subprocess.DEVNULL)
    dur=it['end']-it['start']; fps=min(5,30/dur)
    subprocess.run(['ffmpeg','-v','error','-threads','1','-i',clip,'-vf',f'fps={fps:.4f},format=yuvj420p','-strict','unofficial','-q:v','3',d+'/t%03d.jpg'],check=True,stdin=subprocess.DEVNULL)
    fr=sorted(glob.glob(d+'/t*.jpg'))
    for k,f in enumerate(fr):
        n=f'frame_{k+1:02d}_at_{k/fps:05.2f}s.jpg'; os.rename(f,d+'/'+n)
        im=Image.open(d+'/'+n).convert('RGB'); w,h=im.size; g=ImageDraw.Draw(im)
        x0,y0,x1,y1=it.get('mask',[0,0,0,0]); g.rectangle((x0*w,y0*h,x1*w,y1*h),fill=(128,128,128)); im.save(c+'/'+n,quality=90)
    x0,y0,x1,y1=it.get('mask',[0,0,0,0])
    if x1: subprocess.run(['ffmpeg','-v','error','-threads','1','-i',clip,'-vf',f'drawbox=x=iw*{x0}:y=ih*{y0}:w=iw*{x1-x0}:h=ih*{y1-y0}:color=gray:t=fill','-map_metadata','-1','-c:v','libx264','-threads','1','-crf','18','-preset','fast',c+'/clip.mp4'],check=True,stdin=subprocess.DEVNULL)
    # contact sheet
    ims=[Image.open(x).convert('RGB') for x in sorted(glob.glob(d+'/frame_*.jpg'))]; w=360; h=int(ims[0].height*w/ims[0].width); cols=6
    for dd in (d,c):
        ims=[Image.open(x).convert('RGB').resize((w,h)) for x in sorted(glob.glob(dd+'/frame_*.jpg'))]
        S=Image.new('RGB',(w*cols,h*-(-len(ims)//cols)))
        for k,m in enumerate(ims): S.paste(m,((k%cols)*w,(k//cols)*h))
        S.save(dd+'/sheet.jpg',quality=88)
    a=it['answer']; pool=[m for m in M if m!=a and m not in it.get('avoid',[])]
    if a=='NONE': opts=rnd.sample(pool,4); right=None
    else: opts=rnd.sample(pool,3); opts.insert(p,a); right='ABCD'[p]
    key[it['id']]={'right':right,'answer':a,'options':{x:M[o] for x,o in zip('ABCD',opts)},'option_codes':opts,'src':it['src'],'start':it['start'],'end':it['end'],'basis':it['basis'],'desc':it.get('desc','')}
    print(it['id'],len(fr),'frames',round(fps,2),'fps',ims[0].size,right,a)
json.dump(key,open(out+'/key.json','w'),indent=1)
