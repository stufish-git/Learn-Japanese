"""Adds the Transcript screen to index.html (already applied on main). Run:  python3 transcript_patch.py path/to/index.html
To give another lesson a transcript: put its lessonN.tl.json in course/, add "tl": 1 to that lesson in AUC,
add the file to CORE_FILES in sw.js and bump CORE. Raise the tl number (and its ?v= in sw.js) if the file changes later."""
import sys
F=sys.argv[1];s=open(F).read()
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
CSS='''<style>
.ltb{display:flex;margin:14px auto 0;align-items:center;gap:8px;border:1px solid #2c3963;background:#141c35;color:#fff;border-radius:999px;padding:0 18px;min-height:44px;font-size:15px;font-weight:700}
.ltb[hidden]{display:none}
.trx{position:fixed;inset:0;z-index:100;background:#0b1020;color:#fff;display:flex;flex-direction:column;line-height:1.4}
.trx[hidden]{display:none}
.trx .th{flex:none;display:flex;align-items:center;gap:6px;background:var(--ai);padding:calc(8px + env(safe-area-inset-top)) 16px 10px 6px}
.trx .th button{width:44px;height:44px;border:0;background:none;color:#fff;display:grid;place-items:center;flex:none}
.trx .th h2{margin:0;font-size:18px;line-height:1.2}.trx .th p{margin:2px 0 0;font-size:14px;color:#c9d1ea}
.tbx{flex:1;min-height:0;overflow-y:auto;position:relative;scrollbar-width:none;overscroll-behavior:contain;-webkit-mask-image:linear-gradient(transparent,#000 16%,#000 76%,transparent);mask-image:linear-gradient(transparent,#000 16%,#000 76%,transparent)}
.tbx::-webkit-scrollbar{display:none}
.tin{padding:38vh max(14px,calc(50vw - 340px)) 60vh;will-change:transform}
/* Every line keeps one size and one place for the whole lesson: only colour and opacity change, so the page never reflows while it glides. */
.tin h3{margin:22px 16px 10px;font-size:15px;font-weight:700;color:#c9d1ea;border-bottom:1px solid #2c3963;padding-bottom:6px}
.ln{display:block;position:relative;width:100%;text-align:left;border:0;background:none;color:#7d89ae;padding:13px 16px;min-height:44px;font-size:18px;line-height:1.5;transition:color .5s}
.ln>span{display:block}
.ln .gj{font-weight:700}
.ln .pl{width:max-content;font-size:13px;font-weight:700;line-height:1;padding:6px 11px;margin:0 0 8px -11px;border-radius:99px;transition:background .4s,color .4s}
.ln .tj{font-family:"Shippori Mincho B1","Hiragino Mincho ProN","Yu Mincho",serif;font-weight:800;font-size:28px;line-height:1.35;word-break:keep-all;overflow-wrap:anywhere}
.ln .tq{font-size:18px;font-weight:500;white-space:pre-wrap;line-height:1.45}
.ln .te{font-size:16px;line-height:1.4;margin-top:2px}
.ln .tw{position:relative;transition:opacity .5s}
.ln .cd{position:absolute;left:16px;right:16px;bottom:4px;height:4px;border-radius:4px;background:#2c3963;overflow:hidden;opacity:0;transition:opacity .4s}.ln .cd i{display:block;height:100%;border-radius:4px;background:var(--gold);transform-origin:0 0}
.ln.now{color:#fff}.ln.now .tq{color:#d5dcf0}.ln.now .te{color:#fffbe8}.ln .tq,.ln .te{transition:color .5s}
.ln.now .gj{color:#ffe6a8}.ln .gj{transition:color .3s}.ln.now .gj.on{color:var(--gold)}
.ln .tj span,.ln .tq span{transition:color .12s}
.ln.now .tj span.on,.ln.now .tq span.on{color:var(--gold)}
.ln.now .pl{color:#dfe5f6}.ln.hot .pl{background:var(--gold);color:#1b1b1b}.ln.hot .cd{opacity:1}
/* recall: English first, then the space the answer will fade into */
.ln.qa .te{font-size:20px;font-weight:500;margin:0 0 4px}
.ln.qa .tw::after{content:"";position:absolute;left:0;width:min(220px,70%);bottom:12px;border-bottom:2px dotted #3a4778;transition:opacity .4s}
.ln.qa .ta{display:block;opacity:0;transition:opacity .45s}
.ln.qa.open .ta,.trx.ans .ln.qa .ta{opacity:1}.ln.qa.open .tw::after,.trx.ans .ln.qa .tw::after{opacity:0}
/* the same phrase elsewhere on screen fades out while it is being asked for */
.ln .ta{display:block;transition:opacity .45s}
.trx:not(.ans) .ln.lk .ta,.trx:not(.ans) .ln.lk .gj{opacity:0}.ln .gj{transition:color .3s,opacity .45s}
.hide-ro .ln .tq,.hide-ro .ln .gr{display:none!important}
.tft{flex:none;background:#111930;border-top:1px solid #1f2840;padding:8px 16px calc(14px + env(safe-area-inset-bottom))}
.tft>div{max-width:560px;margin:0 auto}
.tft input{display:block;width:100%;height:28px;margin:0;background:none;-webkit-appearance:none;appearance:none;cursor:pointer;--p:0%}
.tft input::-webkit-slider-runnable-track{height:6px;border-radius:6px;background:linear-gradient(90deg,var(--red) var(--p),#26325a var(--p))}
.tft input::-webkit-slider-thumb{-webkit-appearance:none;width:16px;height:16px;border-radius:50%;background:#fff;margin-top:-5px}
.tft input::-moz-range-track{height:6px;border-radius:6px;background:#26325a}.tft input::-moz-range-progress{height:6px;border-radius:6px;background:var(--red)}
.tft input::-moz-range-thumb{width:16px;height:16px;border:0;border-radius:50%;background:#fff}
.tft .tm{margin-top:0}
.tcx{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));align-items:center;justify-items:center;margin-top:6px}
.tcx button{border:1px solid #2c3963;background:#141c35;color:#fff;border-radius:50%;width:52px;height:52px;display:grid;place-items:center;padding:0}
.tcx .big{width:72px;height:72px;background:var(--red);border-color:var(--red)}
.tcx .tx{border:0;background:none;border-radius:12px;width:auto;min-width:60px;height:60px;align-content:center;gap:4px;font-size:13px;line-height:1.2;color:#c9d1ea;white-space:nowrap}
.tcx [aria-pressed=true]{color:var(--gold)}.tcx [aria-pressed=true] .no{display:none}
@media (max-height:560px){.tcx .big{width:56px;height:56px}}
</style>
<div class="trx" id="trx" hidden role="dialog" aria-label="Lesson transcript">
  <div class="th"><button id="tX" aria-label="Close transcript"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M5 8l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div><h2 id="tT"></h2><p id="tS"></p></div></div>
  <div class="tbx" id="tB"></div>
  <div class="tft"><div>
    <input type="range" id="tR" min="0" max="100" step="0.1" value="0" aria-label="Place in the lesson">
    <div class="tm"><span id="tC">0:00</span><span id="tD">0:00</span></div>
    <div class="tcx">
      <button class="tx" id="tA" aria-pressed="false"><svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M2.500 13s4-7 10.500-7 10.500 7 10.500 7-4 7-10.500 7S2.500 13 2.500 13z"/><circle cx="13" cy="13" r="3.200"/><path class="no" d="M5 22L21 4"/></svg><span>Answers</span></button>
      <button id="tP" aria-label="Previous scene"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M5 4v14M18 4L8 11l10 7z" stroke="currentColor" stroke-width="2.2" fill="currentColor"/></svg></button>
      <button class="big" id="tGo" aria-label="Play"><svg id="tI" width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><path d="M8 5l16 9-16 9z" fill="currentColor"/></svg></button>
      <button id="tN" aria-label="Next scene"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M17 4v14M4 4l10 7-10 7z" stroke="currentColor" stroke-width="2.2" fill="currentColor"/></svg></button>
      <button class="tx" id="tL"><svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8.500A9 9 0 1 1 4 13"/><path d="M6 3.500v5h5"/></svg><span>Repeat line</span></button>
    </div>
  </div></div>
</div>
'''
r('<section class="wrap learn" id="learn"',CSS+'<section class="wrap learn" id="learn"')
i=s.index('id="lNext"');j=s.index('</div>',i)+6
s=s[:j]+'\n    <button class="ltb" id="lTr" hidden><svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h9" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>Transcript</button>'+s[j:]
JS='''/* ---- lesson transcript: follows the lesson audio, lights each syllable, and hides the answer until it is spoken.
   Data: course/lessonN.tl.json, made by transcript.py in the build kit (the file format is described there). Reads la.currentTime only, so the audio never depends on it. ---- */
const TX={open:false,id:'',d:null,cur:-1,raf:0,lock:null,hold:0,els:[]},TXD={};
const txT=(e,v)=>{if(e.textContent!==v)e.textContent=v};
const txHas=()=>AC.on&&!!AUC[AC.i].tl;
function txJa(c){const [d,mo]=TX.d.C[c],D=TX.d.D[d],f=(gs,w)=>{let m=0;return gs.map(g=>{const h=`<span data-a="${m}" data-b="${m+g[1]}">${esc(g[0])}</span>${w&&/[はをがでら]$/.test(g[0])&&0?'':''}`;m+=g[1];return h}).join('')};
  /* Japanese lines may only break between words, and never just before a particle or desu; the romaji spaces say where words end */
  const ok=new Set();let m=0;D[1].forEach((u,i)=>{m+=u[1];if(/\\s$/.test(u[0])&&!/^(wa|ga|ka|kara|desu|o|ni|made)\\b/.test(D[1].slice(i+1).map(x=>x[0]).join('')))ok.add(m)});
  let n=0;const ja=D[0].map(g=>{const a=n;n+=g[1];return `<span data-a="${a}" data-b="${n}">${esc(g[0])}</span>${ok.has(n)?'<wbr>':''}`}).join('');
  return [`<span class="cl" data-c="${c}">${ja}</span>`,`<span class="cl" data-c="${c}">${f(D[1])}</span>`]}
function txLine(l,i){
  if(l[0]==='h')return `<h3 data-i="${i}">${esc(l[2])}</h3>`;
  if(l[0]==='g')return `<button class="ln g" data-i="${i}"><span>${l[3].map(p=>{if(typeof p==='string')return esc(p);const D=TX.d.D[p[0]];
    return `<span class="gj" data-s="${p[1]}" data-e="${p[2]}">${esc(D[0].map(g=>g[0]).join(''))}<span class="gr"> (${esc(D[1].map(g=>g[0]).join(''))})</span></span>`}).join('')}</span></button>`;
  const cs=l[0]==='j'?l[4].map(x=>txJa(x[0])):[txJa(l[5])],en=l[0]==='j'?l[5]:l[6],qa=l[0]==='a'&&l[4],e=`<span class="te">${esc(en)}</span>`,
    lab=l[0]==='a'?(qa?'Your turn':'Repeat it'):{s:'Slowly',w:'Word by word'}[l[3]]||'Listen';
  return `<button class="ln ${l[0]}${qa?' qa':''}" data-i="${i}"><span class="pl">${lab}</span>${qa?e:''}<span class="tw"><span class="ta"><span class="tj" lang="ja" style="display:block">${cs.map(c=>c[0]).join(' ')}</span><span class="tq" style="display:block">${cs.map(c=>c[1]).join('   ')}</span></span></span>${qa?'':e}<span class="cd"><i></i></span></button>`}
/* Which other lines would give a hidden answer away: the same phrase, or most of it, within a screen or so */
function txLeaks(){const L=TX.d.L,D=TX.d.D,ja=d=>D[d][0].map(g=>g[0]).join('').replace(/\\s/g,''),C=TX.d.C,
  has=l=>l[0]==='g'?l[3].filter(p=>typeof p!=='string').map(p=>ja(p[0])):l[0]==='j'?[l[4].map(x=>ja(C[x[0]][0])).join('')]:l[0]==='a'?[ja(C[l[5]][0])]:[];
  const H=L.map(has);TX.leak=L.map((l,i)=>{if(l[0]!=='a'||!l[4])return null;const a=H[i][0],o=[];
    for(let j=Math.max(0,i-9);j<Math.min(L.length,i+9);j++)if(j!==i&&H[j].some(x=>x===a||x.length>2&&(a.includes(x)||x.includes(a))))o.push(j);return o})}
/* The glide. Each line's top should reach the reading height as it starts to be spoken. Joining those points and then smoothing the whole
   path over time (looking ahead as well as back) gives one steady drift: the next line is already arriving before its voice begins. */
const TXF=20;
function txPath(){if(!TX.d||!TX.els.length)return;const L=TX.d.L,b=$('tB'),n=Math.ceil(TX.d.dur*TXF)+2,y=new Float32Array(n),an=b.clientHeight*.36,P=[];
  L.forEach((l,i)=>{if(l[0]!=='h')P.push([l[1],TX.els[i].offsetTop-an])});const e=TX.els[L.length-1];P.push([TX.d.dur,e.offsetTop+e.offsetHeight/2-an]);
  let k=0;for(let q=0;q<n;q++){const t=q/TXF;while(k<P.length-2&&P[k+1][0]<=t)k++;const A=P[k],B=P[k+1];y[q]=A[1]+(B[1]-A[1])*Math.min(1,Math.max(0,(t-A[0])/(B[0]-A[0]||1)))}
  let a=y;const w=Math.round(1.1*TXF);   /* three running averages = a close match to a bell curve */
  for(let pass=0;pass<3;pass++){const o=new Float32Array(n);let sum=0,S=new Float64Array(n+1);for(let q=0;q<n;q++)S[q+1]=S[q]+a[q];
    for(let q=0;q<n;q++){const r=Math.min(w,q,n-1-q);o[q]=(S[q+r+1]-S[q-r])/(2*r+1)}a=o}
  TX.y=a}
const txY=t=>{const x=Math.max(0,Math.min(TX.y.length-1.001,t*TXF)),i=Math.floor(x);return TX.y[i]+(TX.y[i+1]-TX.y[i])*(x-i)};
function txDraw(){$('tB').innerHTML='<div class="tin" id="tIn">'+TX.d.L.map(txLine).join('')+'</div>';TX.els=[...$('tIn').children];TX.cur=-1;TX.hold=0;TX.off=0;TX.last=undefined;TX.lk='';$('tB').scrollTop=0;txLeaks();txPath();
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{if(TX.open)txPath()})}
function txLoad(){const c=AUC[AC.i];TX.id=c.id;TX.d=null;$('tT').textContent='Lesson '+c.n+': '+c.name;$('tB').innerHTML='';
  const ok=d=>{TXD[c.id]=d;if(TX.id!==c.id)return;TX.d=d;txDraw();txSync()};
  if(TXD[c.id]){ok(TXD[c.id]);return}
  fetch('course/'+c.id+'.tl.json?v='+c.tl).then(r=>{if(!r.ok)throw 0;return r.json()}).then(ok).catch(()=>{if(TX.id===c.id){TX.id='';$('tB').innerHTML='<h3>The transcript couldn’t load. Check your connection, then close this and open it again.</h3>'}})}
function txAt(t){const L=TX.d.L;let k=-1;for(let i=0;i<L.length;i++){if(L[i][1]>t+.05)break;if(L[i][0]!=='h')k=i}return k<0?L.findIndex(l=>l[0]!=='h'):k}
/* Where to be now. A jump or a hand scroll leaves an offset from the path, which melts away instead of snapping. */
function txMove(t,dt){if(!TX.y)return;const b=$('tB');if(Date.now()<TX.hold){TX.held=true;return}
  const y=txY(t),far=b.clientHeight*.7,ease=(o,ms)=>{TX.off=TX.from=o;TX.el=0;TX.ms=ms};
  if(TX.last===undefined)ease(0,1);else if(TX.held)ease(b.scrollTop-y,1400);
  else if(Math.abs(y-TX.last)>60)ease(Math.max(-far,Math.min(far,TX.off+TX.last-y)),900);
  TX.held=false;TX.last=y;
  if(TX.off){TX.el+=dt*1000;const x=matchMedia('(prefers-reduced-motion:reduce)').matches?1:Math.min(1,TX.el/TX.ms);TX.off=TX.from*(1-x*x*x*(x*(x*6-15)+10))}   /* eases out and in, never snaps */
  const z=Math.max(0,y+TX.off),f=Math.floor(z);if(b.scrollTop!==f)b.scrollTop=f;$('tIn').style.transform=`translate3d(0,${(f-z).toFixed(2)}px,0)`}   /* the part of a pixel that scrolling can't show */
/* The audio clock moves in small steps on some phones; run our own between its readings and pull it gently into line. */
function txNow(){const n=performance.now(),a=la.currentTime;let dt=Math.min(.1,(n-(TX.pn||n))/1000);TX.pn=n;
  if(la.paused||la.seeking||TX.ck===undefined||Math.abs(a-TX.ck)>.2)TX.ck=a;else{TX.ck+=dt*(la.playbackRate||1);TX.ck+=(a-TX.ck)*.08}
  TX.dt=dt;return TX.ck}
function txSync(){if(!TX.open)return;if(!txHas()){txClose();return}
  if(TX.id!==AUC[AC.i].id){txLoad();return}
  const tm=txNow(),du=la.duration||AUC[AC.i].dur,p=(tm/du*100).toFixed(1);
  const r=$('tR');if(!TX.drag&&r.value!==p){r.value=p;r.style.setProperty('--p',p+'%')}
  txT($('tC'),fmt(tm));txT($('tD'),fmt(du));txT($('tS'),AUC[AC.i].ch[acCh(tm)][0]);
  if(!TX.d)return;
  const L=TX.d.L,k=txAt(tm),l=L[k],el=TX.els[k],a=l[0]==='a',wait=a?tm<l[2]-.12:l[0]==='j'&&l[6]&&tm>=l[2]&&tm<l[6];
  if(k!==TX.cur){TX.els.forEach((e,i)=>{e.classList.toggle('now',i===k);if(i!==k){e.classList.remove('hot');e.querySelectorAll('.on').forEach(x=>x.classList.remove('on'))}
      if(L[i][0]==='a'&&L[i][4]){e.classList.toggle('open',i<k);if(i!==k)txT(e.querySelector('.pl'),'Your turn')}});TX.cur=k}
  /* fade other copies of the answer from the question onwards, and bring them back once it has been spoken */
  let n=k+1;while(n<L.length&&L[n][0]==='h')n++;
  const ask=a?(l[4]&&wait?k:-1):L[n]&&L[n][0]==='a'&&L[n][4]?n:-1,key=ask+(ask===k?'w':'');
  if(key!==TX.lk){TX.lk=key;const set=new Set(ask<0?[]:TX.leak[ask]);if(ask!==k)set.delete(k);TX.els.forEach((e,i)=>e.classList.toggle('lk',set.has(i)))}
  if(l[0]==='g')el.querySelectorAll('.gj').forEach(x=>x.classList.toggle('on',tm>=+x.dataset.s-.04&&tm<+x.dataset.e));
  else{
    const w0=a?l[1]:l[2],w1=a?l[2]:l[6],q=a&&l[4];
    if(q)el.classList.toggle('open',!wait);
    el.classList.toggle('hot',!!wait);
    txT(el.querySelector('.pl'),wait?(q?'Your turn':'Repeat it'):q?'Answer':{s:'Slowly',w:'Word by word'}[l[3]]||'Listen');
    if(wait)el.querySelector('.cd i').style.transform='scaleX('+Math.max(0,1-(tm-w0)/(w1-w0)).toFixed(3)+')';
    const cl=a?[[l[5],l[2]]]:l[4];
    el.querySelectorAll('.tj,.tq').forEach(row=>[...row.children].forEach((g,n)=>{const C=TX.d.C[cl[n][0]],x=tm-cl[n][1]+.04;let m=-1;
      if(x<=C[2]+.18)while(m+1<C[1].length&&C[1][m+1]<=x)m++;
      for(const q of g.children)if(q.dataset.a)q.classList.toggle('on',m>=+q.dataset.a&&m<+q.dataset.b)}))}
  txMove(tm,TX.dt)}
function txLoop(){cancelAnimationFrame(TX.raf);if(!TX.open)return;txSync();if(!la.paused||TX.off||TX.hold<Infinity&&Date.now()<TX.hold)TX.raf=requestAnimationFrame(txLoop)}
function txLock(){try{navigator.wakeLock&&navigator.wakeLock.request('screen').then(l=>{if(TX.open)TX.lock=l;else l.release()}).catch(()=>{})}catch(e){}}
function txIcon(){$('tI').innerHTML=la.paused?'<path d="M8 5l16 9-16 9z" fill="currentColor"/>':'<path d="M7 5h5v18H7zM16 5h5v18h-5z" fill="currentColor"/>';$('tGo').setAttribute('aria-label',la.paused?'Play':'Pause')}
function txShow(){if(TX.open||!txHas())return;TX.open=true;TX.cur=-1;TX.hold=0;TX.last=undefined;TX.ck=undefined;TX.lk='';$('trx').hidden=false;$('trx').classList.toggle('ans',!!st.txA);$('tA').setAttribute('aria-pressed',!!st.txA);
  document.body.style.overflow='hidden';try{history.pushState({tx:1},'')}catch(e){}
  txIcon();if(TX.id!==AUC[AC.i].id)txLoad();if(TX.y)txPath();txLock();txLoop();$('tX').focus({preventScroll:true})}
function txHide(){if(!TX.open)return;TX.open=false;cancelAnimationFrame(TX.raf);$('trx').hidden=true;document.body.style.overflow='';try{TX.lock&&TX.lock.release()}catch(e){}TX.lock=null}
function txClose(){if(history.state&&history.state.tx){try{history.back()}catch(e){}}txHide()}
function txGo(i){const l=TX.d&&TX.d.L[i];if(!l)return;TX.hold=0;try{la.currentTime=l[1]+.01}catch(e){}if(la.paused)lplay();txLoop()}
$('lTr').onclick=txShow;$('tX').onclick=txClose;addEventListener('popstate',()=>{if(TX.open)txHide()});
document.addEventListener('keydown',e=>{if(TX.open&&e.key==='Escape')txClose()});
$('tB').addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(b)txGo(+b.dataset.i)});
for(const ev of ['touchmove','wheel'])$('tB').addEventListener(ev,()=>{TX.hold=Date.now()+5000;if(la.paused)TX.hold=Infinity},{passive:true});   /* let them read back for a moment before following again */
$('tGo').onclick=()=>{la.paused?lplay():la.pause()};
$('tP').onclick=()=>{TX.hold=0;acJump(-1);txLoop()};$('tN').onclick=()=>{TX.hold=0;acJump(1);txLoop()};
$('tL').onclick=()=>{if(!TX.d)return;const L=TX.d.L;let i=txAt(la.currentTime);if(la.currentTime-L[i][1]<1.2){let j=i-1;while(j>=0&&L[j][0]==='h')j--;if(j>=0)i=j}txGo(i)};   /* pressed again straight away = one line further back */
$('tA').onclick=()=>{st.txA=!st.txA;save();$('trx').classList.toggle('ans',st.txA);$('tA').setAttribute('aria-pressed',st.txA)};
$('tR').oninput=e=>{TX.drag=true;TX.hold=0;const v=+e.target.value;e.target.style.setProperty('--p',v+'%');try{la.currentTime=v/100*(la.duration||AUC[AC.i].dur)}catch(x){}};$('tR').onchange=()=>{TX.drag=false;txLoop()};
for(const ev of ['play','pause','seeked','timeupdate','loadstart','ended'])la.addEventListener(ev,()=>{$('lTr').hidden=!txHas();if(TX.open){txIcon();txLoop()}});
addEventListener('resize',()=>{if(TX.open){txPath();TX.last=undefined;txLoop()}});
la.addEventListener('play',()=>{if(TX.hold===Infinity)TX.hold=0});
document.addEventListener('visibilitychange',()=>{if(TX.open&&document.visibilityState==='visible'){txLock();txLoop()}});
'''.replace('''${w&&/[はをがでら]$/.test(g[0])&&0?'':''}''','').replace('(gs,w)','gs')
r('/* Show-staff mode: full-screen card',JS+'/* Show-staff mode: full-screen card')
for n in range(1,7):r(f'{{"id": "lesson{n}", "n": {n},',f'{{"id": "lesson{n}", "tl": 1, "n": {n},')
open(F,'w').write(s)
