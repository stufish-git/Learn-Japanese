import json,os,sys,subprocess,numpy as np,onnxruntime as o,kokoro_onnx
sys.path.insert(0,'/home/claude');sys.path.insert(0,'/home/claude/kk')
from misaki import ja
from syl import morae_from_phonemes,romaji_units,ja_units
from breakdown import B
from dialogues import DIALOGUES
from vocab import VOCAB
vocab=json.load(open(os.path.join(os.path.dirname(kokoro_onnx.__file__),'config.json')))['vocab']
sess=o.InferenceSession('/tmp/model_duronly.onnx');g2p=ja.JAG2P()
def ph(t):r=g2p(t);return r[0] if isinstance(r,tuple) else r
VS={v:np.fromfile(f'{v}.bin',dtype=np.float32).reshape(-1,1,256) for v in ['jf_alpha','jm_kumo']}
def frames(p,voice):
    ids=[vocab[c] for c in p if c in vocab][:510]
    return sess.run(None,{'input_ids':np.array([[0,*ids,0]],dtype=np.int64),'style':VS[voice][len(ids)],'speed':np.array([0.85],dtype=np.float32)})[0].squeeze().astype(int).tolist()
def fdur(f):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True);return float(r.stdout)
wmap=json.load(open('/home/claude/words/map.json'))
WT={'f':{},'m':{}};bad=[]
for vk,voice,wd in [('f','jf_alpha','/home/claude/words'),('m','jm_kumo','/home/claude/words-m')]:
    for text,wid in wmap.items():
        p=ph(text);fr=frames(p,voice);err=fdur(f'{wd}/{wid}.mp3')-(sum(fr)*0.025+0.25)-0.062
        if abs(err)>0.03:bad.append((vk,wid,text,round(err,3)))
        WT[vk][wid]=[round(0.1+t,3) for t in morae_from_phonemes(p,fr,vocab)]
# every word as it is displayed: (ja, romaji, reading)
disp={}
for s,ps in B.items():
    for p in ps:
        for c in p:disp[(wmap[c[3] or c[0]],c[0],c[1])]=c
for d in DIALOGUES:
    for L in d[2]:
        for c in L[5]:disp[(wmap[c[3] or c[0]],c[0],c[1])]=c
for s,(t,h,items) in VOCAB.items():
    for en,jaT,ro,tts in items:disp[(wmap[tts or jaT],jaT,ro)]=(jaT,ro,en,tts)
from react_phrases import REACT
RX={}
for l in REACT.values():
    for jaT,ro,en,tts in l:
        disp[(wmap[tts],jaT,ro)]=(jaT.rstrip('！'),ro,en,tts)
WU={};miss=[]
for (wid,jaT,ro),c in disp.items():
    ru=romaji_units(ro);rm=sum(u[1] for u in ru);ju=ja_units(jaT,[c]);jm=sum(g[2] for g in ju) if ju else None
    n={len(WT['f'][wid]),len(WT['m'][wid])}
    if n=={rm} and jm==rm:WU[f'{wid}|{jaT}|{ro}']={'r':[[u[0],u[1]] for u in ru],'j':[[g[0],g[1],g[2]] for g in ju]}
    else:miss.append((jaT,ro,rm,jm,sorted(n)))
D=json.load(open('/home/claude/tim.json'));D['WT']=WT;D['WU']=WU
json.dump(D,open('/home/claude/tim.json','w'),ensure_ascii=False,separators=(',',':'))
print('word clips',len(wmap)*2,'audio mismatches',len(bad),bad[:8])
print('displayed words',len(disp),'matched',len(WU),'unmatched',len(miss));[print('  ',m) for m in miss]
