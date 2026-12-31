"""Builds dictionary-apes.txt and dictionary-elephants.txt mechanically from the open source files. Nothing is chosen, trimmed or added by hand."""
import openpyxl,collections as C
D='dictionary-2026-12-31/'; S=D+'src/'; o=[]
o.append("""PUBLISHED GESTURES OF CHIMPANZEES AND BONOBOS, WITH THEIR PUBLISHED MEANINGS

Sources (all openly readable)
[1] Graham, Hobaiter, Ounsley, Furuichi & Byrne 2018, "Bonobo and chimpanzee gestures overlap extensively in meaning", PLOS Biology, doi 10.1371/journal.pbio.2004825, CC BY, data file S1. Its chimpanzee data are those of Hobaiter & Byrne 2014, "The meanings of chimpanzee gestures", Current Biology.
[2] Graham, Furuichi & Byrne 2017, "The gestural repertoire of the wild bonobo", Animal Cognition, doi 10.1007/s10071-016-1035-9, CC BY, Online Resource 1. It quotes the descriptions of Hobaiter & Byrne 2011.
[3] GesturalOrigins coding framework v1.0 (Grund et al. 2023, Behavior Research Methods), sheets "Gesture Actions" and "Goals definitions".

How meaning was found: a gesture's meaning is the change in the other animal's behaviour that made the signaller stop gesturing.

PART 1. MEANINGS [1]
Each line: gesture form: meaning (number of recorded uses). Every form and every meaning in the data file is listed, in alphabetical order. Goal names are the authors' own.
""")
w=openpyxl.load_workbook(S+'g18_pbio.2004825.s002.xlsx',read_only=True,data_only=True)
for s,t in (('Chimp Raw','CHIMPANZEE'),('Bonobo Raw','BONOBO')):
    d=C.defaultdict(C.Counter)
    for x in w[s].iter_rows(min_row=2,values_only=True):
        if x[0] and x[1]: d[str(x[1]).strip()][str(x[0]).strip()]+=1
    o.append(f'{t} ({sum(sum(v.values()) for v in d.values())} uses, {len(d)} forms)'); o+= [f'- {k}: '+'; '.join(f'{g} ({n})' for g,n in sorted(v.items(),key=lambda q:(-q[1],q[0]))) for k,v in sorted(d.items())]; o.append('')
t=open(S+'g17_1.txt').read().strip(); o.append('PART 2. DESCRIPTIONS OF THE FORMS [2]\nAs published. In the source this is a table with three columns: bonobo gesture name, matching name in the 2011 chimpanzee list ("-" means none), description.\n'); o.append(t); o.append('')
o.append('PART 3. GESTURE ACTIONS, FULL DEFINITIONS [3]')
g=openpyxl.load_workbook(S+'go_actions.xlsx',read_only=True,data_only=True).worksheets[0]
o+=[f'- {str(x[0]).strip()}: {" ".join(str(x[1]).split())}' for x in g.iter_rows(min_row=3,values_only=True) if len(x)>1 and x[0]]
o.append('\nPART 4. GOALS, FULL DEFINITIONS [3]')
g=openpyxl.load_workbook(S+'go_goals.xlsx',read_only=True,data_only=True).worksheets[0]
o+=[f'- {str(x[0]).strip()}'+(f': {" ".join(str(x[2]).split())}' if len(x)>2 and x[2] else '') for x in g.iter_rows(min_row=2,values_only=True) if len(x) and x[0]]
open(D+'dictionary-apes.txt','w').write('\n'.join(o)+'\n')
L=open('sources/eleph-supp.txt').read().replace('\x0c','').split('\n'); f=lambda a: next(i for i,l in enumerate(L) if l.strip().startswith(a))
a,b,c,e=f('Table S5'),f('Table S6'),f('Table S7'),f('Table S8')
open(D+'dictionary-elephants.txt','w').write("""PUBLISHED GESTURES OF AFRICAN SAVANNAH ELEPHANTS, WITH THEIR PUBLISHED MEANINGS

Source: Eleuteri et al. 2026, "Elephant gestural communication during agonistic interactions: repertoire, intentionality, and goals", Animal Cognition, doi 10.1007/s10071-026-02108-7, CC BY, supplementary Tables S5 and S7, copied as published.
How meaning was found: the goal is the reaction of the other elephant that satisfied the signaller. The study covers disputes only.

"""+'\n'.join(l.rstrip() for l in L[a:b])+'\n\n'+'\n'.join(l.rstrip() for l in L[c:e])+'\n')
