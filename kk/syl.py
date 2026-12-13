"""Syllable (mora) helpers: group Kokoro phonemes into morae with start times,
split Hepburn romaji into syllable units, and map Japanese characters to morae."""
import re

VOW = set('aiueoɯɨ')
NAS = set('ɴŋɲmn')
FRAME = 0.025  # seconds per duration frame (600 samples at 24 kHz)


def morae_from_phonemes(p, fr, vocab):
    """p: phoneme string fed to the model; fr: frame counts incl. <s> and </s>.
    Returns list of mora start times (s, from start of the model waveform)."""
    syms = [c for c in p if c in vocab]
    assert len(fr) == len(syms) + 2, (len(fr), len(syms))
    t = fr[0]  # skip <s>
    starts = []
    cur = None  # start frame of the mora being built
    for i, c in enumerate(syms):
        d = fr[i + 1]
        nxt = syms[i + 1] if i + 1 < len(syms) else ''
        if c in VOW:
            starts.append(cur if cur is not None else t)
            cur = None
        elif c == 'ː':
            starts.append(t)
        elif c == 'ʔ':
            starts.append(t)
        elif c in NAS and nxt not in VOW and nxt != 'ʲ':
            if cur is not None:  # stray consonant before a moraic nasal
                starts.append(cur)
                cur = None
            starts.append(t)
        elif c in ' .,!?…、。？！' or not c.strip():
            cur = None
        else:  # consonant / palatal marker: part of the next mora
            if cur is None:
                cur = t
        t += d
    return [s * FRAME for s in starts]


def romaji_units(ro):
    """Split romaji into display units with mora counts.
    Returns list of (text, morae) covering ro exactly (spaces/punctuation attached)."""
    s = ro
    units = []
    i = 0
    low = s.lower()
    V = 'aiueoāīūēôōâêîû'
    LONG = 'āīūēōôâêîû'
    while i < len(s):
        c = low[i]
        if not c.isalpha():
            if units:
                units[-1] = (units[-1][0] + s[i], units[-1][1])
            else:
                units.append((s[i], 0))
            i += 1
            continue
        j = i
        m = 0
        # geminate consonant (small tsu): doubled consonant or "tch"
        if c not in V and c != 'n' and i + 1 < len(s) and (low[i + 1] == c or low[i:i + 3] == 'tch'):
            m += 1
            j += 1
        # moraic n: n not followed by a vowel or y
        if low[j] == 'n' and (j + 1 >= len(s) or (low[j + 1] not in V and low[j + 1] != 'y')):
            if m:  # 'nn' handled as geminate above shouldn't happen
                pass
            units.append((s[i:j + 1], m + 1))
            i = j + 1
            continue
        while j < len(s) and low[j].isalpha() and low[j] not in V:
            j += 1
        if j < len(s) and low[j] in V:
            m += 2 if low[j] in LONG else 1
            j += 1
            units.append((s[i:j], m))
        else:  # trailing consonants with no vowel
            units.append((s[i:j], max(m, 1)))
        i = j
    return units


SMALL = set('ゃゅょぁぃぅぇぉャュョァィゥェォヮゎ')
KANA = re.compile(r'[ぁ-ゟ゠-ヿー]')


def kana_morae(t):
    return sum(1 for ch in t if KANA.match(ch) and ch not in SMALL)


def ja_units(ja, chunks):
    """Mora count per character group of ja. Kanji runs take their count from the
    word reading (chunk[3]); kana count one each (small kana zero).
    Returns [(start, end, morae)] covering ja, or None if it can't be matched."""
    out = []
    pos = 0
    for c in chunks:
        text, read = c[0], c[3] or c[0]
        k = ja.find(text, pos)
        if k < 0:
            return None
        out += [(q, q + 1, 0) for q in range(pos, k)]
        end = k + len(text)
        segs = []
        q = k
        while q < end:
            if KANA.match(ja[q]):
                segs.append([q, q + 1, 'k']); q += 1
            else:
                j = q
                while j < end and not KANA.match(ja[j]):
                    j += 1
                segs.append([q, j, 'x']); q = j
        blocks = [g for g in segs if g[2] == 'x']
        total = kana_morae(c[3]) if c[3] else sum(m for _, m in romaji_units(c[1]))
        kmor = total - kana_morae(text)
        if blocks:
            if kmor < len(blocks):
                return None
            lens = [b[1] - b[0] for b in blocks]
            share = [max(1, round(kmor * l / sum(lens))) for l in lens]
            share[-1] = kmor - sum(share[:-1])
            if share[-1] < 1:
                return None
        elif kmor != 0:
            return None
        bi = 0
        for g in segs:
            if g[2] == 'k':
                out.append((g[0], g[1], 0 if ja[g[0]] in SMALL else 1))
            else:
                out.append((g[0], g[1], share[bi])); bi += 1
        pos = end
    out += [(q, q + 1, 0) for q in range(pos, len(ja))]
    return out
