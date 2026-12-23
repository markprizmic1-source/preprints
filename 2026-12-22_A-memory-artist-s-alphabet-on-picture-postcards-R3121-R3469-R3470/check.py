#!/usr/bin/env python3
"""Check that every reading can be written with the key, letter for letter, and count the signs.
usage: python3 check.py
A digit may stand only for the letters of its class; a letter written in clear stands for itself
(in R3121, from "auch" on, the five vowel letters stand for vowels)."""
import re
HUGO = {'1':'dt','2':'n','3':'m','4':'r','5':'s','6':'blp','7':'fv','8':'h','9':'gk'}
REVENTLOW = {'1':'td','2':'nv','3':'mw','4':'rq','5':'s','6':'bp','7':'f','8':'hj','9':'gk','0':'lz'}
VOW = {'m':'a','l':'e','f':'i','s':'o','h':'u'}
def rows(fn):
    for ln in open(fn, encoding='utf-8'):
        if ln.startswith('#') or not ln.strip(): continue
        yield ln.rstrip('\n').split('\t')
def clean(s): return re.sub(r'\([^)]*\)|\[\.\.\]', '', s).replace('{P>6}', '6')
tot = {}
for rec, key in (('R3469', HUGO), ('R3470', HUGO), ('R3121', REVENTLOW)):
    T = list(rows(rec + '_transcription.txt')); R = list(rows(rec + '_reading.txt'))
    assert [t[0] for t in T] == [r[0] for r in R]
    digits = clear = words = 0; use = {}; bad = []; sub = False
    for (lab, c), (_, p) in zip(T, R):
        cw, pw = clean(c).split(), clean(p).split()
        assert len(cw) == len(pw), (rec, lab, len(cw), len(pw))
        for a, b in zip(cw, pw):
            if rec == 'R3121' and lab == '04' and a.startswith('ah'): sub = True
            broken = a.endswith('\\'); words += not broken
            x = re.sub(r'[-=.,!?\\]', '', a); y = re.sub(r'[-=.,!?\\]', '', b).lower()
            x = x.replace('s"', 'ö') if sub else x
            toks = list(x); i = j = 0
            while i < len(toks):
                t = toks[i]; q = y[j] if j < len(y) else ''
                if t.isdigit():
                    digits += 1; use.setdefault(t, {}); use[t][q] = use[t].get(q, 0) + 1
                    if q not in key[t] or not q: bad.append((lab, a, b, t, q))
                else:
                    clear += 1; tl = t.lower()
                    want = tl
                    if sub and tl in VOW and not (tl == 'h' and i and toks[i-1] == 'c') : want = VOW[tl]
                    if q != want: bad.append((lab, a, b, t, q))
                i += 1; j += 1
            if j != len(y): bad.append((lab, a, b, 'length', ''))
    print(rec, 'words', words, '| digits', digits, '| letters in clear', clear, '| mismatches', len(bad))
    for b in bad: print('   ', b)
    print('   ', {k: use[k] for k in sorted(use)})
