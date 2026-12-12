#!/usr/bin/env python3
# Decoder for DECODE R2181 / R2182 (Vienna, 1684). Hypothesis table, built by hand 11 Dec 2026.
# sign = letter + figure. letter -> consonant, figure -> vowel (2 = no vowel). " = two dots = vowel first.
import sys
ROW = {'c':'b','d':'c','e':'d','g':'f','h':'g','i':'h','k':'j','m':'l','n':'m','p':'n','q':'p','o':'qu','r':'q','s':'r','t':'s','u':'t','w':'v','y':'x','z':'y','a':'z'}
VOW = {'4':'a','5':'e','6':'i','7':'o','8':'u'}
# figure 2 = the letter alone: each letter is written as the next letter of the alphabet
BARE = {'b':'a','c':'b','d':'c','e':'d','f':'e','g':'f','h':'g','i':'h','k':'i','m':'l','n':'m','o':'n','p':'o','q':'p','r':'q','s':'r','t':'s','u':'t','w':'u','y':'x','z':'y','a':'z'}
SPECIAL = {'Z':'y','t9':',','u9':';','w9':'{w9}','x9':'{x9}','y9':'{y9}','d9':'ss?','b4':'lla','b5':'lle','b6':'lli','b7':'llo','b8':'llu','e9':'tt?','l4':'cha','l5':'che','l6':'chi','l7':'cho','l8':'chu','l2':'ch','b9':'ch?','k9':'{k9}','r4':'{r4}','r6':'ae','&c':'&c'}
def dec(tok):
    tok = tok.rstrip('?')
    if tok in SPECIAL: return SPECIAL[tok]
    if tok.startswith('('): return '(struck)'
    tok = tok.rstrip('?')
    base = tok.rstrip('\'"'); mark = tok[len(base):]
    if base in SPECIAL: return SPECIAL[base]
    if len(base)==2 and base[1]=='2' and base[0] in BARE:
        return BARE[base[0]]+("'" if mark else '')
    if len(base)==2 and base[0] in ROW and base[1] in VOW:
        c, v = ROW[base[0]], VOW[base[1]]
        if mark=='"': return v+c
        if mark=="'": return c+v+"'"
        return c+v
    return '{'+tok+'}'
unread=0; total=0
for fn in sys.argv[1:]:
    for line in open(fn,encoding='utf-8'):
        line=line.strip()
        if not line or line.startswith('#'): continue
        lab,*toks=line.split()
        out=[]
        for t in toks:
            total+=1; d=dec(t)
            if d.startswith('{'): unread+=1
            out.append(d)
        print(lab,' '.join(out))
print('tokens',total,'unread',unread)

