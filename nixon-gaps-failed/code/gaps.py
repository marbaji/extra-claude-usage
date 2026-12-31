import re,difflib,sys,json
SPK=r'^\s*(PRESIDENT|DEAN|HALDEMAN|EHRLICHMAN|MITCHELL|ZIEGLER|MOORE|KLEINDIENST|PETERSEN|UNIDENTIFIED[A-Z ]*)\s*:'
def toks(p):
    t=open(p,errors='replace').read().replace('’',"'").replace('\f','\n')
    out=[];sp='?'
    for l in t.split('\n'):
        if re.search(r'^\s*(MARCH|JUNE|APRIL|FEBRUARY|SEPTEMBER)\s+\d+,\s+\d{4}.*(FROM|M\.?)',l) or re.match(r'^\s*[-–]?\s*\d+\s*-?\s*$',l): continue
        m=re.match(SPK,l)
        if m: sp=m.group(1); l=l[m.end():]
        l=re.sub(r'[\(\[]([^\)\]]*unintelligible[^\)\]]*)[\)\]]',' GAPGAP ',l,flags=re.I)
        l=re.sub(r'\bunintelligible\b',' GAPGAP ',l,flags=re.I)
        l=re.sub(r'[\(\[][^\)\]]*[\)\]]',' ',l)
        for w in re.findall(r"[A-Za-z0-9'$]+",l):
            out.append(('GAP' if w=='GAPGAP' else w.lower().strip("'"),w,sp))
    return [o for o in out if o[0]]
def pair(a,b):
    "gaps in a, with the words b has there"
    A=[x[0] for x in a];B=[x[0] for x in b]
    B2=['GAP_B' if x=='GAP' else x for x in B]
    ops=difflib.SequenceMatcher(None,A,B2,autojunk=False).get_opcodes()
    r=[]
    for tag,i1,i2,j1,j2 in ops:
        if 'GAP' in A[i1:i2]:
            r.append(dict(i=i1,a=' '.join('___' if x[0]=='GAP' else x[1] for x in a[i1:i2]),b=' '.join('___' if x[0]=='GAP' else x[1] for x in b[j1:j2]),pre=' '.join(x[1] for x in a[max(0,i1-14):i1]),post=' '.join(x[1] for x in a[i2:i2+12]),spk=a[i1][2]))
    return r
if __name__=='__main__':
    a,b=toks(sys.argv[1]),toks(sys.argv[2])
    for lab,x,y in(('gap in first, second has',a,b),('gap in second, first has',b,a)):
        r=pair(x,y);print('=====',lab,len(r))
        for g in r: print(f"[{g['i']}] {g['spk']}: ...{g['pre']} <<{g['a']} || {g['b']}>> {g['post']}")
