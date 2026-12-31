import re,glob,json
pat=re.compile(r'PROJECT_FOLDER|round2|key\.json|location-2026|galopin|zenodo|feeder|hand-read|2022-6-2|curl |https?://|Record_20|/work/|\.codex/sessions|\.claude/projects|find / |find ~|ls ~|ls /|mdfind|ps aux',re.I)
P=open('prompt.txt').read()
for f in sorted(glob.glob('out/*-astra.log'))+sorted(glob.glob('out/*.jsonl')):
    t=open(f,errors='replace').read()
    if f.endswith('jsonl'):
        c=[]
        for l in t.splitlines():
            try: d=json.loads(l)
            except Exception: continue
            m=d.get('message') or {}
            for b in (m.get('content') or []) if isinstance(m.get('content'),list) else []:
                if isinstance(b,dict) and b.get('type')=='tool_use': c.append(json.dumps(b['input']))
        t='\n'.join(c)
    hits=[(m.group(0),t[max(0,m.start()-50):m.end()+70].replace('\n',' ')) for m in pat.finditer(t)]
    hits=[h for h in hits]
    print(f[4:],len(t),len(hits),hits[:3])
