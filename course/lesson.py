import sys,re,json,subprocess,numpy as np
sys.path.insert(0,'/home/claude/kk')
from kokoro_onnx import Kokoro
import synth as S
k=Kokoro('/home/claude/kk/model.onnx','/home/claude/kk/en_voices.npz')
SR=24000; TV='bm_george'; JV='jf_alpha'
def trim(w,th=.01):
    i=np.where(np.abs(w)>th)[0]; return w[max(0,i[0]-240):i[-1]+480] if len(i) else w
def norm(w,pk=.9): return w/(np.max(np.abs(w))+1e-9)*pk
CJ,CE={},{}
def J(t,sp=1.0):
    key=(t,sp)
    if key not in CJ:
        p=S.ph(t); ids=[S.vocab[c] for c in p if c in S.vocab]
        vs=np.fromfile(f'/home/claude/kk/{JV}.bin',np.float32).reshape(-1,1,256)
        w=S.sess.run(None,{'input_ids':np.array([[0,*ids,0]],np.int64),'style':vs[len(ids)],'speed':np.array([sp],np.float32)})[0].squeeze()
        CJ[key]=norm(trim(w),.85)
    return CJ[key]
def E_(t):
    if t not in CE:
        s,_=k.create(t,voice=TV,speed=1.0,lang='en-gb'); CE[t]=norm(trim(np.asarray(s,np.float32)))
    return CE[t]
gap=lambda s:np.zeros(int(SR*s),np.float32)
class L:
    def __init__(s):s.a=[];s.ch=[];s.n=0
    def t(s):return sum(len(x) for x in s.a)/SR
    def m(s,title):s.ch.append([title,round(s.t(),2)])
    def g(s,text):
        parts=re.split(r'\{([^}]*)\}',text)
        for i,p in enumerate(parts):
            if i%2: s.a+= [gap(.1),J(p),gap(.12)]
            elif p.strip(' ,'):
                q=p.strip(); 
                if q[0] in ',.?:': q=q[1:].strip()
                if q: s.a.append(E_(q)); 
        s.a.append(gap(.6))
    def j(s,x):s.a+=[J(x),gap(.6)]
    def p(s,x):s.a.append(gap(1.3+1.8*len(J(x))/SR))
    def y(s,x):s.p(x);s.j(x);s.a.append(gap(.3))
    def sl(s,parts):
        for q in parts:s.a+=[J(q,.9),gap(.45)]
        s.a.append(gap(.35))
    def sp(s,parts):
        for q in parts:s.a+=[J(q),gap(.5)]
        s.a.append(gap(.3))
    def syl(s,x):s.a+=[J(x,.9),gap(.8)]
    def teach(s,full,line,keys=(),parts=None):
        s.g(line)
        for k in keys:s.syl(k)
        if parts:
            s.g("In a sentence, it's said like this.");s.sp(parts);s.g("And at normal speed.");s.j(full)
        else:s.j(full)
    def chain(s,xs):
        for x in xs:s.j(x);s.p(x)
        s.j(xs[-1])
    def save(s,out):
        w=np.concatenate(s.a); pcm=(np.clip(w,-1,1)*32767).astype(np.int16)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','24000','-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5','-b:a','64k',out],input=pcm.tobytes(),check=True)
        json.dump(s.ch,open(out[:-4]+'.json','w'),ensure_ascii=False)
        print(out,round(len(w)/SR/60,1),'min',s.ch)
