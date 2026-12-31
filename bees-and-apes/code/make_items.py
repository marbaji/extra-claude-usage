import json,random
M={'LOOK':'"Look at this."','MATE':'"Let\'s mate."','GROOM':'"Let\'s groom" (groom me, or let me groom you).','FOOD':'"Give me food."','TRAVEL':'"Come on, let\'s go" (one climbs on and is carried).','PLAY':'"Play with me."','AWAY':'"Move away from me."','STOP':'"Stop doing that."'}
T={'9704713':'Declarative referential gesturing in a wild chimpanzee, PNAS 2022','6698263':'Complex Sociality of Wild Chimpanzees Can Emerge from Laterality of Manual Gestures, Human Nature 2019','4642555':'Pointing and pantomime in wild apes?, Scientific Reports 2015','4639733':'Bonobos modify communication signals according to recipient familiarity, Scientific Reports 2015','4876478':'Unpeeling the layers of language: Bonobos and chimpanzees engage in cooperative turn-taking sequences, Scientific Reports 2016','8390869':'Assessing joint commitment as a process in great apes, iScience 2021','3893130':'Multi-modal use of a socially directed call in bonobos, PLOS ONE 2014','11450076':'Idiosyncratic gesture use in a mother-infant dyad in chimpanzees in the wild, Animal Cognition 2024'}
c1='540:300:90:90'; b='960:400:0:0'; h='2000:1500:900:400'
R=[ # src,start,end,answer,mask,crop,species,basis
('PMC9704713.1_pnas.2206486119.sm01.mp4',1.6,7.4,'LOOK',[.36,.08,.80,.95],None,'chimpanzee, adult daughter to mother','Paper: Fiona holds out a leaf to show it; retracts once her mother looks'),
('PMC6698263.1_12110_2019_9347_MOESM7_ESM.avi',0,.95,'MATE',[.2,.2,.72,.8],None,'chimpanzee','Paper Video 1: example of a gesture in mating context pointing out the recipient'),
('PMC6698263.1_12110_2019_9347_MOESM8_ESM.mpg',0,7.0,'GROOM',[.02,.25,.82,.75],None,'chimpanzee','Paper Video 2: getting a partner to move a body part to be groomed'),
('PMC4642555.1_srep13999-s2.avi',.9,4.2,'MATE',[.25,0,.7,.65],None,'bonobo, female to female','Paper movie 1: foot-pointing asks for genito-genital rubbing; led to it in 85% of single bouts'),
('PMC4642555.1_srep13999-s3.avi',12,21.5,'MATE',[.45,0,.98,.75],None,'bonobo, female to female','Paper movie 2: hip shimmy asks for genito-genital rubbing; 95% of single bouts'),
('PMC4639733.1_srep16442-s1.mov',.3,5.5,'FOOD',[.4,.25,.75,.9],None,'bonobo to a human keeper','Supplementary video S1: request for food, arm up on two legs'),
('PMC4639733.1_srep16442-s2.mov',0,2.0,'FOOD',[.4,.3,.75,.8],None,'bonobo to a human keeper','Supplementary video S2: request for food, clapping hands'),
('PMC4639733.1_srep16442-s3.mov',0,1.35,'FOOD',[.3,.1,.85,1],None,'bonobo to a human keeper','Supplementary video S3: request for food, hand reach'),
('PMC4639733.1_srep16442-s4.mov',0,4.3,'FOOD',[.42,0,.85,1],None,'bonobo to a human keeper','Supplementary video S4: request for food, both arms up'),
('PMC4876478.1_srep25887-s2.avi',0,2.3,'TRAVEL',[.45,.1,.95,1],c1,'bonobo mother to infant','Video S1: bonobo mother initiating joint travel'),
('PMC4876478.1_srep25887-s3.avi',0,1.4,'TRAVEL',[.4,.2,.9,.8],c1,'bonobo infant to mother','Video S2: bonobo infant initiating joint travel'),
('PMC4876478.1_srep25887-s4.avi',0,7.0,'TRAVEL',[.42,.15,.95,1],'650:390:36:46','chimpanzee mother to infant','Video S3: chimpanzee mother initiating joint travel'),
('PMC4876478.1_srep25887-s5.avi',0,31,'TRAVEL',[.15,.1,.5,.9],c1,'chimpanzee infant to mother','Video S4: chimpanzee infant initiating joint travel'),
('PMC8390869.1_mmc2.mp4',33,50,'GROOM',[.1,.1,.5,1],b,'bonobo, male to male','Video S1: Diwani presents his arm; Kelele then grooms that arm'),
('PMC8390869.1_mmc5.mp4',21,23.3,'GROOM',[.35,.15,.75,1],b,'chimpanzee, female to male','Video S4: Macourie touches and pulls Madingo, then grooms him'),
('PMC3893130.1_pone.0084738.s010.mov',22,36.5,'PLAY',[0,.35,.5,1],None,'bonobo','Video S3: play context, ends in mutual play'),
('PMC11450076.1_10071_2024_1904_MOESM2_ESM.mp4',6,23,'TRAVEL',[.1,0,.95,.95],h,'chimpanzee, youngster to mother','Interaction 5: hand on mother\'s eye to start joint travel'),
('PMC8390869.1_mmc3.mp4',11.4,13.6,'NONE',[0,0,0,0],b,'bonobo','Video S2: no communicative signals exchanged'),
('PMC8390869.1_mmc4.mp4',13.5,18,'NONE',[0,0,0,0],b,'chimpanzee','Video S3: no signal and no mutual gaze'),
('PMC8390869.1_mmc7.mp4',30,38,'NONE',[0,0,0,0],None,'bonobo','Video S6: they part without gazing or communicating'),
('PMC6698263.1_12110_2019_9347_MOESM8_ESM.mpg',10,14.8,'NONE',[0,0,0,0],None,'chimpanzee','Steady grooming; my own judgement, not the paper\'s statement'),
('PMC11450076.1_10071_2024_1904_MOESM2_ESM.mp4',30,33.5,'NONE',[0,0,0,0],h,'chimpanzee','Mother lying alone; my own judgement'),
]
rnd=random.Random(7)
while True:
    o=R[:]; rnd.shuffle(o); B=[o[0:6],o[6:12],o[12:17],o[17:22]]
    ok=all(len({x[0] for x in g})==len(g) and 1<=sum(x[3]=='NONE' for x in g)<=2 for g in B)
    if ok: break
it=[]
for k,x in enumerate(o):
    pm=x[0].split('.')[0][3:]
    it.append(dict(id=f'clip_{k+1:02d}',src=x[0],start=x[1],end=x[2],answer=x[3],mask=x[4],crop=x[5],species=x[6].split(',')[0].split(' ')[0],basis=x[7],desc=f'Species and pair: {x[6]}. Paper: {T[pm]}.'))
json.dump(dict(meanings=M,items=it,batches=[[f'clip_{i+1:02d}' for i in r] for r in (range(0,6),range(6,12),range(12,17),range(17,22))]),open('items-2026-12-30.json','w'),indent=1)
P=[('PMC9814361.1_41598_2022_25814_MOESM2_ESM.mp4',0,8.2,'MATE',[.2,.15,.9,1],None),('PMC9814361.1_41598_2022_25814_MOESM3_ESM.mp4',0,8.5,'MATE',[.3,.2,.7,.9],None),('PMC3893130.1_pone.0084738.s009.mov',9,14.5,'NONE',[0,0,0,0],None)]
json.dump(dict(meanings=M,items=[dict(id=f'prac_{k+1:02d}',src=x[0],start=x[1],end=x[2],answer=x[3],mask=x[4],crop=x[5],species='chimpanzee' if k<2 else 'bonobo',basis='practice only: leaf-modifying gestures are mostly sexual solicitation (71% and 80% in the two groups); clip context not stated' if k<2 else 'practice: sitting, no visible gesture',desc='') for k,x in enumerate(P)],batches=[['prac_01','prac_02','prac_03']]),open('items-practice-2026-12-30.json','w'),indent=1)
print([ (i['id'],i['answer']) for i in it])
