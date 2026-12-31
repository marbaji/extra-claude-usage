"""Copy the raw outputs the paper needs into the bundle: note lists, costs and line-up records only. No film, no Korean picture, no sound."""
import sys;B=sys.argv[1];sys.argv=['x','base','.6','film_v1']
from filmread import *;import csv,shutil
def w(p,a,h='start_s,midi_key'):np.savetxt(f'{B}/raw/{p}',np.asarray(a)[:,[0,2]] if len(a) else np.zeros((0,2)),fmt=['%.3f','%d'],delimiter=',',header=h,comments='')
for c in('bach','schubert','mozart','chopin'):
    w(f'keys/heldout_{c}.csv',key(c))
    for v in('top','left','right'):w(f'readings/heldout_{c}_{v}.csv',np.load(f'{ROOT}/runs/exam_v1/n_{c}_{v}.npy'));w(f'readings/heldout_{c}_{v}_mirrored.csv',np.load(f'{ROOT}/runs/exam_v1/f_{c}_{v}.npy'))
shutil.copy(f'{ROOT}/runs/exam_v1/results.csv',f'{B}/raw/heldout_exam.csv');shutil.copy(f'{ROOT}/runs/exam_v1/log.txt',f'{B}/raw/heldout_exam_log.txt')
for d in('film_v1','film_rubCD','film_rubCDx','film_detF','film_detG','pad_v1','film_padCh','film_padChx','gim_v1'):
    shutil.copy(f'{ROOT}/runs/{d}/lineup.json',f'{B}/raw/lineup_{d}.json')
    for r in json.load(open(f'{ROOT}/runs/{d}/lineup.json')):
        s=r['shot'];f,a,b=SH[s];w(f'readings/{d}_{s}.csv',np.load(f'{ROOT}/runs/{d}/n_{s}.npy'));k=sound(f);w(f'keys/sound_{s}.csv',k[(k[:,0]>=a)&(k[:,0]<b)]-[a,a,0,0])
C=np.load(f'{ROOT}/runs/naming_costs.npy',allow_pickle=True).item();R=list(csv.DictReader(open(f'{ROOT}/data/maestro/maestro-v3.0.0/maestro-v3.0.0.csv')))
with open(f'{B}/raw/naming_costs.csv','w') as f:
    o=csv.writer(f);K=sorted(C);o.writerow(['composer','title','midi_file']+K);[o.writerow([r['canonical_composer'],r['canonical_title'],r['midi_filename']]+[f'{C[k][i,0]:.5f}' for k in K]) for i,r in enumerate(R)]
for n in('naming_control.json','needle.json','second_route.json','prefix_P5.json','prefix_P2.json'):shutil.copy(f'{ROOT}/runs/{n}',f'{B}/raw/{n}')
np.savetxt(f'{B}/raw/keys/models_mozart_clip.csv',np.load(f'{ROOT}/runs/models_key_X.npy')[:,[0,2]],fmt=['%.3f','%d'],delimiter=',',header='start_s,midi_key',comments='')
json.dump({k:v for k,v in SH.items()},open(f'{B}/raw/shots.json','w'),indent=1)
