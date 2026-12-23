#!/usr/bin/env python3
"""Decode the upper slip of DECODE record 5531 with the key of Albertoni 97, f. 179r.
usage: python3 decode_upper.py   (reads key_upper.tsv and signs_r5531_upper.txt in this folder)"""
import re
key={}
for ln in open('key_upper.tsv',encoding='utf-8'):
    if ln.startswith('# '): continue
    a=ln.rstrip('\n').split('\t'); key[a[0]]=a[1]
n=w=nul=0; words=0
for ln in open('signs_r5531_upper.txt',encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    lab,body=ln.rstrip('\n').split(' ',1); out=''
    for p in re.findall(r'\{[^}]*\}|<[^>]*>|~[^~]*~|\S+',body):
        if p[0]=='{': out+=' {'+p[1:-1]+'} '; words+=len(re.findall(r'\w+',p))
        elif p[0]=='<': out+='['+key[p[1:-1]]+']'
        elif p[0]=='~': out+=' (struck: '+key[p[1:-1]]+') '; w+=1
        else:
            v=key[p]
            if v=='-': nul+=1; continue
            if (len(v)>2 or v[0].isupper()) and p!="n*": out+=' '+v+' '; w+=1
            else: out+=v; n+=1
    print(lab,re.sub(' +',' ',out).strip())
print(n,'letter signs,',w,'code signs,',nul,'nulls,',words,'clear words')
