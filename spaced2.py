import json,subprocess,numpy as np,sys,re
sys.path.insert(0,'/home/claude')
from breakdown import B
from dialogues import DIALOGUES
SR=24000
wmap=json.load(open('words/map.json'));M=json.load(open('master.json'))
key=lambda t:re.sub(r'[？！、。…\s]','',t)
def dec(p):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.int16).astype(np.float32)/32768
def trim(w,th=0.01):
    i=np.where(np.abs(w)>th)[0]
    return w[max(0,i[0]-240):i[-1]+480] if len(i) else w
jobs=[]
for s,n in M['counts']:
    for i in range(n): jobs.append((B[s][i],'aud',f'{s}-{i}'))
seen=set()
for sec,title,lines in DIALOGUES:
    for L in lines:
        a=M['dmap'][key(L[4] or L[2])]
        if a not in seen: seen.add(a);jobs.append((L[5],'dl',a))
for wd,aud,dl in [('words','audio2','dlg'),('words-m','audio-m','dlg-m')]:
    cache={}
    for chunks,kind,name in jobs:
        parts=[np.zeros(int(SR*.1),np.float32)]
        for k,c in enumerate(chunks):
            w=wmap[c[3] or c[0]]
            if w not in cache: cache[w]=trim(dec(f'{wd}/{w}.mp3'))
            if k: parts.append(np.zeros(int(SR*.45),np.float32))
            parts.append(cache[w])
        parts.append(np.zeros(int(SR*.15),np.float32))
        pcm=(np.clip(np.concatenate(parts),-1,1)*32767).astype(np.int16)
        out=f'{aud if kind=="aud" else dl}/{name}-sp.mp3'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','24000','-b:a','56k',out],input=pcm.tobytes(),check=True)
    print('spaced done',wd,len(jobs))
