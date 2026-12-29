#!/usr/bin/env python3
"""Recompute the counts quoted in the paper from readings_1902.tsv, and test the keys on sample notices."""
import csv, re, collections, sys
csv.field_size_limit(10**8)
R=list(csv.DictReader(open('readings_1902.tsv'),delimiter='\t'))
print('rows (candidate notices):',len(R))
st=collections.Counter(r['status'] for r in R); print('status:',dict(st))
coded=[r for r in R if r['status'] in('new reading','partial','not read','needs recrop')]
print('coded notices counted:',len(coded))
w=lambda r:int(r['word_pct'] or r['final_pct'])
print('word count >=90:',sum(w(r)>=90 for r in coded))
print('strict (final_pct) >=90:',sum(int(r['final_pct'])>=90 for r in coded))
print('below 90 (word count):',' '.join(r['no'] for r in coded if w(r)<90))
def fam(r):
    s=r['reading'].lower()
    if 'interleave' in s: return 'letter interleave'
    if 'mixed-alphabet' in s: return 'mixed alphabet'
    if 'digits for letters' in s: return 'figures for letters'
    if 'b.g.7' in s and 'published' in s: return 'B.G.7 (add 1, 3)'
    if 'english' in s: return 'English, words reversed'
    if 'nice key' in s or 'shift 2 back + reverse' in s or ('[nice' in s and 'shift 2' in s): return 'Nice (shift 2, word reversed)'
    if 'lxo' in s: return 'L.X.O. split'
    if 'whole notice written backwards' in s or 'whole text written backwards' in s: return 'whole notice reversed'
    if 'vowels as digits' in s or 'a e i o u = 1' in s: return 'vowels as figures'
    if 'b f j p v' in s or 'vowel key' in s: return 'vowels moved one on'
    if 'shift 1' in s and 'shift' in s: return 'shift 1'
    if 'shift' in s or 'caesar' in s: return 'other fixed shift'
    if 'reversed' in s or 'backwards' in s: return 'words reversed'
    if 'vowel-less' in s: return 'vowel-less shorthand + reversed words'
    return 'other / not read'
fc=collections.Counter(fam(r) for r in coded)
print('families:'); [print('  %-40s %d'%(k,v)) for k,v in fc.most_common()]
print('fixed shifts (shift 1 + other fixed shift + Nice):',fc['shift 1']+fc['other fixed shift']+fc['Nice (shift 2, word reversed)'])
# key tests
A='abcdefghijklmnopqrstuvxyz'
sh=lambda s,k:''.join(A[(A.index(c)-k)%25] if c in A else c for c in s)
print('shift 1   :',sh('vo cpo cbjtfs',1))
print('Nice      :',' '.join(sh(x,2)[::-1] for x in 'ukcppqftxqd ugndxgo'.split()))
def lxo(w): n=len(w);f=n//2;return w[n-f:][::-1]+w[:n-f]
print('L.X.O.    :',' '.join(lxo(x) for x in 'euroc seriab aismaj'.split()))
s='Aadiiumsdeoeejspfiedrnedstesetasenbtsarcieesisensrdamatétouoiri'
print('interleave:',s[0::3],'|',s[1::3],'|',s[2::3])
bg=lambda s:''.join(A[(A.index(c)+(1,3)[i%2])%25] for i,c in enumerate(c for c in s if c in A))
print('B.G.7     :',bg('clmkdjufsbqbmaugsblyqyelqq'))
K={'c':'n','d':'i','e':'o','f':'r','g':'p','h':'t','i':'a','k':'v','n':'d','o':'c','p':'l','q':'s','r':'e','v':'m','x':'j','y':'u','z':'q'}
print('mixed     :',''.join(K.get(c,c) for c in 'hrq nrfc vr vechf zyr hy cr v idv gpyq'))
F=dict(zip('0123456789','opratiques'))
print('figures   :',' '.join(''.join(F.get(c,c) for c in t) for t in 'd8v5n8 3ll795on9 n8 m8 l35998 l844289 1l79 10995bl8 139'.split()))
