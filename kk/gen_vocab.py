import sys,json,os;sys.path.insert(0,'/home/claude')
from synth import synth
from vocab import VOCAB
m=json.load(open('/home/claude/words/map.json'))
for s,(t,h,items) in VOCAB.items():
    for en,ja,ro,tts in items:
        k=tts or ja
        if k not in m:m[k]=f'w{len(m)}'
json.dump(m,open('/home/claude/words/map.json','w'),ensure_ascii=False)
for voice,wd in [('jf_alpha','/home/claude/words'),('jm_kumo','/home/claude/words-m')]:
    for s,(t,h,items) in VOCAB.items():
        for en,ja,ro,tts in items:
            f=f"{wd}/{m[tts or ja]}.mp3"
            if not os.path.exists(f):synth(tts or ja,voice,0.85,f)
print('vocab words',len(m))
