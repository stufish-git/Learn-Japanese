# Re-record just the Basics and Basics-explained recorded sessions (older Hands-free tracks), same phrases and order as before.
import sys;sys.path.insert(0,'/home/claude')
from breakdown import B
import os
AUD=os.environ['AUD'];WD=os.environ['WD'];ENV=os.environ['ENV'];OUT=os.environ['OUT']
import json,random,subprocess,numpy as np,re,os
from kokoro_onnx import Kokoro
SR=24000
S=json.load(open('/tmp/S.json'))
counts=[tuple(c) for c in json.load(open('/home/claude/master.json'))['counts']]
names={'basics':'Basics','bar':'Bar','restaurant':'Restaurant','hotel':'Hotel','transport':'Getting around','shopping':'Shopping','help':'Help','konbini':'Convenience store','numbers':'Numbers'}
ids=[f'{s}-{i}' for s,n in counts for i in range(n)]
os.makedirs('/home/claude/en',exist_ok=True)
k=Kokoro('/home/claude/kk/model.onnx','/home/claude/kk/en_voices.npz')
def en_text(t):
    t=t.replace('’',"'").replace('(','').replace(')','')
    t=re.sub(r'\s*/\s*',', or ',t)
    return t
def dec(p):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.int16).astype(np.float32)/32768
def trim(w,th=0.01):
    idx=np.where(np.abs(w)>th)[0]
    return w[max(0,idx[0]-240):idx[-1]+480] if len(idx) else w
def norm(w,peak=0.8): return w/ (np.max(np.abs(w))+1e-9)*peak
t=np.arange(int(SR*.18))/SR
env=np.sin(np.pi*t/t[-1])**2
chime=np.concatenate([0.22*env*np.sin(2*np.pi*880*t),0.22*env*np.sin(2*np.pi*1320*t)])
sil=lambda s:np.zeros(int(SR*s),dtype=np.float32)
def build(order,out):
    parts=[sil(1.0)];cues=[];pos=len(parts[0])
    def add(w):
        nonlocal pos; parts.append(w.astype(np.float32)); pos+=len(w)
    for id_ in order:
        c=clips[id_];cue={'id':id_,'t':round(pos/SR,2)}
        add(chime);add(sil(.35))
        cue['en']=round(pos/SR,2);add(c['en']);add(sil(.7))
        cue['ja']=round(pos/SR,2);add(c['ja']);add(sil(.8))
        cue['slow']=round(pos/SR,2);add(c['js']);add(sil(.8))
        cue['ja2']=round(pos/SR,2);add(c['ja']);add(sil(.4))
        cue['you']=round(pos/SR,2);add(sil(max(3.0,1.6*len(c['ja'])/SR+1.0)))
        add(sil(.6));cues.append(cue)
    w=np.concatenate(parts);pcm=(np.clip(w,-1,1)*32767).astype(np.int16)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','40k',out],input=pcm.tobytes(),check=True)
    return cues,round(len(w)/SR,1)
wmap=json.load(open('/home/claude/words/map.json'))
def speak_en(t):
    t=t.replace('“','').replace('”','').replace('’',"'").replace('…','').replace(' — ',', ').replace('—',', ').replace(' / ',' or ').replace('(','').replace(')','')
    s,_=k.create(t,voice=ENV,speed=1.0,lang='en-gb');return norm(trim(np.asarray(s,dtype=np.float32)))
wclip={w:norm(trim(dec(f'{WD}/{w}.mp3'))) for w in set(wmap.values())}
mclip={}
together=speak_en('All together.')
def build_ex(order,out):
    parts=[sil(1.0)];cues=[];pos=len(parts[0])
    def add(w):
        nonlocal pos; parts.append(w.astype(np.float32)); pos+=len(w)
    for id_ in order:
        sc,i=id_.rsplit('-',1);chunks=B[sc][int(i)];c=clips[id_]
        cue={'id':id_,'t':round(pos/SR,2)}
        add(chime);add(sil(.35))
        cue['en']=round(pos/SR,2);add(c['en']);add(sil(.7))
        cue['ja']=round(pos/SR,2);add(c['ja']);add(sil(1.0))
        cue['w']=[]
        for n,ch in enumerate(chunks):
            if ch[2] not in mclip: mclip[ch[2]]=speak_en(ch[2])
            cue['w'].append([round(pos/SR,2),n])
            add(wclip[wmap[ch[3] or ch[0]]]);add(sil(.45));add(mclip[ch[2]]);add(sil(.8))
        if len(chunks)>1:
            cue['all']=round(pos/SR,2);add(together);add(sil(.4))
        cue['slow']=round(pos/SR,2);add(c['js']);add(sil(.8))
        cue['ja2']=round(pos/SR,2);add(c['ja']);add(sil(.4))
        cue['you']=round(pos/SR,2);add(sil(max(3.0,1.6*len(c['ja'])/SR+1.0)))
        add(sil(.6));cues.append(cue)
    w=np.concatenate(parts);pcm=(np.clip(w,-1,1)*32767).astype(np.int16)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','40k',out],input=pcm.tobytes(),check=True)
    return cues,round(len(w)/SR,1)

ORDER=json.loads(os.environ['ORDER']);EXORDER=json.loads(os.environ['EXORDER'])
clips={}
for id_ in set(ORDER+EXORDER):
    sc,i=id_.rsplit('-',1);en=S[sc][int(i)][0]
    s_,_=k.create(en_text(en),voice=ENV,speed=1.0,lang='en-gb')
    clips[id_]=dict(en=norm(trim(np.asarray(s_,dtype=np.float32))),ja=norm(trim(dec(f'{AUD}/{id_}.mp3'))),js=norm(trim(dec(f'{AUD}/{id_}-sp.mp3'))))
T=json.load(open(f'{OUT}/tracks.json'))
c1,d1=build(ORDER,f'{OUT}/basics.mp3')
c2,d2=build_ex(EXORDER,f'{OUT}/ex-basics.mp3')
for t in T:
    if t['id']=='basics':t['cues'],t['dur']=c1,d1
    if t['id']=='ex-basics':t['cues'],t['dur']=c2,d2
json.dump(T,open(f'{OUT}/tracks.json','w'),separators=(',',':'))
print(OUT,'basics',d1,'ex-basics',d2)
