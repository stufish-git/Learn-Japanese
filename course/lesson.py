import sys,re,json,subprocess,numpy as np
sys.path.insert(0,'/home/claude/kk')
from kokoro_onnx import Kokoro
import synth as S
from syl import morae_from_phonemes
import onnxruntime as ort, os, pickle
k=Kokoro('/home/claude/kk/model.onnx','/home/claude/kk/en_voices.npz')
SR=24000; TV='bm_george'; JV='jf_alpha'
def trim(w,th=.01):
    i=np.where(np.abs(w)>th)[0]; return w[max(0,i[0]-240):i[-1]+480] if len(i) else w
# The voice model with its own duration output exposed (made by make_dur_model.py): gives the audio AND when each mora starts.
# The audio is sample-for-sample what model.onnx gives.
DUR=ort.InferenceSession('/home/claude/kk/model_dur.onnx')
def head(w,th=.01):
    i=np.where(np.abs(w)>th)[0]; return max(0,i[0]-240) if len(i) else 0
def norm(w,pk=.9): return w/(np.max(np.abs(w))+1e-9)*pk
CJ,CE,MO={},{},{}   # MO: mora start times (s) inside each Japanese clip
def J(t,sp=1.0):
    key=(t,sp)
    if key not in CJ:
        p=S.ph(t); ids=[S.vocab[c] for c in p if c in S.vocab]
        vs=np.fromfile(f'/home/claude/kk/{JV}.bin',np.float32).reshape(-1,1,256)
        w,fr=DUR.run(None,{'input_ids':np.array([[0,*ids,0]],np.int64),'style':vs[len(ids)],'speed':np.array([sp],np.float32)});w=w.squeeze();fr=fr.squeeze().astype(int).tolist()
        MO[key]=[round(x-head(w)/SR,3) for x in morae_from_phonemes(p,fr,S.vocab)]
        CJ[key]=norm(trim(w),.85)
    return CJ[key]
def E_(t):
    if t not in CE:
        s,_=k.create(t,voice=TV,speed=1.0,lang='en-gb'); CE[t]=norm(trim(np.asarray(s,np.float32)))
    return CE[t]
gap=lambda s:np.zeros(int(SR*s),np.float32)
class L:
    # s.tl is the transcript timeline, one entry per thing heard (times in seconds):
    #   ['g', start, end, [[text] or [kana, start, end], ...]]   teacher line
    #   ['j', start, end, kind, [[kana, start, speed], ...]]      Japanese; kind: listen / slow (syllables) / words
    #   ['p', start, end, kana]                                  pause for the learner
    def __init__(s):s.a=[];s.ch=[];s.n=0;s.tl=[]
    def _j(s,kind,xs,sp,gaps,tail=0):
        t0=s.t();ps=[]
        for x in xs:
            ps.append([x,round(s.t(),3),sp]);s.a+=[J(x,sp)];end=s.t();s.a.append(gap(gaps))
        s.a+=[gap(tail)] if tail else [];s.tl.append(['j',round(t0,3),round(end,3),kind,ps])
    def t(s):return sum(len(x) for x in s.a)/SR
    def m(s,title):s.ch.append([title,round(s.t(),2)])
    def g(s,text):
        parts=re.split(r'\{([^}]*)\}',text);t0=s.t();tp=[]
        for i,p in enumerate(parts):
            if i%2:
                s.a.append(gap(.1));q0=s.t();s.a.append(J(p));tp.append([p,round(q0,3),round(s.t(),3)]);s.a.append(gap(.12))
            else:tp.append([p])
            if i%2==0 and p.strip(' ,'):
                q=p.strip(); 
                if q[0] in ',.?:': q=q[1:].strip()
                if q: s.a.append(E_(q)); 
        s.tl.append(['g',round(t0,3),round(s.t(),3),tp]);s.a.append(gap(.6))
    def j(s,x):s._j('listen',[x],1.0,.6)
    def p(s,x):t0=s.t();s.a.append(gap(1.3+1.8*len(J(x))/SR));s.tl.append(['p',round(t0,3),round(s.t(),3),x])
    def y(s,x):s.p(x);s.j(x);s.a.append(gap(.3))
    def sl(s,parts):
        s._j('slow',parts,.9,.45,.35)
    def sp(s,parts):
        s._j('words',parts,1.0,.5,.3)
    def syl(s,x):s._j('slow',[x],.9,.8)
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
        json.dump({'dur':len(w)/SR,'tl':s.tl,'mo':[[k[0],k[1],v,round(len(CJ[k])/SR,3)] for k,v in MO.items()]},open(out[:-4]+'.timeline.json','w'),ensure_ascii=False)
        print(out,round(len(w)/SR/60,1),'min',s.ch)
