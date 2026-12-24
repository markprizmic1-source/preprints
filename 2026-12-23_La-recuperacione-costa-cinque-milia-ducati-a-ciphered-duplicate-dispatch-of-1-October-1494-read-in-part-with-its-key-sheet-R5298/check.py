#!/usr/bin/env python3
"""Recounts the numbers quoted in the paper from reading.txt and checks key.tsv."""
import re,collections
firm=doubt=unread=0; signs=collections.Counter(); clear=0; lines=0
for l in open('reading.txt',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    lab,txt=l.rstrip('\n').split('\t'); 
    clear+=len(re.findall(r'\{[^}]*\}',txt))
    body=re.sub(r'\{[^}]*\}|\([^)]*\)','',txt)
    for s in re.findall(r'\[([^\]]*)\]',body): signs[s]+=1
    body=re.sub(r'\[[^\]]*\]','',body)
    if body.strip(): lines+=1
    for w in body.split():
        d=w.endswith('?'); w=w.rstrip('?')
        unread+=w.count('.'); n=len(re.sub(r'[^a-z]','',w))
        if d: doubt+=n
        else: firm+=n
tot=firm+doubt+unread
print('lines with cipher:',lines)
print('letters read without doubt:',firm)
print('letters read with doubt:',doubt)
print('letters not read (estimate):',unread)
print('total (estimate):',tot)
print('read, with the doubtful: %d (%.1f%%)'%(firm+doubt,100*(firm+doubt)/tot))
print('read, without the doubtful: %d (%.1f%%)'%(firm,100*firm/tot))
known={'che','perche','7','null'}
print('word signs and nulls identified:',sum(v for k,v in signs.items() if k in known),dict((k,v) for k,v in signs.items() if k in known))
print('signs not identified:',sum(v for k,v in signs.items() if k not in known),dict((k,v) for k,v in signs.items() if k not in known))
# key table: 21 letters, two groups each, all 42 groups distinct, built as described
rows=[l.split('\t') for l in open('key.tsv',encoding='utf8').read().splitlines() if l and not l.startswith('#')]
g=[r[1] for r in rows]+[r[2] for r in rows]
assert len(rows)==21 and len(set(g))==42
pl='abcdefghilmnopqrstuxz'; assert ''.join(r[0] for r in rows)==pl
for k,L in enumerate('abcdefg'):
    assert [rows[3*k][1],rows[3*k+1][1],rows[3*k+2][1]]==[L+'i',L+'h',L]
for k,L in enumerate('mnopqrs'):
    assert [rows[3*k][2],rows[3*k+1][2],rows[3*k+2][2]]==[L+'u',L+'t',L]
print('key table: 21 letters, 42 distinct groups, pattern checked')
