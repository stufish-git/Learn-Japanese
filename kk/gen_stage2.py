import sys,json;sys.path.insert(0,'/home/claude')
from synth import synth
from breakdown import B
from dialogues import DIALOGUES
voice,aud,dl,wd=sys.argv[1:5]
M=json.load(open('/home/claude/master.json'))
import os;os.makedirs(dl,exist_ok=True)
for p in M['master']:
    if p['new'] and not os.path.exists(f"{aud}/{p['id']}-md.mp3"):
        synth(p['tts'],voice,1.0,f"{aud}/{p['id']}.mp3");synth(p['tts'],voice,0.8,f"{aud}/{p['id']}-md.mp3")
for d in M['dlines']:
    if os.path.exists(f"{dl}/{d['id']}-md.mp3"): continue
    synth(d['tts'],voice,1.0,f"{dl}/{d['id']}.mp3");synth(d['tts'],voice,0.8,f"{dl}/{d['id']}-md.mp3")
m=json.load(open('/home/claude/words/map.json'))
chunks=[c for s in B.values() for p in s for c in p]+[c for d in DIALOGUES for L in d[2] for c in L[5]]
for c in chunks:
    t=c[3] or c[0]
    if t not in m: m[t]=f'w{len(m)}'
    if not os.path.exists(f'{wd}/{m[t]}.mp3'): synth(t,voice,0.85,f'{wd}/{m[t]}.mp3')
json.dump(m,open('/home/claude/words/map.json','w'),ensure_ascii=False)
print('done',voice,len(m))
