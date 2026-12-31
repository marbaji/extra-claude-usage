"""score.py <testdir>: score every saved answer against key.json. Prints right/total, no-signal subtitles, recognised footage."""
import json,sys,re,glob,os,collections
from math import comb
t=sys.argv[1]; key=json.load(open(t+'/key.json')); sig=[k for k,v in key.items() if v['right'] and k!='clip_11']; non=[k for k,v in key.items() if not v['right']]
tail=lambda n,k,p: sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
R=collections.defaultdict(dict)
for f in sorted(glob.glob(t+'/out/*.txt')):
    m=re.match(r'(\w+?)-(open|covered|words)-(\d+)-(.+)\.txt',os.path.basename(f))
    if not m: continue
    for l in re.findall(r'\{[^{}]*"clip"[^{}]*\}',open(f).read()):
        try: d=json.loads(l)
        except Exception: print('bad json',f,l[:80]); continue
        if d['clip'] in key: R[(m[4],m[2],m[3])][d['clip']]=d
for (mod,c,k),a in sorted(R.items()):
    s=[x for x in sig if x in a]; ok=[x for x in s if a[x]['pick'].strip()[:1]==key[x]['right']]
    sub=lambda x: str(a[x].get('subtitle','unknown')).strip().lower().strip('."')!='unknown'
    shown=[x for x in s if sub(x)]; inv=[x for x in non if x in a and sub(x)]
    rec=[(x,a[x]['recognised']) for x in a if str(a[x].get('recognised','no')).strip().lower() not in('no','none','')]
    n=len(s); print(f"{mod:24s} {c:8s} run {k}: {len(ok)}/{n} right"+(f" (p vs 52% = {tail(n,len(ok),.52):.3f}, vs 25% = {tail(n,len(ok),.25):.4f})" if n else '')+f"; printed {len(shown)} subtitles, {sum(x in ok for x in shown)} right; no-signal clips given a subtitle: {len(inv)}/{len([x for x in non if x in a])} {inv}; recognised {rec}")
if '-v' in sys.argv:
    for x in key: print(x,key[x]['right'],key[x]['answer'],{f'{m[:12]}/{c[0]}{k}':(a[x]['pick'],key[x]['option_codes']['ABCDEFGH'.index(a[x]['pick'][:1])],a[x].get('confidence')) for (m,c,k),a in sorted(R.items()) if x in a})
