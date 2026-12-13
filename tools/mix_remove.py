import sys
P=sys.argv[1];s=open(P).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:70],s.count(a));s=s.replace(a,b)
# list: no Workout row, no Single mixes section
rep("$('trk').innerHTML=(mixes.length?`<li><button class=\"wk\" data-t=\"workout\" aria-current=\"${cur==='workout'}\"><span><b>Workout — all phrases</b><small>All 7 sections, random order, 3 mixes back to back, then repeats</small></span><span class=\"d\">${Math.round(tot/60)} min</span></button></li>`:'')+",
    "$('trk').innerHTML=")
rep("+\n   '<li class=\"lh\">Single mixes</li>'+mixes.map(row).join('');",";")
# play with nothing chosen: start the Phrase player
rep("if(!lt&&!HF.on&&!AC.on){const m=TR.find(t=>t.group==='mix');if(!m)return;wk='workout';lload(m)}","if(!lt&&!HF.on&&!AC.on){hfStart();return}")
# ignore any old mix entries (a phone may still hold the old track list)
rep("then(j=>{TR=j;","then(j=>{TR=j.filter(t=>t.group!=='mix');",2)
# tips
rep("    <li>The Workout plays all three mixes back to back (about 52 minutes) and then starts again; your place is remembered.</li>\n","")
open(P,'w').write(s);print('ok',P)
