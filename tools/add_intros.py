import json,re,sys
sys.path.insert(0,'/home/claude')
from breakdown import B
from extra import EXTRA
from dialogues import DIALOGUES
import importlib,lessons
import pyopenjtalk
wmap=json.load(open('words/map.json'));OFF=json.load(open('offsets.json'));DOFF=json.load(open('doffsets.json'));M=json.load(open('master.json'))
key=lambda t:re.sub(r'[？！、。…\s]','',t)
NAMES={'basics':'Basics','bar':'Bar','restaurant':'Restaurant','hotel':'Hotel','transport':'Getting around','shopping':'Shopping','help':'Help','konbini':'Convenience store','numbers':'Numbers'}
BD={f'{s}-{i}':[[c[0],c[1],c[2],wmap[c[3] or c[0]]] for c in p] for s,ps in B.items() for i,p in enumerate(ps)}
DLG=[{'sec':sec,'name':NAMES[sec],'title':title,'lines':[{'w':L[0],'en':L[1],'ja':L[2],'ro':L[3],'a':M['dmap'][key(L[4] or L[2])],
      'bd':[[c[0],c[1],c[2],wmap[c[3] or c[0]]] for c in L[5]],**({'sp':1} if len(L)>6 and L[6]=='sp' else {})} for L in lines]} for sec,title,lines in DIALOGUES]
new=EXTRA['basics'][-7:]
rows=[]
for p in new:
    a=[p[0],p[1],p[2]]
    if p[3] or p[4]:a+=[p[3]]+([p[4]] if p[4] else [])
    rows.append(a)
kh=lambda s:''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
READ_NEW={f'basics-{19+i}':kh(pyopenjtalk.g2p(p[5] or p[1],kana=True)).replace('、','') for i,p in enumerate(new)}
print(READ_NEW)
CMX=open('comic/cmx.json').read()
SPON=json.load(open('spon.json'))
dumps=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
def rep(h,name,val):
    pat=re.compile(r"const "+name+r"=.*?;\n",re.S)
    assert len(pat.findall(h))>=1,name
    return pat.sub(lambda m:"const "+name+"="+val+";\n",h,count=1)
for f in ['japan-phrases.html','learn-japanese/index.html']:
    h=open(f).read()
    # basics rows
    a=h.index("{id:'basics',");b=h.index("]},",a)  # end of p array
    seg=h[a:b]
    assert 'Itterasshai' in seg and 'Hajimemashite' not in seg
    h=h[:b]+','+','.join(dumps(r) for r in rows)+h[b:]
    h=rep(h,'BD',dumps(BD));h=rep(h,'OFF',dumps(OFF));h=rep(h,'DLG',dumps(DLG));h=rep(h,'DOFF',dumps(DOFF))
    h=rep(h,'LESSONS',dumps(lessons.LESSONS));h=rep(h,'CMX',CMX)
    R=json.loads(re.search(r"const READ=(\{.*?\});\n",h,re.S).group(1));R.update(READ_NEW);h=rep(h,'READ',dumps(R))
    h=h.replace("const AV='15';","const AV='16';",1)
    h=h.replace("pz[0]==='dish'&&sp==='s'?","(sp==='s'?pz[0]:lastS[0])==='dish'?",1)
    open(f,'w').write(h)
print('ok')
