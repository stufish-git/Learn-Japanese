import sys,json
f=sys.argv[1];h=open(f).read()
HFU={'f':json.load(open('/home/claude/hf.json')),'m':json.load(open('/home/claude/hf-m.json'))}
JS=r'''
/* ---- phrase player: every phrase as its own block in one file per voice; random or in order ---- */
const HFU=__HFU__;
st.hf=Object.assign({secs:['all'],order:'random',len:'30',fav:false},st.hf||{});
let HF={on:false,q:[],i:0,played:0,limit:Infinity,shown:-1};
function hfIds(){const s=st.hf.secs;let l;
  if(s.includes('all'))l=ALL.slice();else{l=[];if(s.includes('fav'))l=l.concat(fav.map(i=>byId[i]).filter(Boolean));l=l.concat(ALL.filter(x=>s.includes(x.sc)&&!l.includes(x)))}
  return l.map(x=>x.id).filter(id=>HFU.f[id])}
function hfQueue(){let ids=hfIds();if(st.hf.order==='random')ids=shuf(ids);
  if(st.hf.fav){let r=[];try{r=srsAll()}catch(e){}const rs=new Set(r);const a=ids.filter(i=>rs.has(i)),b=ids.filter(i=>!rs.has(i));ids=a.concat(b)}
  return ids}
function hfSetup(){const H=st.hf,el=$('hfset');if(!el)return;const n=hfIds().length;
  const sb=(v,l)=>`<button data-hs="${v}" aria-pressed="${H.secs.includes(v)}">${esc(l)}</button>`;
  const ob=(k,v,l)=>`<button data-hk="${k}" data-hv="${v}" aria-pressed="${String(H[k])===String(v)}">${esc(l)}</button>`;
  el.innerHTML=`<div class="fset hfs"><h3 class="lh">Phrase player</h3><p class="hfp">Every phrase as its own short block — English, Japanese, spaced out, Japanese, then a gap for you to repeat. New phrases are included automatically.</p>
   <div class="fgrp"><h3>Sections</h3><div class="fopts">${sb('all','All')}${fav.length?sb('fav','☆ Starred'):''}${S.map(s=>sb(s.id,s.name)).join('')}</div></div>
   <div class="fgrp"><h3>Order</h3><div class="fopts">${ob('order','random','Random')}${ob('order','seq','In order')}</div></div>
   <div class="fgrp"><h3>Length</h3><div class="fopts">${ob('len','15','15 min')}${ob('len','30','30 min')}${ob('len','60','60 min')}${ob('len','0','Until I stop')}</div></div>
   <div class="fgrp"><div class="fopts"><button data-hfav="1" aria-pressed="${H.fav}">Review phrases first</button></div><p class="fhint">Puts phrases from your Daily review at the start.</p></div>
   <button class="fgo" data-hstart="1">${HF.on?'Restart':'Start'} · ${n} phrase${n===1?'':'s'}</button></div>`}
function hfSeek(){const id=HF.q[HF.i],u=HFU[st.voice][id];if(!u)return;try{la.currentTime=u[0]+.01}catch(e){}HF.shown=-1}
function hfStart(at){const q=hfQueue();if(!q.length)return;
  HF={on:true,q,i:0,played:0,limit:st.hf.len==='0'?Infinity:+st.hf.len*60,shown:-1};lt=null;wk=false;lastCue=null;
  hfLoad(true);ltracks();hfSetup()}
function hfLoad(play){const url=av('hf'+VP()+'.mp3');$('lTrack').textContent='Phrase player · '+(st.hf.order==='random'?'random':'in order')+(HF.limit<Infinity?` · ${st.hf.len} min`:'');
  const go=()=>{hfSeek();if(play)lplay()};
  if(la.src.indexOf(url)>=0&&la.readyState>0){go();return}
  la.src=url;la.addEventListener('loadedmetadata',go,{once:true});if(play){const p=la.play();if(p&&p.catch)p.catch(()=>{})}}
function hfStop(msg){HF.on=false;la.pause();$('lStg').textContent=msg||'Finished';hfSetup()}
function hfNext(){const u=HFU[st.voice][HF.q[HF.i]];if(u)HF.played+=u[1];HF.i++;
  if(HF.played>=HF.limit){hfStop('Finished — '+st.hf.len+' minutes done');return}
  if(HF.i>=HF.q.length){HF.q=hfQueue();HF.i=0}
  hfSeek();if(la.paused)lplay()}
function hfJump(dir){const u=HFU[st.voice][HF.q[HF.i]];const rel=u?la.currentTime-u[0]:0;
  if(dir<0){if(rel<3&&HF.i>0)HF.i--}else{HF.i++;if(HF.i>=HF.q.length){HF.q=hfQueue();HF.i=0}}hfSeek()}
const HSTG=[[2,'en'],[3,'ja'],[4,'slow'],[5,'ja2'],[6,'you']];
function hfSync(){const id=HF.q[HF.i],u=HFU[st.voice][id];if(!u)return;const rel=la.currentTime-u[0];
  if(rel>=u[1]||rel<-1){hfNext();return}
  let s='en';for(const[k,n]of HSTG)if(rel>=u[k]-.05)s=n;$('lStg').textContent=STG[s];$('lStg').classList.toggle('you',s==='you');$('lW').textContent='';
  if(HF.shown!==HF.i){HF.shown=HF.i;const x=byId[id];$('lJa').textContent=x.ja;$('lRo').textContent=x.ro;$('lEn').textContent=x.en;
    if('mediaSession' in navigator)try{navigator.mediaSession.metadata=new MediaMetadata({title:x.en+' — '+x.ro,artist:'Japanese phrases',album:'Phrase player'})}catch(e){}}
  const el=HF.played+Math.max(0,rel);$('lCur').textContent=fmt(el);$('lDur').textContent=HF.limit<Infinity?fmt(HF.limit):`${HF.i+1} / ${HF.q.length}`;
  $('lBar').firstElementChild.style.width=(HF.limit<Infinity?Math.min(1,el/HF.limit):(HF.i+Math.min(1,rel/u[1]))/HF.q.length)*100+'%'}
$('hfset').addEventListener('click',e=>{const t=e.target;
  const s=t.closest('[data-hs]');if(s){const v=s.dataset.hs;let a=st.hf.secs.filter(x=>x!=='all');if(v==='all')a=['all'];else{a=a.includes(v)?a.filter(x=>x!==v):a.concat(v);if(!a.length)a=['all']}st.hf.secs=a;save();hfSetup();return}
  const k=t.closest('[data-hk]');if(k){st.hf[k.dataset.hk]=k.dataset.hv;save();hfSetup();return}
  if(t.closest('[data-hfav]')){st.hf.fav=!st.hf.fav;save();hfSetup();return}
  if(t.closest('[data-hstart]')){hfStart();window.scrollTo({top:0,behavior:'smooth'})}});
hfSetup();
'''
R=[
 ('  <h3 class="lh">Sessions</h3>','  <div id="hfset"></div>\n  <h3 class="lh">Recorded sessions</h3>'),
 ("la.ontimeupdate=lsync;","la.ontimeupdate=()=>{if(HF.on)hfSync();else lsync()};"),
 ("la.onended=()=>{if(!wk){","la.onended=()=>{if(HF.on){hfNext();return}if(!wk){"),
 ("function jump(dir){if(!lt)return;","function jump(dir){if(HF.on){hfJump(dir);return}if(!lt)return;"),
 ("$('lPlay').onclick=()=>{if(!lt){","$('lPlay').onclick=()=>{if(!lt&&!HF.on){"),
 ("$('trk').onclick=e=>{const b=e.target.closest('[data-t]');if(!b)return;const id=b.dataset.t;","$('trk').onclick=e=>{const b=e.target.closest('[data-t]');if(!b)return;const id=b.dataset.t;if(HF.on){HF.on=false;hfSetup()}"),
 (".fgo{border:0;",".hfs{margin:22px 0 6px}.hfs .lh{margin:0 0 4px}.hfp{color:var(--soft);font-size:14px;margin:0 0 14px}\n.fgo{border:0;"),
 ("/* Show-staff mode:",JS.replace('__HFU__',json.dumps(HFU,separators=(',',':')))+"/* Show-staff mode:"),
]
for a,b in R:
    assert h.count(a)==1,(f,a[:60]);h=h.replace(a,b)
# voice change while the phrase player is on: reload the other voice's file at the same phrase
a="st.voice=b.dataset.v;save();vsw();au.pause();ctok++;pOn=false;setBtn(false);queue=[];loadTracks(true)});"
assert h.count(a)==1,f
h=h.replace(a,"st.voice=b.dataset.v;save();vsw();au.pause();ctok++;pOn=false;setBtn(false);queue=[];if(typeof HF!=='undefined'&&HF.on){const was=!la.paused;la.pause();hfLoad(was);return}loadTracks(true)});")
if 'offFiles' in h:
    a="const offFiles=()=>{const v=VP(),f=['words'+v+'.mp3',"
    assert h.count(a)==1;h=h.replace(a,"const offFiles=()=>{const v=VP(),f=['hf'+v+'.mp3','words'+v+'.mp3',")
open(f,'w').write(h)
print('patched',f)
