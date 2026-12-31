import json,re,openpyxl,collections as C
W='twostep-2026-12-31/'; norm=lambda s: re.sub(r'\s+',' ',str(s)).strip().lower().strip('."\'')
def table():
    """species -> form -> [(meaning,count)], read from the same data file the dictionary was built from"""
    w=openpyxl.load_workbook('dictionary-2026-12-31/src/g18_pbio.2004825.s002.xlsx',read_only=True,data_only=True); T={}
    for s,n in (('Chimp Raw','chimpanzee'),('Bonobo Raw','bonobo')):
        d=C.defaultdict(C.Counter)
        for x in w[s].iter_rows(min_row=2,values_only=True):
            if x[0] and x[1] and str(x[0]).strip()!='Unknown': d[str(x[1]).strip()][str(x[0]).strip()]+=1
        T[n]=d
    return T
# which listed goal names count as the published meaning of our clips; fixed before any run
GOALS={'FOOD':['Acquire object/food'],'TRAVEL':['Climb on - me','Climb on - you','Travel with me','Travel with you'],'GROOM':['Groom','Initiate grooming'],'MATE':['Initiate copulation','Sexual attention - copulation','Sexual attention - GG rub'],'PLAY':[]}
