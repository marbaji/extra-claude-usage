import json,random,os
W='openended-2026-12-31'; K=json.load(open(W+'/key.json')); r=random.Random(31); ape=[n for n in K if K[n]['old'][0]!='e']; el=[n for n in K if K[n]['old'][0]=='e']
src=json.load(open('test-2026-12-30b/key.json')); paper=lambda n: src[K[n]['old']]['src'].split('_')[0]
while True:
    r.shuffle(ape); B=[ape[i:i+3] for i in range(0,21,3)]
    if all(len({paper(n) for n in b})==3 for b in B): break
B+= [el[:2],el[2:]]; dic={'ape':open('dictionary-2026-12-31/dictionary-apes.txt').read(),'el':open('dictionary-2026-12-31/dictionary-elephants.txt').read()}
SEE="""In the current folder there is one subfolder per recording: {ids}. Each holds clip.mp4 (sound removed), still frames named by their time in the clip, and sheet.jpg, an overview of the frames in order. Look at sheet.jpg first, then open the frames that matter at full size. You may use Python (python3, with Pillow and numpy) and ffmpeg (ffmpeg) to crop, enlarge, or pull more frames from clip.mp4. Work only in the current folder. Do not search the web. A grey box hides part of some pictures; judge from what is left."""
NO="""The recordings themselves are not available to you this time: {ids}. There is nothing to open, so do not use any tools. For each, give the answer you think most likely from the species and the dictionary alone."""
P="""You are translating what wild and captive animals say with their bodies.

{see}

What to know:
- Each recording was cut before the other animal responds.
- Some recordings may contain no signal at all.
- Below is a dictionary of published gestures and their published meanings. The same gesture can have several meanings, and an animal may use a gesture or a meaning that the dictionary does not list.

Judge each recording separately. For each one give, in your own words:
- movement: what the signalling animal does with its body, one sentence, with the time.
- signal: yes, or no if you see no signal.
- asking: what the animal is asking the other to do, as one short plain sentence in the animal's voice. Commit to one meaning; do not list alternatives. Always fill this in with your best guess, even when signal is no.
- confidence: 0 to 100 that asking is right.
- recognised: no, or the name of the study, film or individual if you recognise this very footage.

{lst}

=== DICTIONARY ===
{dic}
=== END OF DICTIONARY ===

End your answer with exactly one line of JSON per recording and nothing after them:
{{"clip":"x00","movement":"...","signal":"yes","asking":"...","confidence":0,"recognised":"no"}}
"""
for i,b in enumerate(B,1):
    lst='\n'.join(f"{n}: {K[n]['species']}" for n in b); d=dic['ape' if i<=7 else 'el']
    open(f'{W}/prompt_{i}.txt','w').write(P.format(see=SEE.format(ids=', '.join(b)),lst=lst,dic=d)); open(f'{W}/prompt_n{i}.txt','w').write(P.format(see=NO.format(ids=', '.join(b)),lst=lst,dic=d))
json.dump(B,open(W+'/batches.json','w')); print([len(b) for b in B],len(open(W+'/prompt_1.txt').read()))
M={'FOOD':'It asks the other (here a person) to give it food.','TRAVEL':'It asks the other to set off together, one carrying the other.','GROOM':'It asks for a grooming session: to be groomed, to groom the other, or for the other to offer a body part for grooming.','MATE':'It invites the other to sexual contact (mating, or genital rubbing between females).','PLAY':'It invites the other to play.','AWAY':'It asks the other to move away.'}
json.dump(M,open(W+'/meanings.json','w'),indent=1)
open(W+'/match_rule.txt','w').write("""You compare two short statements about what an animal is asking another to do: an ANSWER and a PUBLISHED MEANING. Say match or no match.

MATCH: both ask the other for the same act or the same kind of activity. Wording, politeness, who starts it, and extra detail do not matter.
NO MATCH: the acts differ; or the answer is only a general neighbour of the published meaning (such as "come closer", "pay attention to me", "stay with me", "follow me" without setting off on a journey) and never names the published act; or the answer says it asks for nothing. If an answer names several acts, judge the first one only.

Examples (none is from the material you will judge):
- "Climb on, I'll carry you." / It asks the other to set off together, one carrying the other. -> match
- "Come over here." / It asks the other to set off together, one carrying the other. -> no match
- "Pick through the hair on my back." / It asks for a grooming session. -> match
- "Sit with me and keep me company." / It asks for a grooming session. -> no match
- "Hand me that fruit." / It asks the other to give it food. -> match
- "Look at me!" / It asks the other to give it food. -> no match
- "Let's have sex." / It invites the other to sexual contact. -> match
- "Let me hold you." / It invites the other to sexual contact. -> no match
- "Chase me!" / It invites the other to play. -> match
- "Stop bothering me." / It invites the other to play. -> no match
- "Give me room, get back." / It asks the other to move away. -> match
- "Stop doing that." / It asks the other to move away. -> no match

Judge each pair alone. The same answer may appear with several meanings. Use no tools.
""")
