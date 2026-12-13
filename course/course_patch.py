import json,sys
P=sys.argv[1]
s=open(P).read()
AUC=json.load(open('course.json'))
for c in AUC:
    c['ch']=[[('Review' if n=='Review 2' else n),t] for n,t in c['ch']]
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:60],s.count(a)); s=s.replace(a,b)
rep('  <div id="hfset"></div>','  <div id="acset"></div>\n  <div id="hfset"></div>')
rep('    <li>Start a session, then lock your phone','    <li>The Audio course is six story lessons in order — an English teacher sets each scene, you hear the Japanese, then say it in the pause. Skip jumps between scenes, and your place in each lesson is remembered.</li>\n    <li>Start a session, then lock your phone')
rep("la.ontimeupdate=()=>{if(HF.on)hfSync();else lsync()};","la.ontimeupdate=()=>{if(AC.on)acSync();else if(HF.on)hfSync();else lsync()};")
rep("la.onended=()=>{if(HF.on){hfNext();return}","la.onended=()=>{if(AC.on){acEnd();return}if(HF.on){hfNext();return}")
rep("function jump(dir){if(HF.on){hfJump(dir);return}","function jump(dir){if(AC.on){acJump(dir);return}if(HF.on){hfJump(dir);return}")
rep("$('lPlay').onclick=()=>{if(!lt&&!HF.on){","$('lPlay').onclick=()=>{if(!lt&&!HF.on&&!AC.on){")
rep("const id=b.dataset.t;if(HF.on){HF.on=false;hfSetup()}","const id=b.dataset.t;if(HF.on){HF.on=false;hfSetup()}if(AC.on){AC.on=false;acList()}")
rep("function hfStart(at){const q=hfQueue();if(!q.length)return;","function hfStart(at){const q=hfQueue();if(!q.length)return;if(AC.on){AC.on=false;acList()}")
rep("function loadTracks(fresh){\n  la.pause();","function loadTracks(fresh){\n  if(AC&&AC.on){fetch(av('learn'+VP()+'/tracks.json')).then(r=>r.json()).then(j=>{TR=j;ltracks();setTimeout(()=>typeof offCheck==='function'&&offCheck(),0)}).catch(()=>{});return}\n  la.pause();")
if "TR.forEach(t=>f.push('learn'+v+'/'+t.id+'.mp3'));return f};" in s:
    rep("TR.forEach(t=>f.push('learn'+v+'/'+t.id+'.mp3'));return f};","TR.forEach(t=>f.push('learn'+v+'/'+t.id+'.mp3'));AUC.forEach(c=>f.push('course/'+c.id+'.mp3'));return f};")
JS='''
/* ---- audio course: six teacher-led story lessons (one file each, one voice); skip jumps between scenes; place remembered per lesson ---- */
var AUC=%s;
var AC={on:false,i:0,ci:-1};
let acPos={};try{acPos=JSON.parse(localStorage.getItem('jp-course')||'{}')}catch(e){}
const acSaveP=()=>{try{localStorage.setItem('jp-course',JSON.stringify(acPos))}catch(e){}};
const AC_SKIP=/^(Opening|Catch-up|Review|Role-play|Mixed practice|Wrap-up|Whole trip review)$/;
function acList(){const el=$('acset');if(!el)return;
  el.innerHTML='<h3 class="lh">Audio course</h3><p class="hfp">Six story lessons, about 20 minutes each. An English teacher sets the scene, you hear the Japanese, then say it in the pause. Each lesson builds on the last, so start at lesson 1.</p><ul class="trk">'+
  AUC.map((c,i)=>{const p=acPos[c.id]||{},at=p.t>20&&p.t<c.dur-20?p.t:0,sc=c.ch.map(x=>x[0]).filter(x=>!AC_SKIP.test(x)).join(' · ');
    return `<li><button data-ac="${i}" aria-current="${AC.on&&AC.i===i}"><span><b>${c.n}. ${esc(c.name)}</b><small>${at?'Resume at '+fmt(at)+' · ':p.done?'Done ✓ · ':''}${esc(sc)}</small></span><span class="d">${Math.round(c.dur/60)} min</span></button></li>`}).join('')+'</ul>'}
function acStart(i){const c=AUC[i],p=acPos[c.id]||{},at=p.t>20&&p.t<c.dur-20?p.t-3:0;
  HF.on=false;lt=null;wk=false;lastCue=null;AC={on:true,i,ci:-1};
  $('lTrack').textContent='Audio course · Lesson '+c.n;
  la.src=av('course/'+c.id+'.mp3');
  if(at)la.addEventListener('loadedmetadata',()=>{try{la.currentTime=at}catch(e){}},{once:true});
  lplay();acList();ltracks();hfSetup()}
function acCh(tm){const ch=AUC[AC.i].ch;let k=0;for(let j=0;j<ch.length;j++)if(ch[j][1]<=tm+.05)k=j;return k}
function acSync(){const c=AUC[AC.i],tm=la.currentTime,d=la.duration||c.dur;
  $('lBar').firstElementChild.style.width=(tm/d*100)+'%%';$('lCur').textContent=fmt(tm);$('lDur').textContent=fmt(d);
  const k=acCh(tm);
  if(k!==AC.ci){AC.ci=k;const sc=c.ch[k][0];$('lStg').textContent=sc;$('lStg').classList.remove('you');$('lW').textContent='';
    $('lJa').textContent='第'+c.n+'課';$('lRo').textContent='Lesson '+c.n+' · '+c.name;$('lEn').textContent='Say every phrase out loud in the pauses · skip ⏭ jumps to the next scene';
    if('mediaSession' in navigator)try{navigator.mediaSession.metadata=new MediaMetadata({title:sc,artist:'Japanese audio course',album:'Lesson '+c.n+' · '+c.name})}catch(e){}}
  const p=acPos[c.id]||{};if(Math.abs((p.t||0)-tm)>5){acPos[c.id]={t:tm,done:!!p.done};acSaveP()}}
function acJump(dir){const c=AUC[AC.i],tm=la.currentTime;let k=acCh(tm);
  if(dir<0){if(tm-c.ch[k][1]<3&&k>0)k--}else{if(k>=c.ch.length-1)return;k++}
  try{la.currentTime=c.ch[k][1]+.01}catch(e){}AC.ci=-1;acSync()}
function acEnd(){const c=AUC[AC.i];acPos[c.id]={t:0,done:true};acSaveP();AC.ci=-1;$('lStg').textContent='Lesson complete'+(AC.i<AUC.length-1?' — lesson '+(c.n+1)+' is next':' — that’s the whole course');acList()}
$('acset').addEventListener('click',e=>{const b=e.target.closest('[data-ac]');if(!b)return;acStart(+b.dataset.ac);window.scrollTo({top:0,behavior:'smooth'})});
acList();
''' % json.dumps(AUC,ensure_ascii=False,separators=(',',':'))
rep("\nhfSetup();\n/* Show-staff mode","\nhfSetup();\n"+JS+"/* Show-staff mode")
open(P,'w').write(s);print('patched',P)
