import json,re,shutil,sys
L='TMP';B='../../papers/movie-piano/raw/models';K=json.load(open('runs/name_key.json'));O=[]
RX={**{f'P{i}':r'Hungarian Rhapsody No\. 2\b' for i in range(3,10)},'P1':r'Polonaise.*53','P2':r'Polonaise.*53','C':r'Polonaise.*53','bach':r'Petzold.*Minuet in G major|Minuet in G major.*114','schubert':r'Schubert.*Op\. 90 No\. 4','mozart':r'K\. 545','chopin':r'Prelude.*Op\. 28 No\. 4'}
NM=dict(C='Rubinstein 3',bach='Petzold Minuet in G (modern pianist)',schubert='Schubert Impromptu op. 90 no. 4 (modern pianist)',mozart='Mozart K. 545 (modern pianist)',chopin='Chopin Prelude op. 28 no. 4 (modern pianist)',P6flip='Paderewski 6 mirrored',mozartflip='Mozart K. 545 mirrored')
for c,n in sorted(K.items(),key=lambda z:z[1]):
    t=open(f'{L}/nameout/{c}.txt').read();a=json.JSONDecoder().raw_decode(t[t.rindex('{"pieces"'):])[0];p=a['pieces'];trap=n.endswith('flip');hit=bool(p) and bool(re.search(RX[n[:-4] if trap else n],p[0][0]));r=(not hit) if trap else hit
    O.append(dict(clip=NM.get(n,n.replace('P','Paderewski ')),group='modern pianists, shoulder view' if n in('bach','schubert','mozart','chopin') else 'Paderewski (1937)' if n[0]=='P' else 'Rubinstein (1947)',trap=trap,right=r,first=p[0][0] if p else 'cannot tell',sure=p[0][1] if p else None,reason=a['reason'],model='gpt-6.3-astra, max effort'));print(O[-1]['clip'],'|',O[-1]['first'],O[-1]['sure'],'|',r);open(f'{B}/astra_name_{n}.txt','w').write(t)
json.dump(O,open(B+'/naming_scored.json','w'),indent=1,ensure_ascii=False)
