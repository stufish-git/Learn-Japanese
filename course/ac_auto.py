import sys
P=sys.argv[1];s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a));s=s.replace(a,b)
rep("function acStart(i){const c=AUC[i],p=acPos[c.id]||{},at=p.t>20&&p.t<c.dur-20?p.t-3:0;",
    "function acStart(i,fresh){const c=AUC[i],p=acPos[c.id]||{},at=!fresh&&p.t>20&&p.t<c.dur-20?p.t-3:0;")
rep("function acJump(dir){const c=AUC[AC.i],tm=la.currentTime;let k=acCh(tm);",
    "function acJump(dir){const c=AUC[AC.i],tm=la.currentTime;let k=acCh(tm);\n  if(dir<0&&k===0&&AC.i>0){acStart(AC.i-1,true);return}   /* back during a lesson's opening = repeat the lesson before */")
rep("function acEnd(){const c=AUC[AC.i];acPos[c.id]={t:0,done:true};acSaveP();AC.ci=-1;$('lStg').textContent='Lesson complete'+(AC.i<AUC.length-1?' — lesson '+(c.n+1)+' is next':' — that’s the whole course');acList()}",
    "function acEnd(){const c=AUC[AC.i];acPos[c.id]={t:0,done:true};acSaveP();AC.ci=-1;\n  if(AC.i<AUC.length-1){acStart(AC.i+1,true);return}   /* carry straight on into the next lesson */\n  $('lStg').textContent='That’s the whole course — well done';acList()}")
rep("Six story lessons, about 20 minutes each. An English teacher sets the scene, you hear the Japanese, then say it in the pause. Each lesson builds on the last, so start at lesson 1.",
    "Six story lessons, about 20 minutes each. An English teacher sets the scene, you hear the Japanese, then say it in the pause. Each lesson builds on the last, so start at lesson 1. Lessons play on into the next one; press back during a lesson’s opening to repeat the one before.")
open(P,'w').write(s);print('ok',P)
