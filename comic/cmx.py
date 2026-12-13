import json,sys
sys.path.insert(0,'/home/claude')
from dialogues import DIALOGUES
P=lambda *a:list(a)
CMX=[
 ('izakaya','server',[P('bow','happy'),P('two','smile'),P('point','smile'),P('two','happy'),P('nod','happy'),P('ask','smile'),P('hold','smile','receipt'),P('hold','smile','card'),P('nod','smile'),P('bow','happy')]),
 ('restaurant','cafe',[P('hold','smile','menu'),P('pointUp','smile'),P('nod','happy'),P('ask','unsure'),P('nod','smile'),P('raise','happy')]),
 ('hotel','hotel',[P('wave','smile'),P('ask','smile'),P('nod','smile'),P('ask','smile'),P('give','smile','passport'),P('point','happy'),P('ask','unsure'),P('nod','smile'),P('bow','happy')]),
 ('taxi','driver',[P('idle','smile'),P('give','smile','phone'),P('nod','smile'),P('ask','unsure'),P('nod','smile'),P('point','smile'),P('idle','smile'),P('hold','smile','card'),P('nod','happy')]),
 ('shop','shop',[P('bow','happy'),P('wave','smile'),P('hold','unsure','shirt'),P('point','happy'),P('ask','unsure'),P('nod','smile'),P('give','happy','card'),P('ask','smile')]),
 ('konbini','konbini',[P('ask','smile'),P('nod','happy'),P('hold','smile','chopsticks'),P('nod','smile'),P('hold','smile','bag'),P('wait','smile'),P('idle','smile'),P('think','unsure'),P('hold','smile','suica'),P('point','happy')]),
 ('pharmacy','pharmacist',[P('think','sorry'),P('point','smile'),P('ask','unsure'),P('think','sorry'),P('give','smile','medicine'),P('nod','happy')]),
 ('street','local',[P('wave','happy'),P('wave','smile'),P('bow','happy'),P('bow','happy'),P('ask','smile'),P('think','smile'),P('ask','smile'),P('nod','happy'),P('wave','happy'),P('bow','happy'),P('wave','happy')]),
 ('hotel','hotel',[P('bow','happy'),P('wave','smile'),P('point','smile'),P('nod','happy'),P('wave','happy'),P('wave','happy')]),
 ('konbini','konbini',[P('ask','smile'),P('ask','unsure'),P('think','unsure'),P('wait','unsure'),P('hold','smile','card'),P('nod','happy')]),
 ('cafe','cafe',[P('bow','happy'),P('pointUp','smile'),P('ask','smile'),P('nod','smile'),P('nod','happy'),P('ask','smile')]),
 ('bakery','baker',[P('pointUp','smile'),P('ask','smile'),P('two','smile'),P('two','smile'),P('three','smile'),P('give','happy','bread')]),
 ('market','vendor',[P('ask','smile'),P('point','smile'),P('two','smile'),P('nod','smile'),P('hold','smile','card'),P('sorry','sorry'),P('give','happy','coins')]),
 ('izakaya','server',[P('bow','happy'),P('two','smile'),P('point','smile'),P('ask','unsure'),P('hold','happy','menu'),P('think','unsure'),P('dish','smile'),P('pray','happy')]),
 ('izakaya','server',[P('ask','smile'),P('ask','unsure'),P('hold','happy','sake'),P('nod','smile'),P('nod','happy'),P('raise','happy','glass'),P('raise','smile','glass')]),
 ('hotel','hotel',[P('phone','unsure'),P('phone','sorry'),P('phone','smile'),P('phone','happy'),P('phone','happy')]),
 ('station','station',[P('ask','unsure'),P('point','smile'),P('bow','happy'),P('ask','smile'),P('give','smile','ticket'),P('ask','unsure'),P('pointUp','smile')]),
]
assert len(CMX)==len(DIALOGUES),(len(CMX),len(DIALOGUES))
for i,(bg,role,p) in enumerate(CMX):
    n=len(DIALOGUES[i][2])
    if len(p)!=n: print('COUNT MISMATCH',i,DIALOGUES[i][1],len(p),n)
json.dump([{'bg':bg,'role':role,'p':p} for bg,role,p in CMX],open('cmx.json','w'),separators=(',',':'))
print('ok',len(CMX))
