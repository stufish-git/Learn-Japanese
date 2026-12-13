# Inject the staff lines, Staff game, Staff hands-free mode and Signs tab into a page.
# Usage: python3 patch_app.py FILE [FILE...]   (run after audio, timings and blocks are built)
import json,re,sys
sys.path.insert(0,'/home/claude')
from breakdown import B
from extra import EXTRA
from staff import STAFF
from signs import SIGNS,GROUPS
import pyopenjtalk
H='/home/claude'
wmap=json.load(open(f'{H}/words/map.json'));OFF=json.load(open(f'{H}/offsets.json'));M=json.load(open(f'{H}/master.json'))
TIM=open(f'{H}/tim.json').read().strip()
HFU={'f':json.load(open(f'{H}/hf.json')),'m':json.load(open(f'{H}/hf-m.json'))}
HFSU={'f':json.load(open(f'{H}/hfs.json')),'m':json.load(open(f'{H}/hfs-m.json'))}
SGOFF=json.load(open(f'{H}/sgoff.json'))
dumps=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
BD={f'{s}-{i}':[[c[0],c[1],c[2],wmap[c[3] or c[0]]] for c in p] for s,ps in B.items() for i,p in enumerate(ps)}
kh=lambda s:''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
OLD={'basics':26,'bar':17,'restaurant':14,'hotel':14,'transport':11,'shopping':10,'help':9,'konbini':15}
NEW={}
for s,n in OLD.items():
    ex=EXTRA[s];k=len(B[s])-n
    NEW[s]=ex[len(ex)-k:] if k else []
READ_NEW={}
for s,ps in NEW.items():
    for j,p in enumerate(ps):READ_NEW[f'{s}-{OLD[s]+j}']=kh(pyopenjtalk.g2p(p[5] or p[1],kana=True)).replace('、','')
def rep(h,name,val):
    pat=re.compile(r"const "+name+r"=.*?;\n",re.S)
    assert len(pat.findall(h))>=1,name
    return pat.sub(lambda m:"const "+name+"="+val+";\n",h,count=1)
def sub1(h,a,b):
    assert h.count(a)==1,('not unique',a[:80],h.count(a));return h.replace(a,b)
F=open(f'{H}/kk/feat.js').read();F2=open(f'{H}/kk/feat2.js').read();CSS=open(f'{H}/kk/feat.css').read()
F=(F.replace('__STAFF__',dumps([[a,b] for a,b in STAFF])).replace('__HFSU__',dumps(HFSU))
   .replace('__SIGNS__',dumps([{'id':s[0],'ja':s[1],'ro':s[3],'en':s[4],'tip':s[5],'st':s[6],'g':s[7]} for s in SIGNS]))
   .replace('__SGG__',dumps([[a,b] for a,b in GROUPS])).replace('__SGOFF__',dumps(SGOFF)))
for f in sys.argv[1:]:
    h=open(f).read();pwa='offFiles' in h
    assert 'const STAFF=' not in h,'already patched'
    # phrase rows
    for s,ps in NEW.items():
        if not ps:continue
        a=h.index("{id:'"+s+"',");b=h.index("]}",a)
        rows=[]
        for p in ps:
            r=[p[0],p[1],p[2]]
            if p[3] or p[4]:r+=[p[3]]+([p[4]] if p[4] else [])
            rows.append(dumps(r))
        h=h[:b]+','+','.join(rows)+h[b:]
    h=rep(h,'BD',dumps(BD));h=rep(h,'OFF',dumps(OFF));h=rep(h,'SYL',TIM);h=rep(h,'HFU',dumps(HFU))
    R=json.loads(re.search(r"const READ=(\{.*?\});\n",h,re.S).group(1));R.update(READ_NEW);h=rep(h,'READ',dumps(R))
    # data + helpers after byId
    i=h.index('const byId=');j=h.index('\n',i)+1;h=h[:j]+F.lstrip('\n')+h[j:]
    # functions before the audio course
    h=sub1(h,'/* ---- audio course:',F2.lstrip('\n')+'\n/* ---- audio course:')
    # css + section
    h=sub1(h,'<section class="wrap gv" aria-label="Games"><div id="gm"></div></section>','<section class="wrap gv" aria-label="Games"><div id="gm"></div></section>\n'+CSS.strip()+'\n<section class="wrap sv" aria-label="Signs"><div id="sg"></div></section>')
    # bottom bar: Signs before Hands-free, slightly tighter labels for six places
    h=sub1(h,'<button data-nav="learn"><b>聴</b>Hands-free</button>','<button data-nav="signs"><b>標</b>Signs</button><button data-nav="learn"><b>聴</b>Hands-free</button>')
    h=sub1(h,".bnav button{flex:1;border:0;background:none;text-align:center;font-size:12px;color:#aeb8d6;padding:4px 0;min-height:52px;border-radius:14px;margin:0 2px}",
              ".bnav button{flex:1;border:0;background:none;text-align:center;font-size:12px;color:#aeb8d6;padding:4px 0;min-height:52px;border-radius:14px;margin:0 1px;white-space:nowrap;letter-spacing:-.01em}@media (max-width:400px){.bnav button{font-size:11px}}")
    # routing
    h=sub1(h,"document.body.classList.toggle('gvv',st.sc==='game');","document.body.classList.toggle('gvv',st.sc==='game');document.body.classList.toggle('svv',st.sc==='signs');if(st.sc!=='signs'&&SQ.on)SQ.on=false;")
    h=sub1(h,"  if(st.sc==='game'){if(!G.on)gSetup();return}","  if(st.sc==='game'){if(!G.on)gSetup();return}\n  if(st.sc==='signs'){if(!SQ.on)sgDraw();return}")
    h=sub1(h,"sc==='fc'||sc==='game'?'practice':sc==='learn'?'learn':'phrases';","sc==='fc'||sc==='game'?'practice':sc==='learn'?'learn':sc==='signs'?'signs':'phrases';")
    h=sub1(h,"practice:'Practice',learn:'Hands-free'};","practice:'Practice',signs:'Signs',learn:'Hands-free'};")
    h=sub1(h,"['g:build','Build'],['g:price','Prices']]}[n]||[];","['g:build','Build'],['g:price','Prices'],['g:staff','Staff']],signs:[['sg:all','All'],...SGG.map(g=>['sg:'+g[0],g[1]])]}[n]||[];")
    h=sub1(h,"aria-pressed=\"${st.sc===id||(st.sc==='game'&&id==='g:'+st.g.game)}\"","aria-pressed=\"${st.sc===id||(st.sc==='game'&&id==='g:'+st.g.game)||(st.sc==='signs'&&id==='sg:'+st.sgg)}\"")
    h=sub1(h,"function goSc(sc){if(sc.startsWith('g:')){","function goSc(sc){if(sc.startsWith('sg:')){st.sgg=sc.slice(3);SQ.on=false;sc='signs'}if(sc.startsWith('g:')){")
    h=sub1(h,"!document.body.classList.contains('cvv');const on=","!document.body.classList.contains('cvv')&&!document.body.classList.contains('svv');const on=")
    # Staff game
    h=sub1(h,"  ['price','Price listening','Hear a price in Japanese and type the number']];","  ['price','Price listening','Hear a price in Japanese and type the number'],\n  ['staff','What did they say?','Hear what staff say to you, with no text — choose what it means, then hear a reply you could give']];")
    h=sub1(h,"const bestKey=()=>st.g.game==='price'?'price':","const bestKey=()=>st.g.game==='price'||st.g.game==='staff'?st.g.game:")
    h=sub1(h,"CM.game(g.game,dVoice('y'),dVoice('s'))","CM.game(g.game==='staff'?'pick':g.game,dVoice('y'),dVoice('s'))")
    h=sub1(h,"let scores='';if(g.game!=='price'){","let scores='';if(g.game!=='price'&&g.game!=='staff'){")
    h=sub1(h,"${g.game==='price'?'Your best score is kept on this phone.':","${g.game==='staff'?'Staff speak in the other voice to yours, and replies play in yours. ':''}${g.game==='price'||g.game==='staff'?'Your best score is kept on this phone.':")
    h=sub1(h,"   ${g.game==='price'?'':`<div class=\"fgrp\"><h3>Section</h3>","   ${g.game==='price'||g.game==='staff'?'':`<div class=\"fgrp\"><h3>Section</h3>")
    h=sub1(h,"const f={rain:rainStart,pick:pickStart,build:buildStart,price:priceStart}[st.g.game];","const f={rain:rainStart,pick:pickStart,build:buildStart,price:priceStart,staff:staffStart}[st.g.game];")
    h=sub1(h,"  if(t.closest('[data-gplay]')&&G.type==='pick'){sayPhrase(G.qs[G.i].id);return}",
              "  if(t.closest('[data-gplay]')&&G.type==='pick'){sayPhrase(G.qs[G.i].id);return}\n"
              "  if(G.type==='staff'){if(t.closest('[data-gplay]')){sayStaff(G.qs[G.i].x.id);return}if(t.closest('[data-gslow]')){sayStaff(G.qs[G.i].x.id,true);return}\n"
              "    const so=t.closest('[data-so]');if(so){staffAnswer(+so.dataset.so);return}const sr=t.closest('[data-sr]');if(sr){la.pause();sayPhrase(sr.dataset.sr);return}}")
    h=sub1(h,"return gEnd(G.score,G.qs.length,G.type==='pick'?'phrases understood':'sentences right first time');(G.type==='pick'?pickShow:buildShow)();return}",
              "return gEnd(G.score,G.qs.length,G.type==='pick'?'phrases understood':G.type==='staff'?'staff lines understood':'sentences right first time');(G.type==='pick'?pickShow:G.type==='staff'?staffShow:buildShow)();return}")
    # Hands-free: staff mode
    h=sub1(h,"function hfIds(){const s=st.hf.secs;let l;",
              "const hfS=()=>st.hf.mode==='staff';const hfIdx=()=>(hfS()?HFSU:HFU)[st.voice]||{};\n"
              "function hfIds(){const s=st.hf.secs;let l;\n"
              "  if(hfS()){l=STF.map(x=>x.x);if(!s.includes('all'))l=l.filter(x=>s.includes(x.sc)||(s.includes('fav')&&fav.includes(x.id)));return l.map(x=>x.id).filter(id=>HFSU.f[id])}")
    h=sub1(h,"<h3 class=\"lh\">Phrase player</h3><p class=\"hfp\">Every phrase as its own short block — English, Japanese, spaced out, Japanese, then a gap for you to repeat. New phrases are included automatically.</p>",
              "<h3 class=\"lh\">Phrase player</h3><div class=\"fgrp\"><h3>Play</h3><div class=\"fopts\">${ob('mode','phr','Phrases')}${ob('mode','staff','What staff say')}</div></div><p class=\"hfp\">${hfS()?'Staff say something in the other voice — work out what it means in the pause, hear the English, then a reply you could give, a gap to say it, and the reply again.':'Every phrase as its own short block — English, Japanese, spaced out, Japanese, then a gap for you to repeat. New phrases are included automatically.'}</p>")
    h=sub1(h,"${HF.on?'Restart':'Start'} · ${n} phrase${n===1?'':'s'}</button>","${HF.on?'Restart':'Start'} · ${n} ${hfS()?'staff line':'phrase'}${n===1?'':'s'}</button>")
    h=h.replace("HFU[st.voice][id]","hfIdx()[id]").replace("HFU[st.voice][HF.q[HF.i]]","hfIdx()[HF.q[HF.i]]")
    h=sub1(h,"function hfLoad(play){const url=av('hf'+VP()+'.mp3');$('lTrack').textContent='Phrase player · '",
              "function hfLoad(play){const url=av('hf'+(hfS()?'s':'')+VP()+'.mp3');$('lTrack').textContent=(hfS()?'What staff say · ':'Phrase player · ')")
    h=sub1(h,"const HSTG=[[2,'en'],[3,'ja'],[4,'slow'],[5,'ja2'],[6,'you']];",
              "const HSTG=[[2,'en'],[3,'ja'],[4,'slow'],[5,'ja2'],[6,'you']];\n"
              "const HSTGS=[[2,'sja'],[3,'think'],[4,'sen'],[5,'rep'],[6,'you'],[7,'rep2']];\n"
              "Object.assign(STG,{sja:'Staff say',think:'What does it mean?',sen:'English',rep:'You could say',rep2:'Once more'});\n"
              "function hfSyncS(id,u,rel){const sx=STFby[id];if(!sx)return;const r=sx.r[0];let s='sja';for(const[k,n]of HSTGS)if(u[k]!=null&&rel>=u[k]-.05)s=n;if(!r&&s==='rep')s='ja2';\n"
              "  $('lStg').textContent=STG[s];$('lStg').classList.toggle('you',s==='you');$('lW').textContent='';\n"
              "  const key=HF.i+':'+s;if(HF.shown===key)return;HF.shown=key;const mine=r&&(s==='rep'||s==='you'||s==='rep2'),x=mine?r:sx.x;\n"
              "  $('lJa').textContent=x.ja;$('lRo').textContent=x.ro;$('lEn').textContent=mine?'You: '+r.en:(s==='sja'||s==='think')?'':x.en;\n"
              "  if('mediaSession' in navigator)try{navigator.mediaSession.metadata=new MediaMetadata({title:sx.x.ro,artist:'Japanese phrases',album:'What staff say'})}catch(e){}}")
    h=sub1(h,"  if(rel>=u[1]||rel<-1){hfNext();return}\n","  if(rel>=u[1]||rel<-1){hfNext();return}\n  if(hfS()){hfSyncS(id,u,rel);const el=HF.played+Math.max(0,rel);$('lCur').textContent=fmt(el);$('lDur').textContent=HF.limit<Infinity?fmt(HF.limit):`${HF.i+1} / ${HF.q.length}`;$('lBar').firstElementChild.style.width=(HF.limit<Infinity?Math.min(1,el/HF.limit):(HF.i+Math.min(1,rel/u[1]))/HF.q.length)*100+'%';return}\n")
    h=sub1(h,"  const k=t.closest('[data-hk]');if(k){st.hf[k.dataset.hk]=k.dataset.hv;save();hfSetup();return}",
              "  const k=t.closest('[data-hk]');if(k){if(k.dataset.hk==='mode'&&st.hf.mode!==k.dataset.hv&&HF.on){HF.on=false;la.pause()}st.hf[k.dataset.hk]=k.dataset.hv;save();hfSetup();return}")
    h=sub1(h,"${fav.length?sb('fav','☆ Starred'):''}${S.map(s=>sb(s.id,s.name)).join('')}","${fav.length?sb('fav','☆ Starred'):''}${S.filter(s=>!hfS()||STF.some(x=>x.x.sc===s.id)).map(s=>sb(s.id,s.name)).join('')}")
    assert 'HFU[st.voice]' not in h
    h=sub1(h,"st.hf=Object.assign({secs:['all'],order:'random',len:'30',fav:false},","st.hf=Object.assign({secs:['all'],order:'random',len:'30',fav:false,mode:'phr'},")
    # offline list (installed app only)
    if pwa:
        h=sub1(h,"const offFiles=()=>{const v=VP(),f=['hf'+v+'.mp3',","const offFiles=()=>{const v=VP(),f=['hf'+v+'.mp3','hfs'+v+'.mp3','signs'+v+'.mp3',")
        h=h.replace("jp-media-v9","jp-media-v10")
    # About + search text
    h=sub1(h,"this app is for learning everyday speech, not for reading kanji.</p>","this app is for learning everyday speech, not for reading kanji.</p>\n  <h3>Signs</h3>\n  <p>The Signs tab is the one exception: a few dozen common signs to recognise by their shape — which door, which exit, which button — so you don’t need to be able to read them.</p>")
    h=sub1(h,"a price-listening drill, a speaking check,","a price-listening drill, a “What did they say?” game for understanding what staff ask you, a Signs tab for recognising common Japanese signs, a speaking check,")
    # audio version
    m=re.search(r"const AV='(\d+)';",h);h=h.replace(m.group(0),f"const AV='{int(m.group(1))+1}';",1)
    open(f,'w').write(h);print('patched',f,'pwa' if pwa else 'artifact','AV',int(m.group(1))+1)
