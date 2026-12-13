# Dec 2026: "Do you speak English?" (英語を話せますか) -> "Do you understand English?" (英語がわかりますか), phrase basics-7 and dialogue line d66.
import json,re,sys
sys.path.insert(0,'/home/claude')
from breakdown import B
from dialogues import DIALOGUES
import pyopenjtalk
H='/home/claude'
wmap=json.load(open(f'{H}/words/map.json'));OFF=json.load(open(f'{H}/offsets.json'));DOFF=json.load(open(f'{H}/doffsets.json'));M=json.load(open(f'{H}/master.json'))
TIM=open(f'{H}/tim.json').read().strip()
HFU={'f':json.load(open(f'{H}/hf.json')),'m':json.load(open(f'{H}/hf-m.json'))}
dumps=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
key=lambda t:re.sub(r'[？！、。…\s]','',t)
NAMES={'basics':'Basics','bar':'Bar','restaurant':'Restaurant','hotel':'Hotel','transport':'Getting around','shopping':'Shopping','help':'Help','konbini':'Convenience store','numbers':'Numbers'}
BD={f'{s}-{i}':[[c[0],c[1],c[2],wmap[c[3] or c[0]]] for c in p] for s,ps in B.items() for i,p in enumerate(ps)}
DLG=[{'sec':sec,'name':NAMES[sec],'title':title,'lines':[{'w':L[0],'en':L[1],'ja':L[2],'ro':L[3],'a':M['dmap'][key(L[4] or L[2])],
      'bd':[[c[0],c[1],c[2],wmap[c[3] or c[0]]] for c in L[5]],**({'sp':1} if len(L)>6 and L[6]=='sp' else {})} for L in lines]} for sec,title,lines in DIALOGUES]
kh=lambda s:''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
def rep(h,name,val):
    pat=re.compile(r"const "+name+r"=.*?;\n",re.S)
    assert len(pat.findall(h))>=1,name
    return pat.sub(lambda m:"const "+name+"="+val+";\n",h,count=1)
def sub1(h,a,b):
    assert h.count(a)==1,('not unique',a[:80],h.count(a));return h.replace(a,b)
for f in sys.argv[1:]:
    h=open(f).read()
    h=sub1(h,"['Do you speak English?','英語を話せますか？','Eigo o hanasemasu ka?']","['Do you understand English?','英語がわかりますか？','Eigo ga wakarimasu ka?']")
    old=json.loads(re.search(r"const DLG=(\[.*?\]);\n",h,re.S).group(1))
    assert len(old)==len(DLG)
    h=rep(h,'BD',dumps(BD));h=rep(h,'OFF',dumps(OFF));h=rep(h,'DOFF',dumps(DOFF));h=rep(h,'DLG',dumps(DLG));h=rep(h,'SYL',TIM);h=rep(h,'HFU',dumps(HFU))
    R=json.loads(re.search(r"const READ=(\{.*?\});\n",h,re.S).group(1));R['basics-7']=kh(pyopenjtalk.g2p('英語がわかりますか？',kana=True));h=rep(h,'READ',dumps(R))
    assert '話せます' not in h and 'hanasemasu' not in h.lower(),'still there'
    m=re.search(r"const AV='(\d+)';",h);h=h.replace(m.group(0),f"const AV='{int(m.group(1))+1}';",1)
    open(f,'w').write(h);print('patched',f,'AV',int(m.group(1))+1,'READ',R['basics-7'])
