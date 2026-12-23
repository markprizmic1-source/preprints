#!/usr/bin/env python3
"""Decode the R1579 transcription with key.tsv. One value per sign, no language model.
Usage: python3 decode.py R1579_transcription.txt key.tsv"""
import sys, csv, re, collections
tr, keyf = sys.argv[1], sys.argv[2]
key = {r['label']: r for r in csv.DictReader(open(keyf, encoding='utf-8'), delimiter='\t')}
frag = collections.OrderedDict(); cnt = collections.Counter(); types = collections.Counter(); nfrag = collections.Counter()
for ln in open(tr, encoding='utf-8'):
    ln = ln.rstrip('\n')
    if not ln or ln.startswith('#'): continue
    line, img, toks = ln.split('\t')
    nfrag[img] += 1
    out = []
    clear = re.findall(r'\{[^}]*\}', toks)
    body = re.sub(r'\{[^}]*\}', ' {} ', toks)
    ci = 0
    for w in body.split():
        if w == '{}':
            out.append(clear[ci]); ci += 1; cnt['clear or remark'] += 1; continue
        pre = '~' if w.startswith('~') else ''; post = '~' if w.endswith('~') else ''
        w = w.strip('~'); s = ''
        for t in w.split('.'):
            doubt = t.endswith('?') and t != '?'
            lab = t[:-1] if doubt else t
            if lab == '?':
                s += '?'; cnt['signs not read'] += 1; cnt['signs'] += 1; continue
            k = key[lab]; cnt['signs'] += 1; types[lab] += 1
            cnt[k['kind']] += 1
            if doubt: cnt['doubtful'] += 1
            s += k['value']
        s = s.replace('cg', 'ch') if False else s
        if w == 'D': s = 'ich'; cnt['D alone = ich'] += 1
        out.append(pre + s + post); cnt['groups'] += 1
    frag.setdefault(line, []).append((img, ' '.join(out)))
print('# decode of', tr)
for line, fs in frag.items():
    print(line + ': ' + '  |  '.join(f'({img}) {s}' for img, s in fs))
print()
print('# joined text')
for line, fs in frag.items():
    s = ' '.join(x for _, x in fs)
    s = s.replace('~ ~', '').replace('~', '')
    print(line + ': ' + s)
print()
print('# counts')
print('lines', len(frag), '| fragments image 9:', nfrag['9'], '| fragments image 7:', nfrag['7'])
for k in ['signs', 'groups', 'letter', 'letter group', 'word sign', 'open', 'signs not read', 'doubtful', 'D alone = ich', 'clear or remark']:
    print(k, cnt[k])
print('sign types used', len(types))
print('word-sign counts', {k: v for k, v in types.items() if key[k]['kind'] == 'word sign'})
print('open-sign counts', {k: v for k, v in types.items() if key[k]['kind'] == 'open'})
