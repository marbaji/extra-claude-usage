import csv,math,collections
R=[x for x in csv.DictReader(open('database/database/runs-with-coordinates.csv')) if x['angle'] and x['clearness']=='clear']
def cm(a): s=sum(math.sin(math.radians(q)) for q in a);c=sum(math.cos(math.radians(q)) for q in a); return round(math.degrees(math.atan2(s,c))%360),round(math.hypot(s,c)/len(a),2)
# read positions only as inside/outside the central circle of radius 340 px
for v in sorted({x['file_path'] for x in R}):
    if '2022-6-28' not in v: continue
    for p in range(5):
        r=[x for x in R if x['file_path']==v and p*7200<=int(x['start_frame'])<(p+1)*7200]; inn=[x for x in r if math.hypot((float(x['start_x'])+float(x['end_x']))/2-640,(float(x['start_y'])+float(x['end_y']))/2-360)<310]
        if len(inn)>=15: print(v[-31:-9],p,'runs',len(r),'in circle',len(inn),'dances',len({x['dance'] for x in inn}),'mean angle, agreement',cm([float(x['angle']) for x in inn]))
