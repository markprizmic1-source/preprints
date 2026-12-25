"""Recount every number in paper.md from the data files in this folder."""
import glob, os, re, collections
from blindread import load, leaf_stats, known
here = os.path.dirname(os.path.abspath(__file__))
LEAVES = [('s089', 'scan 89'), ('s264', 'scan 264'), ('s269', 'scan 269'), ('s270R', 'scan 270, right page'), ('s272', 'scan 272')]
print('1. Blind readings (three readers per leaf, original filters)')
tot = ch = tot4 = ch4 = 0; nreaders = 0; ctrl = None
for code, name in LEAVES:
    R = {f[-5]: load(f) for f in sorted(glob.glob(f'{here}/readings/{code}_reading_*.tsv'))}
    nreaders += len(R)
    conf, n4, c, c4 = leaf_stats(R)
    tot += len(conf); ch += c; tot4 += n4; ch4 += c4
    print(f'   {name:22s} readers {len(R)}  words read {[len(R[k]) for k in sorted(R)]}  confirmed {len(conf):3d}  chance {c:5.1f}  4+ letters {n4:3d} (chance {c4:4.1f})')
ctrl = load(f'{here}/readings/s_x_reading_A.tsv')
print(f'   TOTAL confirmed {tot}, expected by chance {ch:.1f}, net {tot-ch:.1f}; 4+ letters {tot4} (chance {ch4:.1f})')
print(f'   readers on the five leaves: {nreaders}; blank-paper control words: {len(ctrl)}')
print(f'   net share of an estimated 1,300 words: {100*(tot-ch)/1300:.1f}%')
print('2. Line-smoothed filter (fourth reader per leaf): words read per leaf')
for code, name in LEAVES:
    f = f'{here}/readings_linesmoothed/{code}_reading_D.tsv'
    print(f'   {name:22s} {len(load(f))}')
print('3. Copie No. 1 code (transcription by CypherSolver)')
t = open(f'{here}/copie1_transcription_cyphersolver.txt', encoding='utf-8').read().split('\n')
toks = re.findall(r'\[[^\]]*\]|\d+', ' '.join(l for l in t if not l.startswith('#')))
nums = [int(x) for x in toks if not x.startswith('[')]
c = collections.Counter(nums)
small = [n for n in nums if n <= 21]
print(f'   numbers {len(nums)}, distinct {len(c)}, singletons {sum(1 for v in c.values() if v == 1)}, max {max(nums)}')
print(f'   numbers 1-21: {len(small)} ({100*len(small)/len(nums):.0f}%)')
after_clear = [toks[i+1] for i, x in enumerate(toks[:-1]) if x.startswith('[') and not toks[i+1].startswith('[')]
print(f'   coded stretches after clear words: {len(after_clear)}; starting with a number 1-21: {sum(1 for x in after_clear if int(x) <= 21)}')
def follows(a, b):
    idx = [i for i, x in enumerate(toks) if x == str(a)]
    return sum(1 for i in idx if i + 1 < len(toks) and toks[i+1] == str(b)), len(idx)
for a, b in ((155, 7), (371, 12)):
    k, n = follows(a, b); print(f'   {a} followed by {b}: {k} of {n}')
for seq in ('155 7 204 3 9 7', '390 217 8 5 2', '42 9 7 62 147 300', '220 43 19 8'):
    s = ' '.join(x for x in toks if not x.startswith('['))
    print(f'   "{seq}" occurs {s.count(seq)} times')
