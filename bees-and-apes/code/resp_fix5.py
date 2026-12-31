import json,subprocess,os,glob
from PIL import Image
W='response-2026-12-31'; K=json.load(open(W+'/key.json')); FF=['ffmpeg','-v','error','-y','-threads','1']; os.makedirs(W+'/superseded')
for n,k in K.items():
    if k['old']!='clip_05': continue
    os.rename(f'{W}/clips/{n}',f'{W}/superseded/{n}'); d=f'{W}/clips/{n}'; os.makedirs(d); a,b=k['start'],k['end']; parts=[]
    # working copies made earlier are full-frame 1920 wide, 0-32 s and 32-63 s
    L=[('clip-2026-12-31/lin_0.mp4',a,min(b,32),0),('clip-2026-12-31/lin_32.mp4',max(a,32),b,32)]
    for i,(v,s,e,o) in enumerate(L):
        if e>s: p=f'{W}/superseded/{n}_{i}.mp4'; subprocess.run(FF+['-ss',str(s-o),'-t',str(e-s),'-i',v,'-an','-vf','scale=960:-2,format=yuv420p','-r','30','-c:v','libx264','-threads','1','-crf','18','-preset','veryfast',p],check=True); parts.append(p)
    open(f'{W}/superseded/{n}.txt','w').write('\n'.join(f"file '{os.path.basename(p)}'" for p in parts)); subprocess.run(FF+['-f','concat','-i',f'{W}/superseded/{n}.txt','-c','copy','-map_metadata','-1',d+'/clip.mp4'],check=True)
    fps=min(5,36/(b-a)); subprocess.run(FF+['-i',d+'/clip.mp4','-vf',f'fps={fps:.4f},format=yuvj420p','-strict','unofficial','-q:v','3',d+'/t%03d.jpg'],check=True)
    for j,f in enumerate(sorted(glob.glob(d+'/t*.jpg'))): os.rename(f,f'{d}/frame_{j+1:02d}_at_{j/fps:05.2f}s.jpg')
    ims=[Image.open(x).convert('RGB') for x in sorted(glob.glob(d+'/frame_*.jpg'))]; w=360;h=int(ims[0].height*w/ims[0].width); S=Image.new('RGB',(w*6,h*-(-len(ims)//6)))
    for j,x in enumerate(ims): S.paste(x.resize((w,h)),((j%6)*w,(j//6)*h))
    S.save(d+'/sheet.jpg',quality=88); S.save(f'{W}/check/05_{k["mode"]}.jpg'); print(n,k['mode'],len(ims))
