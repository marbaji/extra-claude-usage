import sys,json,re;sys.path.insert(0,'code');import more;from sites import *
def syl(s):
    n=0
    for w in s.split():
        w=re.sub(r"[^a-z0-9]",'',w);g=len(re.findall(r'[aeiouy]+',w))
        if w.endswith('e') and not w.endswith(('le','ee')) and g>1: g-=1
        if w.endswith('ed') and not w.endswith(('ted','ded')) and g>1: g-=1
        n+=max(1,g) if not w.isdigit() else 2*len(w)
    return n
one=re.compile(r"\b(?!i\b|a\b)[a-z]\b")
D=('779-002','421-018','422-033','423-003');E=tuple(C);r=[]
for x in sites():
    s='DEV' if x['conv'] in D else 'TEST' if x['conv'] in E else None
    if not s or x['both_official'] is not True: continue
    if one.search(x['wh']) or one.search(x['official']) or re.search(r'\d',x['wh']+x['official']): continue
    if re.search(r'\b(deleted|omitted|expletive|president|dean|haldeman|ehrlichman)\b',x['wh']+' '+x['official']): continue
    if abs(syl(x['wh'])-syl(x['official']))>1 or x['sim']>.75: continue
    x['set']=s;x['syl']=(syl(x['official']),syl(x['wh']));r.append(x)
for n,x in enumerate(r): x['id']=f"{x['set'][0]}{n+300:03d}"
json.dump(r,open('test2/candidates_more.json','w'),indent=1);print(collections.Counter(x['set'] for x in r),collections.Counter(x['conv'] for x in r))
for x in r: print(x['id'],' '.join(x['pre'][-7:]),'[[',x['official'],'//',x['wh'],']]',' '.join(x['post'][:5]))
