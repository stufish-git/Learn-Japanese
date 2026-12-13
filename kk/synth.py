import json,os,sys,subprocess,numpy as np,onnxruntime as o,kokoro_onnx
from misaki import ja
vocab=json.load(open(os.path.join(os.path.dirname(kokoro_onnx.__file__),'config.json')))['vocab']
sess=o.InferenceSession('/home/claude/kk/model.onnx')
g2p=ja.JAG2P()
def ph(text):
    r=g2p(text); return r[0] if isinstance(r,tuple) else r
def synth(text,voice,speed,out,phon=None):
    p=phon or ph(text)
    ids=[vocab[c] for c in p if c in vocab][:510]
    vs=np.fromfile(f'/home/claude/kk/{voice}.bin',dtype=np.float32).reshape(-1,1,256)
    w=sess.run(None,{'input_ids':np.array([[0,*ids,0]],dtype=np.int64),'style':vs[len(ids)],'speed':np.array([speed],dtype=np.float32)})[0].squeeze()
    sr=24000
    w=np.concatenate([np.zeros(int(sr*.1)),w,np.zeros(int(sr*.15))])
    pcm=(np.clip(w,-1,1)*32767).astype(np.int16)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','24000','-b:a','56k',out],input=pcm.tobytes(),check=True)
    return p
if __name__=='__main__':
    t='いらっしゃいませ！生ビールをください。'
    for v in ['jf_alpha','jf_nezumi','jf_gongitsune','jf_tebukuro']:
        print(v,synth(t,v,1.0,f'/home/claude/kokoro-{v}.mp3'))
