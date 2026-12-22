#!/usr/bin/env python3
# Decode R5418 with the Cotta key table. Usage: python3 R5418_decode.py R5418_transcription.txt key_albertoni97_f48r_Frackiewicz.tsv
# Extra entries in key.update() are nulls and word signs of the key sheet, and readings of this slip (see paper, notes).
import csv,re,sys
K=sys.argv[2]
key={r['sign']:r['value'] for r in csv.DictReader(open(K),delimiter='\t',quoting=3)}
key.update({'nonN':'','perN':'','fN':'','arcuy':'','ee':'[Florentini]','7':'z','7ob':'ob','2#':'','2oo':'','33':'','99':'','ss':'','bus':'','A@':'','SV':'[la Signoria Vostra]','QUE':'que','CHE':'che','NON':'non','8=':'op','blot':'?','-o':'?'})
for line in open(sys.argv[1]):
    if line.startswith('#') or not line.strip(): continue
    n,rest=line.split(' ',1); s=[]
    for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+',rest):
        if t=='|': s.append(' | '); continue
        if t.startswith('{'): s.append(' '+t+' '); continue
        q=t.strip('[]'); v=key.get(q)
        s.append(('<'+q+'>') if v is None else (v if not t.startswith('[') else '('+v+')'))
    print(n+': '+''.join(s))
