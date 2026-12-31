import json,sys,random
K=json.load(open('test/key.json'));random.Random(7).shuffle(K)
p="""Below are passages from typed transcripts of recorded White House conversations from 1972 and 1973. In each, one stretch the typist could not hear is marked <<<HERE>>>. Other places marked ___ are also unheard, ignore them. There is no audio. For every passage give your single best guess at the exact words spoken at <<<HERE>>> (usually one to six words). Always guess. Answer only with a JSON object mapping passage number to guessed words.

"""
m={}
for i,k in enumerate(K,1):
    m[i]=k['id'];p+=f"[{i}] ...{k['pre_text']} <<<HERE>>> {k['post_text']}...\n\n"
open('out/noaudio/prompt.txt','w').write(p);json.dump(m,open('out/noaudio/map.json','w'))
