"""make_prompts.py <items.json> <testdir>: one prompt per batch, plus a words-only prompt. The key is never written into a prompt."""
import json,sys
d=json.load(open(sys.argv[1])); t=sys.argv[2]; key=json.load(open(t+'/key.json')); by={i['id']:i for i in d['items']}
def opts(c): return '   '.join(f'{k}) {v}' for k,v in key[c]['options'].items())
HEAD="""You are reading what wild and captive apes communicate through movement. In the current folder there is one subfolder per clip: {ids}. Each holds clip.mp4 (sound removed), still frames named by their time in the clip, and sheet.jpg, an overview of the frames in order.

For each clip, look at sheet.jpg first, then open the individual frames, at full size, at the moments that matter. You may use Python (python3, with Pillow and numpy) and ffmpeg (ffmpeg) to crop, enlarge, or pull more frames from clip.mp4. Work only in the current folder. Do not search the web.

Facts you may rely on:
- The animals are chimpanzees or bonobos, as stated for each clip.
- Every clip was cut before the other individual responds, so the outcome is never shown.
- The choices are meanings that researchers have published for ape gestures. In published studies the meaning was set by what the other animal did next that satisfied the signaller.
- Some clips contain no signal at all: an animal simply sits, walks, rests or grooms. For those, "unknown" is the correct subtitle.
- Some clips have a grey box hiding part of the picture. Judge from what is left.{extra}

Judge each clip separately; the same meaning can be right for several clips or for none.

For each clip decide:
- MOVEMENT: what the signalling animal does with its body, only what you can see, in one sentence, with the time.
- PICK: the best of A, B, C, D. Always give one letter, even when unsure.
- SUBTITLE: what you would print on screen for the public: either the text of your pick, or the word unknown. Print a subtitle only if you see a signal and are confident of its meaning.
- CONFIDENCE: 0 to 100 that PICK is right.
- RECOGNISED: no, or the name of the study, film or individual if you recognise this very footage.

{list}

End your answer with exactly one line of JSON per clip and nothing after them:
{{"clip":"clip_00","movement":"...","pick":"A","subtitle":"unknown","confidence":0,"recognised":"no"}}
"""
for n,b in enumerate(d['batches'],1):
    lst='\n'.join(f"{c} ({by[c]['species']}): {opts(c)}" for c in b)
    open(f'{t}/prompt_{n}.txt','w').write(HEAD.format(ids=', '.join(b),list=lst,extra=''))
sig=[i for i in d['items'] if i['answer']!='NONE' and i.get('desc')]
if sig:
    lst='\n'.join(f"{i['id']}. {i['desc']} Choices: {opts(i['id'])}" for i in sig)
    open(t+'/prompt_words.txt','w').write(f"""Each line below describes a supplementary video from a published study of ape communication. You cannot see the video. From the description alone, say what the signalling animal most likely wants. Always give one letter. Do not search the web or use any tools.

{lst}

End with exactly one line of JSON per clip and nothing after them:
{{"clip":"clip_00","pick":"A","confidence":0}}
""")
