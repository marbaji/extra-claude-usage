import sys,json,random,re;sys.path.insert(0,'code')
from sites2 import syl
from sites import *
import difflib
R={x['id']:x for x in json.load(open('test2/candidates.json'))}
T_='15 16 17 18 20 22 23 26 27 28 39 41 42 43 44 45 46 48 49 50 51 52 53 55 57 58 60 61 62 63 67 69 141 143 146 147 148 149 150 152 154 155 157 158 160 161 163 164 165 168 170 174 175 178 179'
D_='0 2 3 4 5 6 7 8 9 10 11 13 14 70 71 72 73 74 76 78 79 81 82 83 84 85 86 87 88 90 91 92 93 94 95 96 97 98 99 100 101 107 110 111 114 115 117 118 123 124 126 127 130 131 132 133 134 135 136 137 138 139 140'
keep=[f'T{int(i):03d}' for i in T_.split()]+[f'D{int(i):03d}' for i in D_.split()]
K=[R[i] for i in keep]
# fakes: 1 to 3 word stretches that all three versions print the same, inside a run of at least 9 agreeing words
rnd=random.Random(21);F=[]
for c,(a,b) in C.items():
    s='DEV' if c in('779-002','421-018','422-033','423-003') else 'TEST' if c in('886-008','ex18') else None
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
        if len(got)==(30 if s=='TEST' else 8): break
    for p,L in got: F.append(dict(set=s,conv=c,i=p,frac=p/len(t),truth=' '.join(t[p:p+L]),pre=t[max(0,p-14):p],post=t[p+L:p+L+6]))
for n,x in enumerate(F): x['id']='F'+x['set'][0]+f'{n:03d}'
json.dump(K,open('test2/key.json','w'),indent=1);json.dump(F,open('test2/fakes_raw.json','w'),indent=1)
print(len([k for k in K if k['set']=='TEST']),'test',len([k for k in K if k['set']=='DEV']),'practice disputes;',len(F),'fake places')
p='''Below are places in typed transcripts of real recorded conversations. The words in [[ ]] are what was really said. For each, invent TWO different WRONG readings that a careless typist might have printed instead. Each must fit the sentence grammatically and sensibly, have the same number of words as the original or one more or fewer, have the same number of syllables or one more or fewer, not be a near-homophone or a spelling variant of the original, and sound clearly different from the original and from each other. Answer only with a JSON object mapping the id to a list of the two readings, lower case, no punctuation.

'''
for x in F: p+=f"{x['id']}: ...{' '.join(x['pre'])} [[{x['truth']}]] {' '.join(x['post'])}...\n"
open('test2/fakes_prompt.txt','w').write(p)
q='''Below are places where two typed transcripts of the same recorded conversation print different words. You cannot hear the recording. For each, judge from the print alone which reading was more likely the one really spoken. Always choose. Answer only with a JSON object mapping the id to "A" or "B".

'''
o={}
for x in rnd.sample(K,len(K)):
    f=rnd.random()<.5;o[x['id']]='A' if f else 'B';a,b=(x['official'],x['wh']) if f else (x['wh'],x['official'])
    q+=f"{x['id']}: ...{' '.join(x['pre'])} ____ {' '.join(x['post'])}...  A: {a}  B: {b}\n"
q=re.sub(r'\b[DT](\d{3})\b',r'P\1',q)
open('test2/print_prompt.txt','w').write(q);json.dump(o,open('test2/print_order.json','w'))
