import sys;sys.path.insert(0,'/home/claude')
from breakdown import B
import os
AUD=os.environ['AUD'];WD=os.environ['WD'];ENV=os.environ['ENV'];OUT=os.environ['OUT']
import json,random,subprocess,numpy as np,re,os
from kokoro_onnx import Kokoro
SR=24000
rows=json.load(open('/home/claude/rows.json'))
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
clips={}
for id_,(en,ja,ro) in zip(ids,rows):
    s,_=k.create(en_text(en),voice=ENV,speed=1.0,lang='en-gb')
    clips[id_]=dict(en=norm(trim(np.asarray(s,dtype=np.float32))),ja=norm(trim(dec(f'{AUD}/{id_}.mp3'))),js=norm(trim(dec(f'{AUD}/{id_}-sp.mp3'))))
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
os.makedirs(OUT,exist_ok=True)
tracks=[]
rng=random.Random(2026)
for n,L in enumerate('ABC'):
    o=ids[:];rng.shuffle(o)
    cues,d=build(o,f'{OUT}/mix-{L.lower()}.mp3')
    tracks.append({'id':f'mix-{L.lower()}','name':f'Full mix {L}','group':'mix','dur':d,'cues':cues})
for s,n in counts:
    o=[f'{s}-{i}' for i in range(n)];rng.shuffle(o)
    cues,d=build(o,f'{OUT}/{s}.mp3')
    tracks.append({'id':s,'name':names[s],'group':'section','dur':d,'cues':cues})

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
for s,n in counts:
    o=[f'{s}-{i}' for i in range(n)]
    cues,d=build_ex(o,f'{OUT}/ex-{s}.mp3')
    tracks.append({'id':'ex-'+s,'name':names[s]+' — explained','group':'explained','dur':d,'cues':cues})
json.dump(tracks,open(f'{OUT}/tracks.json','w'),separators=(',',':'))
for t in tracks: print(t['id'],t['dur'])
