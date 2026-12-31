# team.py make|save <t1|t2:clip:model> [file] ; team.py check <clip> marks the round-1 claims against measured.json (no key used)
import json,sys,os,random,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from debate import SEAT,saved,label,BASE,H
MS=json.load(open(H+'/measured.json'))
LIMIT="You may write and run code to measure heads. Keep it brief: about five minutes of work. Load only a few pictures at a time: this computer has little memory. Work only with the files in this folder."
TEAM="You are one of a small team answering one question together. Nobody wins. The only goal is the correct answer. Changing your mind is good. \"Can't tell\" is a good answer. Inventing evidence is the worst outcome."
def runs(S):
    o=[]
    for s in S:
        if o and s==o[-1][1]+1:o[-1][1]=s
        else:o.append([s,s])
    return ', '.join(f'{a}-{b}' if b>a else str(a) for a,b in o) or 'none'
def items(c):
    A=[saved(c,m,r) for m,r,_ in SEAT[c]];lv=[s for s in range(31) if len({bool(a['in_play'][s]) for a in A})>1];ps=[s for s in range(31) if max(a['position'][s] for a in A)-min(a['position'][s] for a in A)>10]
    return f"Open questions:\n1. Was a goal scored in these 31 seconds, and when?\n2. Was play live? Your team disagrees about seconds: {runs(lv)}.\n3. Where was the puck? Your team's positions differ by more than 10 metres at seconds: {runs(ps)}."
def ans(c,m,notes):
    L=label(c);o=[]
    for a,r,_ in sorted(SEAT[c],key=lambda s:L[s[0]]):
        j=saved(c,a,r);o.append(('Your own earlier answer' if a==m else f'Teammate {L[a]}')+': '+json.dumps({k:j[k] for k in(('position','in_play','confidence','how') if notes else('position','in_play'))}))
    return '\n\n'.join(o)
def make(job):
    k,c,m=job.split(':');w,h=MS[c]['size'];head=f"{BASE}\n\n{TEAM}\n\nThe team's first answers, from the same pictures:\n\n{ans(c,m,k=='t1')}\n\n{items(c)}"
    if k=='t1':return head+f'''

This round is for evidence, not answers. Go back to the pictures and report what you measure, for and against your own answer. Give at most 8 claims. Each must be something the team can check. Kinds of claim:
- "crowd_turn": which way the crowd's faces point on average at second a ("left", "centre", "right"), or, with b given, how that changes from second a to second b ("more_left", "more_right", "same").
- "crowd_motion": whether the picture at second b shows "more" or "less" change from the second before it than the picture at second a does.
- "seen": anything else, such as raised arms or clapping, with second a and a box [x, y, width, height] in pixels in that picture ({w} wide, {h} high), and what is there in "says".
Code will measure the first two and mark them. Claims with nothing to check are ignored.
{LIMIT}

Finish with exactly one JSON object and nothing after it:
{{"claims": [{{"kind": "crowd_turn", "a": second, "b": second or null, "box": null, "says": "left", "about": "goal" or "live" or "position", "side": "for" or "against" your own answer, "why_it_matters": "a few words"}}], "own_doubts": "what in your answer has no evidence behind it"}}'''
    C=json.load(open(f'{H}/raw/checked-{c}.json'));L='\n'.join(f"- [{x['mark']}] {x['kind']} at second {x['a']}"+(f" to {x['b']}" if x.get('b') is not None else '')+(f", box {x['box']}" if x.get('box') else '')+f": {x['says']}"+(f" (measured: {x['measured']})" if x.get('measured') else '')+f". About: {x['about']}." for x in C)
    return head+f'''

The team's evidence, in no particular order, each marked by code. "confirmed" means a rough measurement of the same pictures agrees; "not confirmed" means it does not; "not checkable" means code cannot tell, so look yourself. The measurement can be wrong.
{L}

Give the answer this evidence and the pictures support. Use null for any second you can't tell. Do not agree for the sake of agreeing.
{LIMIT}

Finish with exactly one JSON object and nothing after it:
{{"position": [31 numbers in metres or null, one per second], "in_play": [31 values, true, false or null], "goal": "yes" or "no" or "can't tell", "goal_second": second or null, "changed": "what you changed from your first answer and which evidence did it", "how": "two or three sentences on the evidence you relied on"}}'''
def check(c):
    X=[];T=MS[c]['turn'];M=MS[c]['motion'];w,h=MS[c]['size'];side=lambda v:'left' if v<-.15 else 'right' if v>.15 else 'centre'
    for m,_,deb in SEAT[c]:
        f=f'{H}/raw/t1-{c}-{m}.json'
        if not(deb and os.path.exists(f)):continue
        for q in json.load(open(f))['claims'][:8]:
            q=dict(q,by=m);a,b,s=q.get('a'),q.get('b'),str(q.get('says')).lower();ok=lambda v:isinstance(v,(int,float)) and 0<=v<=30;q['mark'],q['made_up'],q['measured']='not checkable',False,''
            if not ok(a) or (b is not None and not ok(b)):q['mark'],q['made_up']='not confirmed',True
            elif q['kind']=='crowd_turn':
                a=int(round(a))
                if b is None:v=side(T[a]);q['mark']='confirmed' if v==s else 'not confirmed';q['made_up']={v,s}=={'left','right'};q['measured']=v
                else:e=T[int(round(b))]-T[a];v='more_right' if e>=.1 else 'more_left' if e<=-.1 else 'same';q['mark']='confirmed' if v==s else 'not confirmed';q['made_up']={v,s}=={'more_left','more_right'};q['measured']=v
            elif q['kind']=='crowd_motion' and b is not None and round(a)>0 and round(b)>0:
                e=M[int(round(b))]/M[int(round(a))]-1;v='more' if e>=.1 else 'less' if e<=-.1 else 'same';q['mark']='confirmed' if v==s else 'not confirmed';q['made_up']={v,s}=={'more','less'};q['measured']=v
            elif q['kind']=='seen':
                B=q.get('box')
                if not(isinstance(B,list) and len(B)==4 and all(isinstance(z,(int,float)) for z in B) and B[0]>=0 and B[1]>=0 and B[0]+B[2]<=w+2 and B[1]+B[3]<=h+2 and B[2]>0 and B[3]>0):q['mark'],q['made_up']='not confirmed',True
            X.append(q)
    random.Random('claims-'+c).shuffle(X);json.dump(X,open(f'{H}/raw/checked-{c}.json','w'),indent=1)
    for m in sorted({x['by'] for x in X}):Y=[x for x in X if x['by']==m];print(c,m,'claims',len(Y),{k:sum(y['mark']==k for y in Y) for k in('confirmed','not confirmed','not checkable')},'made up',sum(y['made_up'] for y in Y))
def parse(f,k):
    t=open(f,errors='ignore').read();g=None
    try:t=json.loads(t)['result']
    except Exception:pass
    for x in re.finditer(r'\{',t):
        try:
            j=json.JSONDecoder().raw_decode(t[x.start():])[0]
            if('claims' if k=='t1' else 'position') in j:g=j
        except Exception:pass
    return g
if __name__=='__main__':
    if sys.argv[1]=='check':check(sys.argv[2]);sys.exit()
    job=sys.argv[2];n=job.replace(':','-')
    if sys.argv[1]=='make':open(f'{H}/prompts/{n}.txt','w').write(make(job));sys.exit()
    j=parse(sys.argv[3],job[:2])
    if not j or('position' in j and(len(j['position'])!=31 or len(j['in_play'])!=31)):print('NO ANSWER',job);sys.exit(1)
    json.dump(j,open(f'{H}/raw/{n}.json','w'),indent=1);print('saved',job,len(j.get('claims',[])),'claims, goal',j.get('goal','-'),j.get('goal_second'))
