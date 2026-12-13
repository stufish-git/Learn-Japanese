import sys,os,json,re,subprocess,numpy as np
sys.path.insert(0,'/home/claude')
from kokoro_onnx import Kokoro
SR=24000
S=json.load(open('/tmp/S.json'));M=json.load(open('/home/claude/master.json'))
ids=[x['id'] for x in M['master']]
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
for vk,aud,env_v,suf in [('f','/home/claude/audio2','bf_emma',''),('m','/home/claude/audio-m','bm_george','-m')]:
    parts=[sil(.3)];pos=len(parts[0]);U={}
    def add(w):
        global pos;parts.append(w);pos+=len(w)
    for id_ in ids:
        en=row[id_][0];s,_=k.create(en_text(en),voice=env_v,speed=1.0,lang='en-gb')
        ce=norm(trim(np.asarray(s,dtype=np.float32)));ja=norm(trim(dec(f'{aud}/{id_}.mp3')));js=norm(trim(dec(f'{aud}/{id_}-sp.mp3')))
        st=pos;c={}
        add(chime);add(sil(.35))
        c['en']=pos;add(ce);add(sil(.7))
        c['ja']=pos;add(ja);add(sil(.8))
        c['slow']=pos;add(js);add(sil(.8))
        c['ja2']=pos;add(ja);add(sil(.4))
        c['you']=pos;add(sil(max(3.0,1.6*len(ja)/SR+1.0)))
        add(sil(.5));end=pos;add(sil(.6))   # .6 s margin after each block so the jump never clips speech
        U[id_]=[r2(st/SR),r2((end-st)/SR)]+[r2((c[k]-st)/SR) for k in ('en','ja','slow','ja2','you')]
    w=np.concatenate(parts);pcm=(np.clip(w,-1,1)*32767).astype(np.int16)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','40k',f'/home/claude/hf{suf}.mp3'],input=pcm.tobytes(),check=True)
    json.dump(U,open(f'/home/claude/hf{suf}.json','w'),separators=(',',':'))
    print(vk,len(U),'blocks',round(len(w)/SR/60,1),'min')
