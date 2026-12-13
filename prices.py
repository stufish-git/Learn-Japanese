ONES_K=['','いち','に','さん','よん','ご','ろく','なな','はち','きゅう']
ONES_R=['','ichi','ni','san','yon','go','roku','nana','hachi','kyū']
TENS_K=['','じゅう','にじゅう','さんじゅう','よんじゅう','ごじゅう','ろくじゅう','ななじゅう','はちじゅう','きゅうじゅう']
TENS_R=['','jū','nijū','sanjū','yonjū','gojū','rokujū','nanajū','hachijū','kyūjū']
HUN_K=['','ひゃく','にひゃく','さんびゃく','よんひゃく','ごひゃく','ろっぴゃく','ななひゃく','はっぴゃく','きゅうひゃく']
HUN_R=['','hyaku','nihyaku','sanbyaku','yonhyaku','gohyaku','roppyaku','nanahyaku','happyaku','kyūhyaku']
THO_K=['','せん','にせん','さんぜん','よんせん','ごせん','ろくせん','ななせん','はっせん','きゅうせん']
THO_R=['','sen','nisen','sanzen','yonsen','gosen','rokusen','nanasen','hassen','kyūsen']
def under(n):
    k=[];r=[]
    for arr_k,arr_r,d in [(THO_K,THO_R,n//1000%10),(HUN_K,HUN_R,n//100%10),(TENS_K,TENS_R,n//10%10),(ONES_K,ONES_R,n%10)]:
        if d: k.append(arr_k[d]);r.append(arr_r[d])
    return k,r
def reading(n):
    k=[];r=[]
    if n>=10000:
        m=n//10000;mk,mr=under(m)
        if m==1: mk,mr=['いち'],['ichi']
        k+=mk+['まん'];r+=[' '.join(mr)+'man']
        n%=10000
    uk,ur=under(n);k+=uk;r+=ur
    return ''.join(k)+'えん',(' '.join(r)+'-en').replace(' -en','-en').strip()
PRICES=[100,120,150,180,200,250,280,300,350,380,400,450,500,550,580,600,680,700,750,780,800,850,900,980,
        1000,1200,1500,1800,2000,2500,3000,3200,3800,4500,5000,6800,8000,9800,10000,12000,15000,25000,38000]
if __name__=='__main__':
    import sys;sys.path.insert(0,'/home/claude/kk')
    from synth import ph
    for p in PRICES:
        k,r=reading(p);print(f'{p:>6} {r:28s} {k:18s}| {ph(k)}')

KD='〇一二三四五六七八九'
def kanji(n):
    s=''
    if n>=10000: m=n//10000;s+=(kanji_under(m) or '一')+'万';n%=10000
    return s+kanji_under(n)+'円'
def kanji_under(n):
    s=''
    for unit,d in [('千',n//1000%10),('百',n//100%10),('十',n//10%10)]:
        if d: s+=('' if d==1 else KD[d])+unit
    if n%10: s+=KD[n%10]
    return s
