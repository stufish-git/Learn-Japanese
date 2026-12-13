# Remove one phrase from the older recorded Hands-free sessions (learn/, learn-m/): cut its audio and shift later cues.
# Usage: python3 cut_old_track.py REPO PHRASE_ID   e.g. /home/claude/learn-japanese basics-7
import json,subprocess,sys,numpy as np
SR=24000
repo,pid=sys.argv[1:3]
def dec(p):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.int16)
def shift(c,d):
    out={}
    for k,v in c.items():
        if k=='w':out[k]=[[round(a-d,2),b] for a,b in v]
        elif isinstance(v,(int,float)) and k!='id':out[k]=round(v-d,2)
        else:out[k]=v
    return out
for folder in ['learn','learn-m']:
    T=json.load(open(f'{repo}/{folder}/tracks.json'))
    for t in T:
        cs=t.get('cues',[]);idx=[i for i,c in enumerate(cs) if c.get('id')==pid]
        if not idx:continue
        i=idx[0];a=cs[i]['t'];b=cs[i+1]['t'] if i+1<len(cs) else None
        f=f'{repo}/{folder}/{t["id"]}.mp3';w=dec(f)
        if b is None:b=len(w)/SR
        d=b-a;w=np.concatenate([w[:int(a*SR)],w[int(b*SR):]])
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','40k',f],input=w.tobytes(),check=True)
        t['cues']=cs[:i]+[shift(c,d) for c in cs[i+1:]]
        if 'dur' in t:t['dur']=round(t['dur']-d,1)
        print(folder,t['id'],'cut',round(d,2),'s')
    json.dump(T,open(f'{repo}/{folder}/tracks.json','w'),ensure_ascii=False,separators=(',',':'))
