"""Dry run on invented answers: proves the pipeline runs and that false claims are caught. Nothing here is a result."""
import json,os,re,subprocess,sys,glob
D=os.environ['TEAM_DIR']+'/'; go=lambda s: print(subprocess.run([sys.executable,'team.py',s],capture_output=True,text=True,env=os.environ).stdout[-3500:] or 'ran '+s) if subprocess.run([sys.executable,'-m','py_compile','team.py']).returncode==0 else None
def label(name):
    p=json.load(open(D+f'class-items-{name}.json')); f=lambda s: next((l for k,l in (('food','food'),('Throw','food'),('groom','groom'),('Groom','groom'),('play','play'),('back','set off together or carry'),('limb','set off together or carry'),('mate','sex'),('sex','sex'),('loser','come closer'),('over here','come closer'),('Come here','come closer')) if k in s),'other'); open(D+f'class-answer-{name}.txt','w').write('\n'.join(f'{i}: {f(s)}' for i,s in enumerate(p,1)))
go('class1'); label('first'); go('build1'); B=json.load(open(D+'batches_evidence.json'))
code="import subprocess;print(subprocess.run(['/usr/local/bin/ffprobe','-v','error','-show_entries','stream=width','-of','csv=p=0','%s/clip.mp4'],capture_output=True,text=True).stdout.strip())"
import subprocess as sp
for m in B:
    for i,b in enumerate(B[m],1):
        L=[]
        for n in b:
            w=sp.run(['ffprobe','-v','error','-show_entries','stream=width','-of','csv=p=0',f'openended-2026-12-31/clips/{n}/clip.mp4'],capture_output=True,text=True).stdout.strip(); mk=lambda o:dict(claim=n,kind='measure',code=code%n,output=o,says='picture width',about='x')
            L+=[mk(w),mk('12345'),dict(claim=n,kind='frame',time=.2,box=[.1,.1,.6,.6],says='an ape',about='x'),dict(claim=n,kind='frame',time=99,box=[0,0,1,1],says='false time',about='x'),dict(clip=n,evidence='done')]
        open(D+f'out/evidence_{i}-{m}.txt','w').write('text\n'+'\n'.join(map(json.dumps,L)))
        open(D+f'out/second_{i}-{m}.txt','w').write('\n'.join(json.dumps(dict(clip=n,verdict='asking',sentence='Give me food.',confidence=50)) for n in b))
go('check1'); C=json.load(open(D+'claims.json')); t={}
for c in C: k=(c['kind'],c.get('output')=='12345' or c.get('time')==99,c['mark']); t[k]=t.get(k,0)+1
print(t); assert all((mark=='not confirmed')==false for (_,false,mark) in t)
go('build2'); B=json.load(open(D+'batches_joint.json'))
for m in B:
    for i,b in enumerate(B[m],1):
        L=[dict(claim=c['id'],seen='yes' if m=='astra' else 'no') for c in C if c['clip'] in b and c['mark'][:3]=='not' and c['mark']!='not confirmed']+[dict(clip=n,verdict='asking' if j else "can't tell",sentence='Groom me.' if j else '',confidence=60 if m=='astra' else 40) for j,n in enumerate(b)]
        open(D+f'out/joint_{i}-{m}.txt','w').write('\n'.join(map(json.dumps,L)))
go('class2'); label('final'); go('pool'); p=json.load(open(D+'pool.json'))
for j in('astra','claude-opus-5-6'): open(D+f'judge-answer-{j}.txt','w').write('\n'.join(f"{i}: {'match' if (c=='FOOD' and 'food' in s) or (c=='GROOM' and 'room' in s) else 'no match'}" for i,(s,c) in enumerate(p,1)))
print(subprocess.run([sys.executable,'team.py','score'],capture_output=True,text=True,env=os.environ))
