# Staff hands-free blocks (hfs.mp3 / hfs-m.mp3) and sign readings (signs.mp3 / signs-m.mp3).
# Staff lines are spoken by the OTHER voice; English and your reply use your own voice.
# Block: chime, staff Japanese, pause to think, English, your reply, your turn, reply again.
# Lines with no reply: chime, staff Japanese, pause, English, staff Japanese again.
import sys,json,re,subprocess,numpy as np
sys.path.insert(0,'/home/claude');sys.path.insert(0,'/home/claude/kk')
from kokoro_onnx import Kokoro
from synth import synth
from signs import SIGNS
from staff import STAFF
SR=24000
S=json.load(open('/tmp/S.json'))
row={f'{s}-{i}':r for s,rs in S.items() for i,r in enumerate(rs)}
k=Kokoro('/home/claude/kk/model.onnx','/home/claude/kk/en_voices.npz')
def en_text(t):
    t=t.replace('’',"'").replace('(','').replace(')','').replace('＿＿','blank').replace('“','').replace('”','')
    return re.sub(r'\s*/\s*',', or ',t)
def dec(p):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.int16).astype(np.float32)/32768
def trim(w,th=0.01):
    i=np.where(np.abs(w)>th)[0];return w[max(0,i[0]-240):i[-1]+480] if len(i) else w
norm=lambda w,pk=.8:w/(np.max(np.abs(w))+1e-9)*pk
t=np.arange(int(SR*.18))/SR;env=np.sin(np.pi*t/t[-1])**2
chime=np.concatenate([0.22*env*np.sin(2*np.pi*880*t),0.22*env*np.sin(2*np.pi*1320*t)]).astype(np.float32)
sil=lambda s:np.zeros(int(SR*s),dtype=np.float32)
r2=lambda x:round(x,2)
def enc(w,out,br='40k'):
    pcm=(np.clip(w,-1,1)*32767).astype(np.int16)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a',br,out],input=pcm.tobytes(),check=True)
AUD={'f':'/home/claude/audio2','m':'/home/claude/audio-m'}
ENV={'f':'bf_emma','m':'bm_george'}
for vk,suf in [('f',''),('m','-m')]:
    ok='m' if vk=='f' else 'f'
    parts=[sil(.3)];pos=len(parts[0]);U={}
    def add(w):
        global pos;parts.append(w);pos+=len(w)
    for sid,reps in STAFF:
        s,_=k.create(en_text(row[sid][0]),voice=ENV[vk],speed=1.0,lang='en-gb')
        ce=norm(trim(np.asarray(s,dtype=np.float32)));sj=norm(trim(dec(f'{AUD[ok]}/{sid}.mp3')))
        st=pos;c=[]
        add(chime);add(sil(.35))
        c.append(pos);add(sj)                                            # staff Japanese
        c.append(pos);add(sil(max(2.5,1.2*len(sj)/SR+1.0)))              # pause to think
        c.append(pos);add(ce);add(sil(.8))                               # English
        if reps:
            rj=norm(trim(dec(f'{AUD[vk]}/{reps[0]}.mp3')))
            c.append(pos);add(rj);add(sil(.5))                           # your reply
            c.append(pos);add(sil(max(3.0,1.6*len(rj)/SR+1.0)))          # your turn
            c.append(pos);add(rj);add(sil(.4))                           # reply again
        else:
            c.append(pos);add(sj);add(sil(.4))                           # staff once more
        add(sil(.5));end=pos;add(sil(.6))
        U[sid]=[r2(st/SR),r2((end-st)/SR)]+[r2((x-st)/SR) for x in c]
    w=np.concatenate(parts);enc(w,f'/home/claude/hfs{suf}.mp3')
    json.dump(U,open(f'/home/claude/hfs{suf}.json','w'),separators=(',',':'))
    print(vk,len(U),'staff blocks',round(len(w)/SR/60,1),'min')
# sign readings, one sprite per voice
import os;os.makedirs('/home/claude/sg',exist_ok=True);os.makedirs('/home/claude/sg-m',exist_ok=True)
SG={}
for vk,voice,d,suf in [('f','jf_alpha','/home/claude/sg',''),('m','jm_kumo','/home/claude/sg-m','-m')]:
    parts=[sil(.3)];pos=len(parts[0]);off={}
    for s in SIGNS:
        f=f'{d}/{s[0]}.mp3'
        if not os.path.exists(f):synth(s[2],voice,0.85,f)
        a=trim(dec(f));off[s[0]]=[round(pos/SR,3),round(len(a)/SR,3)];parts+=[a,sil(.6)];pos+=len(a)+int(SR*.6)
    enc(np.concatenate(parts),f'/home/claude/signs{suf}.mp3','56k');SG[vk]=off
json.dump(SG,open('/home/claude/sgoff.json','w'),separators=(',',':'))
print('signs',len(SIGNS))
