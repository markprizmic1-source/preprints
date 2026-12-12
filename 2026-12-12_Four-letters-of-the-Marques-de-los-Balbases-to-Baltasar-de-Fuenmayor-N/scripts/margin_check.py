#!/usr/bin/env python3
"""Check a key against the ten letters that carry a contemporary margin decipherment.
For each letter: decode the public transcription's cipher lines (C:) with (a) the public key alone and (b) the public key
plus key_added_here.tsv and the figure rule, and compare the decoded letter stream with the joined margin text (M:).
Usage: python3 -I margin_check.py [token ...]   (tokens: show the margin text around each occurrence)"""
import json, re, os, sys, difflib, unicodedata
here = os.path.dirname(os.path.abspath(__file__)); base = os.path.dirname(here)
pub = json.load(open(os.path.join(base, 'prior-art-cyphersolver', 'key.json'), encoding='utf-8'))
mine = dict(pub)
for line in open(os.path.join(base, 'key_added_here.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    p = line.rstrip('\n').split('\t'); mine[p[0]] = p[1]
for k in ['86', '98']: mine.pop(k, None)

def normtok(t, rule):
    t = t.rstrip('?')
    if rule:
        if t in ('r', 'v'): t = '3+'
        if re.fullmatch(r'\d\d', t) and 85 <= int(t) <= 99:
            n = int(t); t = str(40 + n % 10) if n >= 90 else str(n - 40)
    return t

def val(t, key, rule):
    if t.startswith('#'): return t[1:]
    t0 = normtok(t, rule)
    if t0 in key: return key[t0]
    if t0.endswith('.') and t0[:-1] in key: return key[t0[:-1]]
    return None

def norm_letters(s):
    s = unicodedata.normalize('NFKD', s.lower()); out = []; idx = []
    for i, ch in enumerate(s):
        if not ch.isalpha() or unicodedata.combining(ch): continue
        ch = {'v': 'u', 'b': 'u', 'y': 'i', 'z': 'c', 'j': 'i', 'x': 's', 'q': 'c', 'k': 'c'}.get(ch, ch)
        if ch == 'h': continue
        if out and out[-1] == ch: continue
        out.append(ch); idx.append(i)
    return ''.join(out), idx

def load(rec):
    C = []; M = []
    for line in open(os.path.join(base, 'prior-art-cyphersolver', 'tx', rec + '.txt'), encoding='utf-8'):
        if line.startswith('C:'): C += [t for t in line[2:].split() if t != '/']
        elif line.startswith('M:'): M.append(line[2:].strip())
    return C, ' '.join(M)

def decode(C, key, rule):
    s = ''; spans = []; unk = 0
    for t in C:
        v = val(t, key, rule)
        a = len(s)
        if v is None: unk += 1; v = ''
        v = re.sub(r'\?+$', '', v)
        if v in ('.',): v = ''
        s += v + ' '
        spans.append((t, a, len(s)))
    return s, spans, unk

want = sys.argv[1:]
tot = {}
for n in [985, 986, 987, 988, 989, 990, 991, 993, 994, 995]:
    rec = 'R%d' % n
    C, M = load(rec)
    mn, midx = norm_letters(M)
    row = [rec, len(C)]
    for name, key, rule in (('public', pub, False), ('mine', mine, True)):
        s, spans, unk = decode(C, key, rule)
        dn, didx = norm_letters(s)
        sm = difflib.SequenceMatcher(None, dn, mn, autojunk=False)
        match = sum(b.size for b in sm.get_matching_blocks())
        row += [unk, len(dn), match, round(match / max(1, len(mn)), 3)]
        tot.setdefault(name, [0, 0, 0, 0]); tot[name][0] += unk; tot[name][1] += match; tot[name][2] += len(mn); tot[name][3] += len(C)
        if name == 'mine' and want:
            # map decoded positions to margin positions
            d2m = {}
            for b in sm.get_matching_blocks():
                for k in range(b.size): d2m[b.a + k] = b.b + k
            pos_of = {}
            for j, i in enumerate(didx): pos_of[i] = j
            for (t, a, e) in spans:
                t0 = normtok(t, True)
                if t0 in want or t in want:
                    # nearest decoded normalized index before a
                    js = [pos_of[i] for i in range(max(0, a - 40), a) if i in pos_of]
                    ms = [d2m[j] for j in js if j in d2m]
                    if ms:
                        m = ms[-1]; o = midx[m]
                        print(f'  {rec} {t}: decode "...{s[max(0,a-45):e+45]}..."')
                        print(f'       margin "...{M[max(0,o-45):o+70]}..."')
                    else:
                        print(f'  {rec} {t}: decode "...{s[max(0,a-45):e+45]}..." (no margin alignment)')
    print(rec, 'groups', row[1], '| public key: no value', row[2], 'margin letters matched', row[5], '| with my key: no value', row[6], 'matched', row[9], '(margin letters', len(mn), ')')
for name in tot:
    u, m, L, c = tot[name]
    print(name, 'all ten letters: groups', c, 'without value', u, 'margin letters matched', m, 'of', L, '=', round(m / L, 3))

