import sys,json;sys.path.insert(0,'code');import disagree
disagree.C.clear();disagree.C.update({'x20':('exhibit_20','wspf/428-028'),'x21':('exhibit_21','wspf/038-034'),'x22':('exhibit_22','wspf/038-037'),'x23':('exhibit_23','wspf/896-006'),'x24':('exhibit_24','wspf/897-003'),'x25':('exhibit_25','wspf/897-004'),'x26':('exhibit_26','wspf/897-009'),'x27':('exhibit_27','wspf/898-006'),'x28':('exhibit_28','wspf/898-012'),'x29':('exhibit_29','wspf/902-009')})
from disagree import *
if __name__=='__main__':
    for c,(a,b) in C.items():
        t=[q[0] for q in toks(f'transcripts/{a}.txt')];print(c,len(t),region(t))
