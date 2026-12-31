import sys,json,random,re;sys.path.insert(0,'code')
import more
from sites import *
import difflib
R={x['id']:x for x in json.load(open('test2/candidates_more.json'))}
T_='300 302 304 306 307 308 310 313 314 315 319 320 321 322 323 325 327 328 329 331 333 334 335 336 337 338 339 340 341 342 343 344 345 346 348 349 350 352 353 354 355'
keep=[f'T{int(i):03d}' for i in T_.split() if R[f'T{int(i):03d}']['conv'] in('x20','x21','x22','x23','x24','x25','x26')]
K=[R[i] for i in keep]
# fakes: 1 to 3 word stretches that all three versions print the same, inside a run of at least 9 agreeing words
rnd=random.Random(21);F=[]
for c,(a,b) in C.items():
    s='TEST' if c in('x20','x21','x22','x23','x24','x25','x26') else None
    if not s: continue
    t=T[c];r=region(t);w=wh[r[0]:r[1]];tj=' '.join(x[0] for x in toks(f'transcripts/{b}.txt'));pool=[]
    for i,j,n in difflib.SequenceMatcher(None,t,w,autojunk=False).get_matching_blocks():
        for p in range(i+5,i+n-6):
            L=rnd.choice((1,1,2,3));seg=t[p:p+L]
            if ' '.join(t[i:i+n][:25]) not in tj or 'GAP' in t[p-6:p+8] or seg[0] in STOP or seg[-1] in STOP or any(len(q)<3 for q in seg): continue
            pool.append((p,L))
    rnd.shuffle(pool);got=[]
    for p,L in pool:
        if all(abs(p-q)>40 for q,_ in got): got.append((p,L))
        if len(got)==(5): break
    for p,L in got: F.append(dict(set=s,conv=c,i=p,frac=p/len(t),truth=' '.join(t[p:p+L]),pre=t[max(0,p-14):p],post=t[p+L:p+L+6]))
for n,x in enumerate(F): x['id']='F'+x['set'][0]+f'{n+300:03d}'
json.dump(K,open('test2/more_key.json','w'),indent=1);json.dump(F,open('test2/more_fakes_raw.json','w'),indent=1)
print(len([k for k in K if k['set']=='TEST']),'test',len([k for k in K if k['set']=='DEV']),'practice disputes;',len(F),'fake places')
p='''Below are places in typed transcripts of real recorded conversations. The words in [[ ]] are what was really said. For each, invent TWO different WRONG readings that a careless typist might have printed instead. Each must fit the sentence grammatically and sensibly, have the same number of words as the original or one more or fewer, have the same number of syllables or one more or fewer, not be a near-homophone or a spelling variant of the original, and sound clearly different from the original and from each other. Answer only with a JSON object mapping the id to a list of the two readings, lower case, no punctuation.

'''
for x in F: p+=f"{x['id']}: ...{' '.join(x['pre'])} [[{x['truth']}]] {' '.join(x['post'])}...\n"
open('test2/more_fakes_prompt.txt','w').write(p)
q='''Below are places where two typed transcripts of the same recorded conversation print different words. You cannot hear the recording. For each, judge from the print alone which reading was more likely the one really spoken. Always choose. Answer only with a JSON object mapping the id to "A" or "B".

'''
o={}
for x in rnd.sample(K,len(K)):
    f=rnd.random()<.5;o[x['id']]='A' if f else 'B';a,b=(x['official'],x['wh']) if f else (x['wh'],x['official'])
    q+=f"{x['id']}: ...{' '.join(x['pre'])} ____ {' '.join(x['post'])}...  A: {a}  B: {b}\n"
q=re.sub(r'\b[DT](\d{3})\b',r'P\1',q)
open('test2/more_print_prompt.txt','w').write(q);json.dump(o,open('test2/more_print_order.json','w'))
