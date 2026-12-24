"""R7514: decode transcription_v3.txt with key.tsv, compare with words.tsv, recount every number used in reading.md."""
import re, collections, os
H = os.path.dirname(os.path.abspath(__file__))
key = {}
for l in open(os.path.join(H, 'key.tsv'), encoding='utf8').read().split('\n')[1:]:
    if l.strip():
        s, v = l.split('\t')[:2]; key[s] = {'l-stroke': 'L', 'z-dot': 'Z'}.get(v, v)
runs = collections.OrderedDict(); signs = collections.Counter(); clear = 0
for l in open(os.path.join(H, 'transcription_v3.txt'), encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    name, _, body = l.split(None, 2); r = {'R1a': 'R1', 'R1b': 'R1'}.get(name, 'B' if name[0] == 'B' else name)
    for t in body.split():
        if t[0] == '{': clear += 1; continue
        signs[t] += 1; runs.setdefault(r, []).append(key[t])
txt = {r: ''.join(v) for r, v in runs.items()}
want = collections.OrderedDict(); n = 0; slips = 0
for l in open(os.path.join(H, 'words.tsv'), encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    r, w, m, note = (l.rstrip('\n').split('\t') + ['', ''])[:4]; want.setdefault(r, []).append(w); n += 1
    slips += ('left out' in note) + ('written for' in note)
for r in txt:
    assert ''.join(want[r]) == txt[r], (r, txt[r], ''.join(want[r])); print(r, len(txt[r]), ' '.join(want[r]))
tot = sum(signs.values()); shapes = len(signs) - ('8c' in signs)
print('signs', tot, '| different signs', shapes, '(8 and 8c counted as one) | letters', len(set(key.values())))
print('clear words inside the cipher', clear, '| cipher words', n, 'all read | slips of the writer', slips)
print('signs seen once:', [s for s in signs if signs[s] == 1], '| commonest:', signs.most_common(6))
assert (tot, shapes, n, slips) == (158, 21, 31, 2)
