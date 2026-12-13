import json,os,sys,subprocess,numpy as np,onnxruntime as o,kokoro_onnx,re
sys.path.insert(0,'/home/claude');sys.path.insert(0,'/home/claude/kk')
from misaki import ja
from syl import morae_from_phonemes,romaji_units,ja_units
from breakdown import B
vocab=json.load(open(os.path.join(os.path.dirname(kokoro_onnx.__file__),'config.json')))['vocab']
sess=o.InferenceSession('/tmp/model_duronly.onnx');g2p=ja.JAG2P()
def ph(t):r=g2p(t);return r[0] if isinstance(r,tuple) else r
VS={v:np.fromfile(f'{v}.bin',dtype=np.float32).reshape(-1,1,256) for v in ['jf_alpha','jm_kumo']}
def frames(p,voice,speed):
    ids=[vocab[c] for c in p if c in vocab][:510]
    return sess.run(None,{'input_ids':np.array([[0,*ids,0]],dtype=np.int64),'style':VS[voice][len(ids)],'speed':np.array([speed],dtype=np.float32)})[0].squeeze().astype(int).tolist()
SR=24000
def dec(p):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.int16).astype(np.float32)/32768
T=json.load(open('/home/claude/timings_raw.json'))
M=json.load(open('/home/claude/master.json'));wmap=json.load(open('/home/claude/words/map.json'))
ids=[x['id'] for x in M['master']]
# --- word clips: mora times within the trimmed clip, and trimmed length
WC={}
def word_morae(text,vk,voice,wd):
    key=(text,vk)
    if key in WC:return WC[key]
    p=ph(text);fr=frames(p,voice,0.85);m=morae_from_phonemes(p,fr,vocab)
    w=dec(f'{wd}/{wmap[text]}.mp3');i=np.where(np.abs(w)>0.01)[0]
    a=max(0,i[0]-240) if len(i) else 0;b=(i[-1]+480) if len(i) else len(w)
    res=([0.1+t-a/SR for t in m],(min(b,len(w))-a)/SR);WC[key]=res;return res
TIM={'p':{'f':{},'m':{}},'d':{'f':{},'m':{}},'x':{'f':{},'m':{}}}
UNITS={};bad=[]
for vk,voice,wd in [('f','jf_alpha','/home/claude/words'),('m','jm_kumo','/home/claude/words-m')]:
    for i in ids:
        for key,sp in [('p','1.0'),('d','0.8')]:
            r=T[f'{vk}|{sp}|{i}'];m=morae_from_phonemes(r['p'],r['fr'],vocab)
            TIM[key][vk][i]=[round(0.1+t,3) for t in m]
        s,n=i.rsplit('-',1);chunks=B[s][int(n)]
        cur=0.1;mm=[]
        for k,c in enumerate(chunks):
            if k:cur+=0.45
            ms,L=word_morae(c[3] or c[0],vk,voice,wd);mm+=[round(cur+t,3) for t in ms];cur+=L
        TIM['x'][vk][i]=mm
# --- text units per phrase
S=json.load(open('/tmp/S.json'))
for s,rows in S.items():
    for n,row in enumerate(rows):
        i=f'{s}-{n}';ro=row[2];jaT=row[1]
        ru=romaji_units(ro);rm=sum(u[1] for u in ru)
        ju=ja_units(jaT,B[s][n]);jm=sum(g[2] for g in ju) if ju else None
        counts={k:len(TIM[k][v][i]) for k in 'pdx' for v in 'fm'}
        ok_r=all(c==rm for c in counts.values())
        UNITS[i]={'r':[[u[0],u[1]] for u in ru] if ok_r else None,'j':[[g[0],g[1],g[2]] for g in ju] if (ju and jm==rm and ok_r) else None}
        if not ok_r or UNITS[i]['j'] is None:bad.append((i,ro,rm,jm,sorted(set(counts.values()))))
json.dump({'T':TIM,'U':UNITS},open('/home/claude/tim.json','w'),ensure_ascii=False,separators=(',',':'))
print('phrases',len(UNITS),'romaji ok',sum(1 for u in UNITS.values() if u['r']),'japanese ok',sum(1 for u in UNITS.values() if u['j']))
for b in bad:print(' ',b)

# ---------------- dialogue lines ----------------
from dialogues import DIALOGUES
key=lambda t:re.sub(r'[？！、。…\s]','',t)
DT={'p':{'f':{},'m':{}},'d':{'f':{},'m':{}},'x':{'f':{},'m':{}}};DU={};dbad=[]
lines={}
for sec,title,ls in DIALOGUES:
    for L in ls:
        a=M['dmap'][key(L[4] or L[2])]
        if a not in lines:lines[a]=L
for vk,voice,wd in [('f','jf_alpha','/home/claude/words'),('m','jm_kumo','/home/claude/words-m')]:
    for a,L in lines.items():
        for k,sp in [('p','1.0'),('d','0.8')]:
            r=T[f'{vk}|{sp}|{a}'];DT[k][vk][a]=[round(0.1+t,3) for t in morae_from_phonemes(r['p'],r['fr'],vocab)]
        cur=0.1;mm=[]
        for k,c in enumerate(L[5]):
            if k:cur+=0.45
            ms,Ln=word_morae(c[3] or c[0],vk,voice,wd);mm+=[round(cur+t,3) for t in ms];cur+=Ln
        DT['x'][vk][a]=mm
for a,L in lines.items():
    ru=romaji_units(L[3]);rm=sum(u[1] for u in ru)
    ju=ja_units(L[2],L[5]);jm=sum(g[2] for g in ju) if ju else None
    cnt=set(len(DT[k][v][a]) for k in 'pdx' for v in 'fm')
    okr=cnt=={rm};okj=okr and ju is not None and jm==rm
    DU[a]={'r':[[u[0],u[1]] for u in ru] if okr else None,'j':[[g[0],g[1],g[2]] for g in ju] if okj else None}
    if not okj:dbad.append((a,L[3],rm,jm,sorted(cnt)))
D=json.load(open('/home/claude/tim.json'));D['DT']=DT;D['DU']=DU
json.dump(D,open('/home/claude/tim.json','w'),ensure_ascii=False,separators=(',',':'))
print('dialogue lines',len(DU),'fully matched',sum(1 for u in DU.values() if u['j']))
for b in dbad:print('  ',b)
