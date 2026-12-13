import json,re,sys
sys.path.insert(0,'/home/claude')
for m in ['breakdown','extra','lessons','vocab']: sys.modules.pop(m,None)
from breakdown import B
from extra import EXTRA
import lessons
from vocab import VOCAB
import pyopenjtalk
wmap=json.load(open('words/map.json'));OFF=json.load(open('offsets.json'))
dumps=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
BD={f'{s}-{i}':[[c[0],c[1],c[2],wmap[c[3] or c[0]]] for c in p] for s,ps in B.items() for i,p in enumerate(ps)}
V={s:{'t':t,'h':h,'w':[{'id':f'v-{s}-{i}','sc':s,'en':en,'ja':ja,'ro':ro,'w':wmap[tts or ja]} for i,(en,ja,ro,tts) in enumerate(items)]} for s,(t,h,items) in VOCAB.items()}
p=EXTRA['bar'][-1];row=[p[0],p[1],p[2]]+([p[3]]+([p[4]] if p[4] else []) if (p[3] or p[4]) else [])
kh=lambda s:''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
rd=kh(pyopenjtalk.g2p(p[5] or p[1],kana=True)).replace('、','').replace('？','')
ICON='<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="2.5" width="14" height="19" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
CSS='''.vocab{margin:20px 0 8px}
.vocab h3{font-size:18px;margin:0 0 2px}
.vocab .vh{color:var(--soft);font-size:14px;margin:0 0 10px}
.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}
.vt{border:1px solid var(--line);background:var(--card);border-radius:14px;display:flex;align-items:flex-start}
.vt .vs{flex:1;min-width:0;text-align:left;border:0;background:none;padding:10px 2px 10px 12px;min-height:72px;display:flex;flex-direction:column;gap:2px;color:var(--ink);border-radius:14px}
.vt .vj{font-family:"Shippori Mincho B1",serif;font-weight:800;font-size:19px;line-height:1.25}
.vt .vr{font-size:13px;color:var(--soft)}
.vt .ve{font-size:13px;line-height:1.3}
.vt .shb{flex:none;margin:4px 2px 0 0;width:40px;height:40px}
.vt.on{outline:3px solid var(--gold);outline-offset:1px}
'''
JS=r'''
/* Food & drink word lists */
const VOCAB=__V__;
const VALL=Object.values(VOCAB).flatMap(v=>v.w),VBY=Object.fromEntries(VALL.map(x=>[x.id,x]));
const SHICON='__ICON__';
let vList=[];
function vocabHtml(){const q=$('q').value.trim().toLowerCase();let t,h;
  if(q){vList=VALL.filter(x=>(x.en+' '+x.ro+' '+x.ja).toLowerCase().includes(q));t='Words';h=''}
  else{const v=VOCAB[st.sc];if(!v){vList=[];return ''}vList=v.w;t=v.t;h=v.h}
  if(!vList.length)return '';
  return `<section class="vocab" aria-label="${esc(t)}"><h3>${esc(t)}</h3>${h?`<p class="vh">${esc(h)}</p>`:''}<div class="vgrid">${vList.map(x=>`<div class="vt" data-vt="${x.id}"><button class="vs" data-vw="${x.id}" aria-label="Play: ${esc(x.en)}"><span class="vj" lang="ja">${esc(x.ja)}</span>${st.ro?`<span class="vr">${esc(x.ro)}</span>`:''}<span class="ve">${esc(x.en)}</span></button><button class="shb" data-vshow="${x.id}" aria-label="Show to staff: ${esc(x.en)}">${SHICON}</button></div>`).join('')}</div></section>`}
$('vocab').addEventListener('click',e=>{
  const s=e.target.closest('[data-vshow]');if(s){showStaff(s.dataset.vshow,vList);return}
  const b=e.target.closest('[data-vw]');if(!b)return;const x=VBY[b.dataset.vw];if(!x)return;
  la.pause();queue=[];clearTimeout(timer);document.querySelectorAll('.vt.on').forEach(t=>t.classList.remove('on'));
  const t=b.closest('.vt');t.classList.add('on');const o=OFF.w[st.voice][x.w];if(o)clip('words'+VP()+'.mp3',o,null,()=>t.classList.remove('on'))});
'''
R=[
 ('.shb{border:0;',CSS+'.shb{border:0;'),
 ('<ul class="list" id="list"></ul>','<ul class="list" id="list"></ul><div id="vocab"></div>'),
 ("""    :`<li class="empty">${st.sc==='fav'&&!q?'No starred phrases yet — tap ☆ next to any phrase to keep it here.':'No phrases match that search.'}</li>`;\n""",
  """    :`<li class="empty">${st.sc==='fav'&&!q?'No starred phrases yet — tap ☆ next to any phrase to keep it here.':'No phrases match that search.'}</li>`;\n  if(window.vocabHtml)$('vocab').innerHTML=vocabHtml();\n"""),
 ("function showStaff(id){const l=items();SHW.list=l.some(x=>x.id===id)?l:[byId[id]];",
  "function showStaff(id,list){const l=list||items();SHW.list=l.some(x=>x.id===id)?l:[byId[id]||VBY[id]];"),
 ("$('shPlay').onclick=()=>{const x=SHW.list[SHW.i];if(x)sayPhrase(x.id)};","$('shPlay').onclick=()=>{const x=SHW.list[SHW.i];if(x)x.w?sayWord(x.w):sayPhrase(x.id)};"),
 # flashcards
 ("const fcDecks=()=>[['all','All sections',ALL.length],...S.map(s=>[s.id,s.name,s.p.length]),",
  "const fcDecks=()=>[['all','All sections',ALL.length],...S.map(s=>[s.id,s.name,s.p.length]),['words','Food & drink words',VALL.length],"),
 ("let pool=ids?ids.map(i=>byId[i]):st.fc.deck==='all'?ALL.slice():",
  "let pool=ids?ids.map(i=>byId[i]||VBY[i]):st.fc.deck==='words'?VALL.slice():st.fc.deck==='all'?ALL.slice():"),
 ("function fcAudio(mode){const c=FC.q[FC.i];if(!c)return;la.pause();queue=[];clearTimeout(timer);",
  "function fcAudio(mode){const c=FC.q[FC.i];if(!c)return;la.pause();queue=[];clearTimeout(timer);if(c.x.w){++fcTok;sayWord(c.x.w);return}"),
 ("const PLAYS='<div class=\"fplays\"><button data-fplay=\"n\">▶ Normal</button><button data-fplay=\"d\">▶ Medium</button><button data-fplay=\"s\">▶ Spaced</button></div>';",
  "const PLAYS='<div class=\"fplays\"><button data-fplay=\"n\">▶ Normal</button><button data-fplay=\"d\">▶ Medium</button><button data-fplay=\"s\">▶ Spaced</button></div>';\nconst plays=x=>x.w?'<div class=\"fplays\"><button data-fplay=\"n\">▶ Play</button></div>':PLAYS;"),
 ("(st.fc.listen?EAR:`<div class=\"fbig jp\">${esc(x.ja)}</div>${ro}`)+PLAYS+","(st.fc.listen?EAR:`<div class=\"fbig jp\">${esc(x.ja)}</div>${ro}`)+plays(x)+"),
 ("<div class=\"fbtns\">${c.dir==='ej'?micBtn('data-fmic=\"1\"'):''}","<div class=\"fbtns\">${c.dir==='ej'&&!x.w?micBtn('data-fmic=\"1\"'):''}"),
 ("<div class=\"fsm jp\">${esc(x.ja)}</div>${ro}${tip}${chips}${PLAYS}`","<div class=\"fsm jp\">${esc(x.ja)}</div>${ro}${tip}${chips}${plays(x)}`"),
 ("${checkHtml(FC.heard)}${tip}${chips}${PLAYS}`;","${checkHtml(FC.heard)}${tip}${chips}${plays(x)}`;"),
 ("function fcGrade(ok){fcTok++;{const c=FC.q[FC.i];if(c){","function fcGrade(ok){fcTok++;{const c=FC.q[FC.i];if(c&&!c.x.w){"),
 # word rain
 ("function gWords(list){const m=new Map();(list||gDeck()).forEach(x=>(BD[x.id]||[]).forEach(c=>{if(!isPart(c)&&!m.has(c[0]))m.set(c[0],{ja:c[0],ro:c[1],en:c[2],w:c[3]})}));return [...m.values()]}",
  "function gWords(list){const m=new Map(),L=list||gDeck();L.forEach(x=>(BD[x.id]||[]).forEach(c=>{if(!isPart(c)&&!m.has(c[0]))m.set(c[0],{ja:c[0],ro:c[1],en:c[2],w:c[3]})}));\n  if(typeof VALL!=='undefined'){const secs=new Set(L.map(x=>x.sc));VALL.forEach(v=>{if(secs.has(v.sc)&&!m.has(v.ja))m.set(v.ja,{ja:v.ja,ro:v.ro,en:v.en,w:v.w})})}return [...m.values()]}"),
 ("/* Show-staff mode:",JS.replace('__V__',dumps(V)).replace('__ICON__',ICON)+"/* Show-staff mode:"),
]
def rep(h,name,val):
    pat=re.compile(r"const "+name+r"=.*?;\n",re.S);assert pat.search(h),name
    return pat.sub(lambda m:"const "+name+"="+val+";\n",h,count=1)
for f in ['japan-phrases.html','learn-japanese/index.html']:
    h=open(f).read()
    for a,b in R:
        n=h.count(a)
        if n!=1: print(f,'COUNT',n,a[:70]);continue
        h=h.replace(a,b)
    a=h.index("{id:'bar',");b=h.index("]},",a);assert 'Otsumami' not in h[a:b]
    h=h[:b]+','+dumps(row)+h[b:]
    h=rep(h,'BD',dumps(BD));h=rep(h,'OFF',dumps(OFF));h=rep(h,'LESSONS',dumps(lessons.LESSONS))
    Rd=json.loads(re.search(r"const READ=(\{.*?\});\n",h,re.S).group(1));Rd['bar-16']=rd;h=rep(h,'READ',dumps(Rd))
    h=h.replace("const AV='16';","const AV='17';",1).replace('jp-media-v7','jp-media-v8')
    open(f,'w').write(h)
print('ok',rd)
