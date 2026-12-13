
/* ---- What did they say? (Practice → Staff) ---- */
const simEn=(a,b)=>a.replace('plastic ','')===b.replace('plastic ','');
function staffStart(){G={on:true,type:'staff',qs:shuf(STF).slice(0,10),i:0,score:0};staffShow()}
function staffShow(){const q=G.qs[G.i];const others=[];for(const s of shuf(STF)){if(others.length>=3)break;if(s!==q&&!simEn(s.x.en,q.x.en)&&!others.some(o=>simEn(o.x.en,s.x.en)))others.push(s)}
  G.opts=shuf([q,...others]);G.done=false;
  $('gm').innerHTML=gHead(`Question ${G.i+1} of ${G.qs.length}`,`Score <b>${G.score}</b>`)+
   `<div class="gq"><div class="fl" style="color:#aeb8d6;font-size:13px">Staff say… what does it mean?</div><button class="fear" data-gplay="1" aria-label="Play again">${EAR.replace('<div class="fear">','').replace('</div>','')}</button><button class="gslow" data-gslow="1">▶ Slower</button><div id="pRev" style="min-height:3.4em"></div></div>
   <div class="gopts">${G.opts.map((o,k)=>`<button data-so="${k}">${esc(o.x.en)}</button>`).join('')}</div><div id="sRep"></div><div class="gnext" id="pNx"></div>`;
  setTimeout(()=>{if(G.on&&G.type==='staff')sayStaff(q.x.id)},250)}
function staffAnswer(k){if(G.done)return;G.done=true;const q=G.qs[G.i],ok=G.opts[k]===q;
  document.querySelectorAll('[data-so]').forEach((b,j)=>{b.disabled=true;if(G.opts[j]===q)b.classList.add('ok');else if(j===k)b.classList.add('bad')});
  if(ok){G.score++;srsRight(q.x.id)}else srsWrong(q.x.id);
  $('pRev').innerHTML=`<div class="gja jp">${esc(q.x.ja)}</div>${st.ro?`<div class="gro">${esc(q.x.ro)}</div>`:''}${q.x.tip?`<div class="gro">${esc(q.x.tip)}</div>`:''}`;
  $('sRep').innerHTML=q.r.length?`<div class="srep"><h3>You could say</h3>${q.r.map(r=>`<button class="srb" data-sr="${r.id}"><span class="srp" aria-hidden="true">▶</span><span><span class="pj jp">${esc(r.ja)}</span>${st.ro?`<span class="pr">${esc(r.ro)}</span>`:''}<span class="pe">${esc(r.en)}</span></span></button>`).join('')}</div>`
    :`<div class="srep"><p>No reply needed — a nod or “hai” is fine.</p></div>`;
  $('pNx').innerHTML=`<button class="ok" data-gnext="1">${G.i+1<G.qs.length?'Next':'See score'}</button>`;
  if(q.r.length){const id=q.r[0].id;setTimeout(()=>{if(G.on&&G.type==='staff'&&G.qs[G.i]===q){la.pause();sayPhrase(id)}},700)}}

/* ---- Signs: recognise, don't read ---- */
st.sgg=st.sgg||'all';
const sgFs=t=>{const n=[...t].length;return n<=1?'s1':n<=2?'s2':n<=3?'s3':n<=4?'s4':'s5'};
const sgFace=(s,big)=>`<span class="sgs st-${s.st} ${sgFs(s.ja)}${big?' big':''}" lang="ja">${esc(s.ja)}</span>`;
function sgDraw(){const g=st.sgg,L=SGN.filter(s=>g==='all'||s.g===g),gn=(SGG.find(x=>x[0]===g)||[0,'All signs'])[1];
  $('sg').innerHTML=`<div class="sgh"><h2>${esc(gn)}</h2><p>Signs to recognise, not to read — tap one to see what it means and hear it said. ${L.length} signs.</p></div>
   <div class="sgrid">${L.map(s=>`<button class="sgc" data-sg="${s.id}" aria-label="${esc(s.ja)} — show meaning"><span class="sgf">${sgFace(s)}</span><span class="sgb">${sgFace(s)}<b>${esc(s.en)}</b><span class="sgr">${esc(s.ro)}</span>${s.tip?`<span class="sgt">${esc(s.tip)}</span>`:''}</span></button>`).join('')}</div>
   <button class="fgo sgq" data-sgq="1">Quiz me on ${g==='all'?'all signs':esc(gn)}</button>`}

function sqStart(){const g=st.sgg,L=SGN.filter(s=>g==='all'||s.g===g),pool=L.length>=4?L:SGN;
  SQ={on:true,qs:shuf(pool).slice(0,10),i:0,score:0,pool};sqShow()}
function sqShow(){const q=SQ.qs[SQ.i];const others=shuf(SGN.filter(s=>s!==q&&s.en!==q.en&&!(SQ.pool.length>=4&&!SQ.pool.includes(s)))).slice(0,3);
  SQ.opts=shuf([q,...others]);SQ.done=false;
  $('sg').innerHTML=`<div class="ghead"><span>Sign ${SQ.i+1} of ${SQ.qs.length}</span><span>Score <b>${SQ.score}</b></span><button data-sqx="1">Stop</button></div>
   <div class="sqq"><div class="fl">What does this sign mean?</div>${sgFace(q,true)}<div id="sqR" class="sqr"></div></div>
   <div class="gopts">${SQ.opts.map((o,k)=>`<button data-sqo="${k}">${esc(o.en)}</button>`).join('')}</div><div class="gnext" id="sqN"></div>`}
function sqAnswer(k){if(SQ.done)return;SQ.done=true;const q=SQ.qs[SQ.i],ok=SQ.opts[k]===q;if(ok)SQ.score++;
  document.querySelectorAll('[data-sqo]').forEach((b,j)=>{b.disabled=true;if(SQ.opts[j]===q)b.classList.add('ok');else if(j===k)b.classList.add('bad')});
  $('sqR').innerHTML=`<b>${esc(q.ro)}</b>${q.tip?`<span>${esc(q.tip)}</span>`:''}`;saySign(q.id);
  $('sqN').innerHTML=`<button class="ok" data-sqn="1">${SQ.i+1<SQ.qs.length?'Next':'See score'}</button>`}
function sqEnd(){SQ.on=false;const n=SQ.qs.length,r=SQ.score/n,mood=r>=.9?'great':r>=.6?'good':'rough';
  const k='signs:'+st.sgg,prev=BEST[k]||0,nb=SQ.score>prev;if(nb){BEST[k]=SQ.score;try{localStorage.setItem('jp-phr-best',JSON.stringify(BEST))}catch(e){}}
  $('sg').innerHTML=`<div class="gend">${reactHtml(mood)}<h2>Signs quiz</h2><div class="big">${SQ.score} / ${n}</div><p>signs recognised${nb&&prev?' · <span class="nb">New best!</span>':prev?` · Best: ${Math.max(prev,SQ.score)}`:''}</p>
   <div class="gnext"><button class="ok" data-sgq="1">Play again</button><button data-sqx="1">Back to the signs</button></div></div>`}
document.querySelector('.sv').addEventListener('click',e=>{const t=e.target;
  const gw=t.closest('.rphr[data-w]');if(gw){playWord(gw.dataset.w,gw);return}
  const c=t.closest('[data-sg]');if(c){const open=!c.classList.contains('open');document.querySelectorAll('.sgc.open').forEach(x=>{if(x!==c)x.classList.remove('open')});c.classList.toggle('open',open);if(open)saySign(c.dataset.sg);return}
  if(t.closest('[data-sgq]')){sqStart();window.scrollTo(0,0);return}
  if(t.closest('[data-sqx]')){SQ.on=false;stopAll();sgDraw();return}
  const o=t.closest('[data-sqo]');if(o){sqAnswer(+o.dataset.sqo);return}
  if(t.closest('[data-sqn]')){SQ.i++;if(SQ.i>=SQ.qs.length)return sqEnd();sqShow()}});
