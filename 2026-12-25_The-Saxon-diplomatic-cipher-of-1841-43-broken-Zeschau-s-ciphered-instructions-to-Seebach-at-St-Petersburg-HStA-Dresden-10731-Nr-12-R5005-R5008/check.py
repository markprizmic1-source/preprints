# Recount for the paper (Zeschau to Seebach, DECODE R5005-R5008). Run: python3 check.py
# Inputs: groups.json (the four letters cut into groups by Dudout's rule), key.tsv (group, value, grade).
import json,collections,re
G=json.load(open('groups.json'))
K={};GR={}
for l in open('key.tsv'):
    if l.startswith('#') or not l.strip(): continue
    g,v,gr=l.rstrip('\n').split('\t'); K[g]=v; GR[g]=gr
def canon(g):
    if len(g)==3: return g[0] in '2579' and g[2] in '13468'
    if len(g)==4: return g[:2]=='00' or (g[:2] in ('55','77') and g[3] in '13468')
    if len(g)==2: return g[0] in '01' or (g[0] in '3468' and g[1] in '13468')
    return False
print('key values',len(K),dict(collections.Counter(GR.values())))
T=collections.Counter()
for k in G:
    n=len(G[k]); c=collections.Counter(GR.get(g,'none') for g in G[k]); off=sum(not canon(g) for g in G[k])
    print(f"{k}: groups {n}, types {len(set(G[k]))}, off-form {off}; value graded A {c['A']}, B {c['B']}, C {c['C']}, none {c['none']}; A+B {c['A']+c['B']} of {n} = {(c['A']+c['B'])/n:.1%}")
    T.update(c); T['n']+=n
print(f"all: A {T['A']}, B {T['B']}, C {T['C']}, none {T['none']} of {T['n']}; A+B = {(T['A']+T['B'])/T['n']:.1%}")
alltok=[g for k in G for g in G[k]]
print('types in the four letters',len(set(alltok)),'; types with a value',len(set(alltok)&set(K)))
with open('decode.txt','w') as f:
    f.write('# Zeschau to Seebach: every group with its value. Unread groups are left as numbers. "·" = null, lower case = values, Capitals = code words.\n')
    for k in G:
        f.write(f'== {k} ({len(G[k])} groups)\n')
        for i in range(0,len(G[k]),20):
            f.write(f'{i:>4}: '+' '.join(('·' if K.get(x)=='-' else K.get(x,x)) for x in G[k][i:i+20])+'\n')
