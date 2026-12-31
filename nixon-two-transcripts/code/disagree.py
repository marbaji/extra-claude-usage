import re,sys,json,difflib,collections;sys.path.insert(0,'code')
from gaps import toks
from pairs import STOP
W=open('transcripts/wh/nixon-phone-calls.txt',errors='replace').read().replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
W=re.sub(r'(\w)[-¬]\s*\n\s*(\w)',r'\1\2',W)
wh=[]
for l in W.split('\n'):
    l=re.sub(r'^\W*(?:P|D|H|E|M|K|Z|HP|HRH|JDE|JWD|R|C)\b\.?[\s—:\-~_]+','  ',l) if re.match(r'^\W*[A-Z]{1,3}\b',l) else l
    if re.fullmatch(r'\W*\(?\d+\)?\W*',l): continue
    l=re.sub(r'\(?\s*(unintelligible|inaudible)\s*\)?',' GAPGAP ',l,flags=re.I);l=re.sub(r'\((expletive|characterization|adjective|material|omitted)[^)]*\)?',' EXPDEL ',l,flags=re.I)
    for w in re.findall(r"[A-Za-z0-9'$]+",l): wh.append('GAP' if w=='GAPGAP' else 'EXPDEL' if w=='EXPDEL' else w.lower().strip("'"))
wh=[w for w in wh if w]
C={'779-002':('exhibit_04','wspf/779-002'),'878-014':('wspf/878-014',None),'882-012':('exhibit_10','wspf/882-012'),'886-008':('exhibit_12','wspf/886-008'),'421-018':('exhibit_13','wspf/421-018'),'422-033':('exhibit_16','wspf/422-033'),'423-003':('exhibit_17','wspf/423-003'),'ex18':('exhibit_18','wspf/428-019'),'ex19':('exhibit_19',None),'ex20':('exhibit_20',None),'ex21':('exhibit_21',None),'ex22':('exhibit_22',None),'ex23':('exhibit_23',None),'ex24':('exhibit_24',None),'897-004':('nichter/897-004',None)}
def grams(X,n=5): return {tuple(X[i:i+n]) for i in range(len(X)-n)}
def region(T):
    g=grams(T);h=[i for i in range(len(wh)-5) if tuple(wh[i:i+5]) in g]
    if len(h)<30: return None
    best=(0,0);j=0;L=int(len(T)*1.15)
    for i in range(len(h)):
        while h[i]-h[j]>L: j+=1
        best=max(best,(i-j,j,i))
    return max(0,h[best[1]]-60),h[best[2]]+60,best[0]
if __name__=='__main__':
    for c,(a,b) in C.items():
        T=[t[0] for t in toks(f'transcripts/{a}.txt')];r=region(T);print(c,len(T),'words; White House region',r)
