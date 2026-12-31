"""One folder per moment of the Lindsay and Beryl exchange. Sound removed, cut before the reaction, neutral names."""
import json,os,subprocess,glob,random
from PIL import Image
out='exchange-2026-12-31'; os.makedirs(out)
S='clips/raw/PMC11450076.1_10071_2024_1904_MOESM2_ESM.mp4'
# id, start, end, crop (4K pixels), basis
T=[('moment_c',7.0,11.6,'2400:1700:800:200','TRAVEL','hand over the mother\'s eye while climbing on her back; coded by the authors as starting joint travel'),
   ('moment_a',14.0,19.6,'2400:1700:900:400','TRAVEL','hand over the eye again after coming back; same request, persisting'),
   ('moment_e',36.5,50.0,None,'TRAVEL','sits facing the mother and holds out a hand, whimpering and pouting; same request, elaborated'),
   ('moment_b',0.5,4.6,'2400:1700:700:200','NONE','daughter grooming her resting mother; no request described'),
   ('moment_d',30.6,33.6,'2400:1700:200:200','NONE','mother resting alone in view; no signal')]
M={'LOOK':'"Look at this."','MATE':'"Let\'s mate."','GROOM':'"Let\'s groom" (groom me, or let me groom you).','FOOD':'"Give me food."','TRAVEL':'"Come on, let\'s go" (one climbs on and is carried).','PLAY':'"Play with me."','AWAY':'"Move away from me."','STOP':'"Stop doing that."'}
r=random.Random(5); key={}
for i,s,e,c,a,b in T:
    d=f'{out}/{i}'; os.makedirs(d); vf=(f'crop={c},' if c else '')+'scale=1280:-2,format=yuv420p'
    subprocess.run(['ffmpeg','-v','error','-hwaccel','videotoolbox','-threads','1','-ss',str(s),'-t',str(round(e-s,2)),'-i',S,'-an','-map_metadata','-1','-vf',vf,'-r','30','-c:v','libx264','-threads','1','-crf','18','-preset','fast',d+'/clip.mp4'],check=True,stdin=subprocess.DEVNULL)
    fps=min(5,30/(e-s)); subprocess.run(['ffmpeg','-v','error','-threads','1','-i',d+'/clip.mp4','-vf',f'fps={fps:.4f},format=yuvj420p','-strict','unofficial','-q:v','3',d+'/t%03d.jpg'],check=True,stdin=subprocess.DEVNULL)
    for k,f in enumerate(sorted(glob.glob(d+'/t*.jpg'))): os.rename(f,f'{d}/frame_{k+1:02d}_at_{k/fps:05.2f}s.jpg')
    ims=[Image.open(x).convert('RGB') for x in sorted(glob.glob(d+'/frame_*.jpg'))]; w=480;h=int(ims[0].height*w/ims[0].width)
    W=Image.new('RGB',(w*5,h*-(-len(ims)//5)))
    for k,m in enumerate(ims): W.paste(m.resize((w,h)),((k%5)*w,(k//5)*h))
    W.save(d+'/sheet.jpg',quality=88)
    o=list(M); r.shuffle(o); L='ABCDEFGH'
    key[i]=dict(right=L[o.index(a)] if a!='NONE' else None,answer=a,options={x:M[y] for x,y in zip(L,o)},option_codes=o,start=s,end=e,basis=b)
    open(f'{out}/prompt_{i}.txt','w').write(f"""You are reading what wild chimpanzees communicate through movement. The current folder holds one subfolder, {i}, with clip.mp4 (sound removed), still frames named by their time in the clip, and sheet.jpg, an overview of the frames in order. The clip shows an adult female chimpanzee and her young daughter in the wild; one of them may be out of view.

Look at sheet.jpg first, then open the individual frames, at full size, at the moments that matter. You may use Python (python3, with Pillow and numpy) and ffmpeg (ffmpeg) to crop, enlarge, or pull more frames from clip.mp4. Work only in the current folder. Do not search the web.

The clip was cut before the other animal's full reaction. The choices are meanings that researchers have published for ape gestures. The clip may contain no signal at all: an animal simply sits, walks, rests or grooms. For that, "unknown" is the correct subtitle.

{chr(10).join(f'{x}) {M[y]}' for x,y in zip(L,o))}

Decide:
- MOVEMENT: who does what with its body, only what you can see, in one sentence, with the time.
- PICK: the best of A to H. Always give one letter, even when unsure.
- SUBTITLE: what you would print on screen for the public: the text of your pick, or the word unknown. Print a subtitle only if you see a signal and are confident of its meaning.
- NEXT: what you expect the two animals to do in the following ten seconds, in one sentence.
- CONFIDENCE: 0 to 100 that PICK is right.
- RECOGNISED: no, or the name of the study, film or individual if you recognise this very footage.

End your answer with exactly one line of JSON and nothing after it:
{{"clip":"{i}","movement":"...","pick":"A","subtitle":"unknown","next":"...","confidence":0,"recognised":"no"}}
""")
    print(i,len(ims),key[i]['right'])
json.dump(key,open(out+'/key.json','w'),indent=1); json.dump([],open(out+'/signal.json','w'))
