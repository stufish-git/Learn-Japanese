import json,os,sys,subprocess,numpy as np,onnxruntime as o,kokoro_onnx
from misaki import ja
sys.path.insert(0,'/home/claude')
vocab=json.load(open(os.path.join(os.path.dirname(kokoro_onnx.__file__),'config.json')))['vocab']
sess=o.InferenceSession('/tmp/model_duronly.onnx');g2p=ja.JAG2P()
fix=json.load(open('fix.json'))
def ph(t):r=g2p(t);return r[0] if isinstance(r,tuple) else r
VS={v:np.fromfile(f'{v}.bin',dtype=np.float32).reshape(-1,1,256) for v in ['jf_alpha','jm_kumo']}
def dur_model(p,voice,speed):
    ids=[vocab[c] for c in p if c in vocab][:510]
    out=sess.run(None,{'input_ids':np.array([[0,*ids,0]],dtype=np.int64),'style':VS[voice][len(ids)],'speed':np.array([speed],dtype=np.float32)})
    fr=out[0].squeeze().astype(int).tolist();return sum(fr)*600/24000, fr
def fdur(f):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True);return float(r.stdout)
M=json.load(open('/home/claude/master.json'))
jobs=[(x['id'],[x['tts'],fix.get(x['ja'],x['ja']),x['ja'].replace('／','、'),fix.get(x['ja'],x['ja'].replace('／','、'))],'p') for x in M['master']]
jobs+=[(d['id'],[d['tts']],'d') for d in M['dlines']]
OUT={};bad=[]
for vk,voice,ad,dd in [('f','jf_alpha','/home/claude/audio2','/home/claude/dlg'),('m','jm_kumo','/home/claude/audio-m','/home/claude/dlg-m')]:
    for sp,suf in [(1.0,''),(0.8,'-md')]:
        for k,cands,kind in jobs:
            f=f"{ad if kind=='p' else dd}/{k}{suf}.mp3";real=fdur(f)
            best=None
            for t in dict.fromkeys(cands):
                p=ph(t);d,fr=dur_model(p,voice,sp)
                err=abs(real-(d+0.25)-0.062)
                if best is None or err<best[0]:best=(err,t,p,fr)
                if err<0.012:break
            OUT[f'{vk}|{sp}|{k}']={'t':best[1],'p':best[2],'fr':best[3]}
            if best[0]>=0.03:bad.append((vk,sp,k,round(best[0],3)))
json.dump(OUT,open('/home/claude/timings_raw.json','w'),ensure_ascii=False)
print('clips',len(OUT),'unmatched',len(bad),bad[:15])
