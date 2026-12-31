import re,json,html,subprocess,sys,difflib;sys.path.insert(0,'code')
W=[];pg=0
for l in open('scans/wh.bbox.html',errors='replace'):
    if '<page' in l: pg+=1
    m=re.search(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',l)
    if m:
        for q in re.findall(r"[A-Za-z0-9'$]+",html.unescape(m[5]).replace('’',"'")): W.append((q.lower().strip("'"),pg,*map(float,m.groups()[:4])))
import final2
from final2 import S,pick
Wh=json.load(open('test2/where.json'));I=[i for i in Wh if i[0]=='T' and pick(i,'real')]
from disagree import C,toks,region,wh as whw
idx={}
for j in range(len(W)-1): idx.setdefault((W[j][0],W[j+1][0]),[]).append(j)
T={};out={}
for i in I:
    x=S[i]
    tg=x['wh'].split();n=len(tg);pre=x['pre'][-4:];post=x['post'][:4];best=(-1,None)
    for j in range(len(W)-n):
        if W[j][0]!=tg[0] or [q[0] for q in W[j:j+n]]!=tg: continue
        a=sum(p in [q[0] for q in W[max(0,j-7):j]] for p in pre)+sum(p in [q[0] for q in W[j+n:j+n+7]] for p in post)
        a+=(W[j-1][0]==pre[-1])*2+(W[min(j+n,len(W)-1)][0]==post[0])*2
        ctx=[q[0] for q in W[max(0,j-14):j]];a+=.3*len(set(ctx)&set(x['pre']))
        if a>best[0]: best=(a,j)
    out[i]=dict(score=round(best[0],1),page=W[best[1]][1] if best[1] is not None else None,box=W[best[1]][2:] if best[1] is not None else None)
    if best[1] is None: continue
    p=W[best[1]];k=300/72
    subprocess.run(['pdftoppm','-r','300','-f',str(p[1]),'-l',str(p[1]),'-x',str(int(max(0,p[2]*k-420))),'-y',str(int(max(0,p[3]*k-85))),'-W','860','-H','215','-gray','-png','-singlefile','scans/wh_text.pdf',f'scans/crop_{i}'],check=True)
json.dump(out,open('scans/found.json','w'),indent=1);print(len(out),{i:(v['score'],v['page']) for i,v in out.items() if v['score']<6})
