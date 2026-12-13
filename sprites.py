import json,subprocess,numpy as np
SR=24000
def dec(p):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.int16)
def sprite(files,out):
    parts=[np.zeros(int(SR*.3),np.int16)];off={};pos=len(parts[0])
    for k,f in files:
        a=dec(f);off[k]=[round(pos/SR,3),round(len(a)/SR,3)];parts+=[a,np.zeros(int(SR*.6),np.int16)];pos+=len(a)+int(SR*.6)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','64k',out],input=np.concatenate(parts).tobytes(),check=True)
    return off
m=json.load(open('words/map.json'));wids=sorted(set(m.values()),key=lambda w:int(w[1:]))
M=json.load(open('master.json'));counts=M['counts']
ids=[f'{s}-{i}' for s,n in counts for i in range(n)]
OFF={'w':{},'p':{},'x':{},'d':{}}
for v,wd,ad,suf in [('f','words','audio2',''),('m','words-m','audio-m','-m')]:
    OFF['w'][v]=sprite([(w,f'{wd}/{w}.mp3') for w in wids],f'words{suf}.mp3')
    OFF['p'][v]=sprite([(i,f'{ad}/{i}.mp3') for i in ids],f'phrases{suf}.mp3')
    OFF['x'][v]=sprite([(i,f'{ad}/{i}-sp.mp3') for i in ids],f'phrases{suf}-sp.mp3')
    OFF['d'][v]=sprite([(i,f'{ad}/{i}-md.mp3') for i in ids],f'phrases{suf}-md.mp3')
json.dump(OFF,open('offsets.json','w'),separators=(',',':'))
dids=[d['id'] for d in M['dlines']];DOFF={'dp':{},'dd':{},'dx':{}}
for v,dd,suf in [('f','dlg',''),('m','dlg-m','-m')]:
    DOFF['dp'][v]=sprite([(i,f'{dd}/{i}.mp3') for i in dids],f'dlg{suf}.mp3')
    DOFF['dd'][v]=sprite([(i,f'{dd}/{i}-md.mp3') for i in dids],f'dlg{suf}-md.mp3')
    DOFF['dx'][v]=sprite([(i,f'{dd}/{i}-sp.mp3') for i in dids],f'dlg{suf}-sp.mp3')
json.dump(DOFF,open('doffsets.json','w'),separators=(',',':'))
print('ok')
