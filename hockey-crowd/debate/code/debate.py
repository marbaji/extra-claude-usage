# debate.py make <job> writes that job's prompt; debate.py save <job> <file> stores the parsed answer. Jobs: solo|look|r1|r2 : clip : model
import json,sys,os,random,re
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RAW=H+'/../raw/'
SEAT={'046':[('claude-opus-5-6',1,1),('gpt-6.3-astra',1,1),('gemini-4-carbon-high',1,0)],'118':[('claude-opus-5-6',1,1),('gpt-6.3-astra',0,1)],
 '321':[('claude-opus-5-6',1,1),('gpt-6.3-astra',1,1),('claude-fable-5-2',1,0)],'026':[('claude-opus-5-6',1,1),('gpt-6.3-astra',1,1),('gemini-4-carbon-high',2,1)]}
def saved(c,m,r):
    return json.load(open(f'{H}/raw/solo-{c}-{m}.json' if r==0 else f'{RAW}{c}-B-{r}-{m}.json'))
def label(c):
    s=list(SEAT[c]);random.Random('crowd-debate-'+c).shuffle(s);return {m:'ABC'[i] for i,(m,_,_) in enumerate(s)}
def show(j): return json.dumps({k:j[k] for k in('position','in_play','confidence','how')})
BASE=open(H+'/../prompts/prompt.txt').read().split('Task:')[0].strip()
LIMIT="You may write and run code to measure heads. Keep it brief: about five minutes of work. Work only with the files in this folder."
FINAL='''Finish with exactly one JSON object and nothing after it:
{"position": [31 numbers in metres, one per second], "in_play": [31 values, true if live play is going on, else false], "confidence": [31 numbers from 0 to 1], "goal_second": the second a goal was scored, or null if none was, "changed": "what you changed from your first answer and why, or nothing", "how": "two or three sentences on your evidence"}'''
def make(job):
    k,c,m=job.split(':')
    if k=='solo': return open(H+'/../prompts/prompt.txt').read()
    own=[s for s in SEAT[c] if s[0]==m][0];L=label(c);mine=f"The question was where the puck is along the rink at every second, whether play is live, and what happened.\n\nYour own earlier answer:\n{show(saved(c,m,own[1]))}"
    if k=='look': return f"{BASE}\n\n{mine}\n\nLook at the pictures again. Look for mistakes in your answer: check each claim it makes against the pictures, and keep what holds up. Then give your final answer.\n{LIMIT}\n\n{FINAL}"
    oth='\n\n'.join(f"Reader {L[a]}:\n{show(saved(c,a,r))}" for a,r,_ in sorted(SEAT[c],key=lambda s:L[s[0]]) if a!=m)
    if k=='r1': return f"{BASE}\n\n{mine}\n\nYou are Reader {L[m]}. Others answered the same question from the same pictures:\n\n{oth}\n\nLook at the pictures again. Say where you think the others are wrong and why, pointing at what can be seen and when. Say where you were wrong yourself. Agreement is not proof.\n{LIMIT}\n\nFinish with exactly one JSON object and nothing after it:\n"+'{"others_wrong": "your case against the others, by reader and second", "own_wrong": "where you were wrong, or nothing", "still_stands": "what you still hold and the evidence"}'
    arg=[]
    for a,_,deb in sorted(SEAT[c],key=lambda s:L[s[0]]):
        f=f'{H}/raw/r1-{c}-{a}.json';arg.append(f"Reader {L[a]}{' (you)' if a==m else ''}: "+(json.dumps(json.load(open(f))) if os.path.exists(f) else 'made no further comment.'))
    return f"{BASE}\n\n{mine}\n\nYou are Reader {L[m]}. The others' first answers:\n\n{oth}\n\nThe arguments since then:\n\n"+'\n\n'.join(arg)+f"\n\nCheck the disputed points against the pictures. Change your answer only where the evidence supports it, not because others disagree. Then give your final answer.\n{LIMIT}\n\n{FINAL}"
def parse(f):
    t=open(f,errors='ignore').read()
    try:t=json.loads(t)['result']
    except Exception:pass
    for i in reversed([x.start() for x in re.finditer(r'\{',t)]):
        try:
            j=json.JSONDecoder().raw_decode(t[i:])[0]
            if 'position' in j or 'others_wrong' in j:return j
        except Exception:pass
if __name__=='__main__':
    job=sys.argv[2];n=job.replace(':','-')
    if sys.argv[1]=='make':open(f'{H}/prompts/{n}.txt','w').write(make(job))
    else:
        j=parse(sys.argv[3])
        if not j or ('position' in j and len(j['position'])!=31):print('NO ANSWER',job);sys.exit(1)
        json.dump(j,open(f'{H}/raw/{n}.json','w'),indent=1);print('saved',job,'goal',j.get('goal_second','-'),'live',sum(map(bool,j.get('in_play',[]))))
