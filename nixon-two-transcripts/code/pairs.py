import sys,os;sys.path.insert(0,'code');from gaps import toks,pair
P=[('741-002','wspf/741-002','exhibit_01'),('741-010','wspf/741-010','exhibit_02'),('343-036','wspf/343-036','exhibit_03'),('779-002','wspf/779-002','exhibit_04'),('882-012','wspf/882-012','exhibit_10'),('885-007','wspf/885-007','exhibit_11'),('886-008','wspf/886-008','exhibit_12'),('421-018','wspf/421-018','exhibit_13'),('422-020','wspf/422-020','exhibit_15'),('422-033','wspf/422-033','exhibit_16'),('423-003','wspf/423-003','exhibit_17'),('428-019','wspf/428-019','exhibit_18'),('779-002n','wspf/779-002','ntdoc/779-002'),('421-018n','wspf/421-018','ntdoc/421-018'),('422-033n','wspf/422-033','ntdoc/422-033')]
STOP=set("a an the and or but uh um i you he she it we they that this to of in on at is was be been are were have had has do did as so for with not no yeah yes well oh his him her my your our their them us me from if then there what which who that's it's i'm he's they're we're i've don't just would could should will can".split())
if __name__=='__main__':
  for n,a,b in P:
    A,B=toks(f'transcripts/{a}.txt'),toks(f'transcripts/{b}.txt')
    for lab,x,y in (('W->T',A,B),('T->W',B,A)):
        r=[g for g in pair(x,y) if '___' not in g['b'] and g['b'] and len(g['b'].split())<=15]
        c=[g for g in r if any(w.lower().strip("'") not in STOP for w in g['b'].split())]
        print(f'## {n} {lab} gaps {sum(t[0]=="GAP" for t in x)} filled {len(r)} with content {len(c)}')
        if len(sys.argv)>1:
            for g in c: print(f"  ({g['a']} || {g['b']}) ...{' '.join(g['pre'].split()[-6:])} __ {' '.join(g['post'].split()[:5])}")
