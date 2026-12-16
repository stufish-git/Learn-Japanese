"""Turn a lesson's timeline (written by lesson.py) into the transcript file the app reads.
   python3 transcript.py 1   ->  course/lesson1.tl.json   (copy to course/ on main)
File: D  display entries [[ja group, syllables]...], [[romaji unit, syllables]...], English
      C  spoken clips: [display entry, syllable start times inside the clip, clip length]
      L  lines in order:
         ['h', start, scene]                     scene heading
         ['g', start, end, parts]                teacher; a part is text, or [display entry, start, end]
         ['j', start, end, kind, [[clip, start]...], English, pause end or 0]      kind: l listen, s slowly, w word by word
         ['a', pause start, reveal, end, 1 recall / 0 repeat, clip, English]       the learner's turn, then the answer"""
import json,re,sys,glob
sys.path.insert(0,'/home/claude/kk')
from syl import romaji_units,KANA,SMALL
from disp import D as SRC,EXTRA
n=int(sys.argv[1]);HERE='/home/claude/course/'
src=glob.glob(f'{HERE}Lesson {n} - *.timeline.json')[0]
T=json.load(open(src));ch=json.load(open(src.replace('.timeline','')))
def groups(ja):
    out=[]
    for m in re.finditer(r'\[([^|\]]+)\|([^\]]+)\]|(.)',ja):
        if m[1]:out.append([m[1],sum(c not in SMALL for c in m[2])])
        else:
            c=m[3];k=1 if KANA.match(c) and c not in SMALL else 0
            if k==0 and out and (c in SMALL or not KANA.match(c)):out[-1][0]+=c     # small kana, spaces and commas stay with the one before
            else:out.append([c,k])
    return out
D=[];DI={};C=[];CI={}
# lessons recorded in one run share a cache, so keep only the clips this lesson plays
used={(p[0],p[2]) for e in T['tl'] if e[0]=='j' for p in e[4]}|{(p[0],1.0) for e in T['tl'] if e[0]=='g' for p in e[3] if len(p)>1}
T['mo']=[m for m in T['mo'] if (m[0],m[1]) in used]
missing=sorted({x[0] for x in T['mo']}-set(SRC))
if missing:sys.exit('disp.py has no entry for: '+' '.join(missing))
bad=[]
for k,sp,mo,dur in T['mo']:
    mo=[x for i,x in enumerate(mo) if i not in EXTRA.get(k,())]
    if k not in DI:
        ja,ro,en=SRC[k];DI[k]=len(D);D.append([groups(ja),[list(u) for u in romaji_units(ro)],en])
    d=D[DI[k]];a,b=sum(g[1] for g in d[0]),sum(u[1] for u in d[1])
    if not(a==b==len(mo)):bad.append((k,'ja',a,'romaji',b,'spoken',len(mo)))
    CI[(k,sp)]=len(C);C.append([DI[k],mo,dur])
if bad:print('\n'.join(map(str,bad)));sys.exit('syllable counts differ')
assert len({k for k,_ in CI})==len(D)
L=[];tl=T['tl'];KIND={'listen':'l','slow':'s','words':'w'};ci=0;i=0
def same(j,x):return j[0]=='j' and j[3]=='listen' and j[4][0][0]==x
while i<len(tl):
    e=tl[i]
    while ci<len(ch) and ch[ci][1]<=e[1]+.02:L.append(['h',ch[ci][1],re.sub(r' \d$','',ch[ci][0])]);ci+=1
    if e[0]=='g':
        L.append(['g',e[1],e[2],[p[0] if len(p)==1 else [DI[p[0]],p[1],p[2]] for p in e[3] if p[0]]])
    elif e[0]=='j':
        ks=[p[0] for p in e[4]];full=''.join(ks)
        L.append(['j',e[1],e[2],KIND[e[3]],[[CI[(p[0],p[2])],p[1]] for p in e[4]],SRC[full if full in SRC else ks[0]][2],0])
    else:
        nx=tl[i+1] if i+1<len(tl) else None
        if nx and same(nx,e[3]):
            pv=tl[i-1];rep=same(pv,e[3]) or (pv[0]=='g' and pv[3]in([['Again.']],[['Once more.']]) )
            L.append(['a',e[1],nx[1],nx[2],0 if rep else 1,CI[(e[3],1.0)],SRC[e[3]][2]]);i+=1
        else:L[-1][6]=e[2]                                  # pause after part of a build-up
    i+=1
out=f'{HERE}lesson{n}.tl.json'
json.dump({'dur':round(T['dur'],2),'D':D,'C':C,'L':L},open(out,'w'),ensure_ascii=False,separators=(',',':'))
print(out,len(open(out).read()),'chars',len(L),'lines',len(D),'phrases')
