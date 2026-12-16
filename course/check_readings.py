"""Check how the voice will read the Japanese BEFORE recording (takes seconds, makes no audio).
   python3 check_readings.py
1. Slow, split-up lines ('お、ハ、よう') must sound like the whole word they teach. A lone は is read "wa" and a split ひゃ "hiya": write that syllable in katakana.
2. Every entry in disp.py must have as many written syllables as the voice speaks."""
import sys,re
sys.path.insert(0,'/home/claude/kk')
from misaki import ja
from syl import morae_from_phonemes,romaji_units,KANA,SMALL
from disp import D,EXTRA
g=ja.JAG2P()
def ph(t):r=g(t);return r[0] if isinstance(r,tuple) else r
src=open('transcript.py').read();exec(src[src.index('def groups'):src.index('D=[];DI')])
hira=lambda t:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in t)
norm=lambda p:re.sub('[ ,.]','',p).replace('ŋ','ɴ').replace('m','ɴ').replace('ɲ','ɴ').replace('n','ɴ').replace('ː','').replace('ii','i')
W={hira(k):k for k in D if '、' not in k};bad=0
for k,(a,r,e) in D.items():
    p=ph(k);n=len(morae_from_phonemes(p,[1]*(len(p)+2),set(p)))-len(EXTRA.get(k,[]));x=sum(q[1] for q in groups(a));y=sum(u[1] for u in romaji_units(r))
    if not n==x==y:bad+=1;print('COUNT',k,'spoken',n,'written',x,'romaji',y,p)
    w=W.get(hira(k.replace('、',''))) if '、' in k else None
    if w and norm(ph(w))!=norm(p):bad+=1;print('SOUND',k,p,' but the word',w,'is',ph(w))
print(len(D),'checked,',bad,'to look at')
