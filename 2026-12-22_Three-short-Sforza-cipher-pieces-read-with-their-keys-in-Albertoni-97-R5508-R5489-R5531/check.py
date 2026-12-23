#!/usr/bin/env python3
"""Recount the numbers given in the note for DECODE records 5508, 5489 and 5531 (upper slip).

usage:  python3 check.py        (run in this folder; each record is decoded in its own subfolder)
"""
import subprocess, re, collections

def run(folder, args):
    return subprocess.run(['python3'] + args, cwd=folder, capture_output=True, text=True, check=True).stdout

out = run('R5508', ['decode.py'])
assert out == open('R5508/R5508_decode.txt').read()
print('R5508:', out.strip().splitlines()[-2])
print('R5508:', out.strip().splitlines()[-1].split(' {')[0])

out = run('R5489', ['decode.py', 'key_f150v.tsv', 'R5489_transcription.tsv'])
assert out == open('R5489/R5489_decode.txt').read()
print('R5489:', out.strip().splitlines()[-2])
print('R5489:', out.strip().splitlines()[-1])

out = run('R5531', ['decode_upper.py'])
assert out == open('R5531/R5531_upper_decode.txt').read()
print('R5531 upper slip:', out.strip().splitlines()[-1])
types = collections.Counter()
for ln in open('R5531/signs_r5531_upper.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip():
        continue
    body = re.sub(r'\{[^}]*\}', ' ', ln.split(' ', 1)[1])
    for p in re.findall(r'<[^>]*>|~[^~]*~|\S+', body):
        types[p.strip('<>~')] += 1
print('R5531 upper slip:', len(types), 'sign types,', sum(types.values()), 'signs with the struck one and the lost one')
