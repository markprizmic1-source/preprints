# Applies the hand-found key to the transcription files of DECODE R2180 and prints the reading.
# Usage: python3 -I decode.py transcription_p1.txt [more files]
import sys, re
ROW = {'a':'b','b':'c','c':'d','d':'f','f':'g','g':'h','j':'j','k':'l','l':'m','m':'n','n':'p','p':'q','q':'r','r':'s','s':'t','t':'v','v':'z'}
VOW = {'1':'a','2':'e','3':'i','4':'o','5':'u'}
NUM = {'11':'a','12':'b','13':'c','14':'d','15':'e','16':'q','17':'r','18':'s',
       '21':'f','22':'g','23':'h','24':'i','25':'k','26':'t','27':'u','28':'x',
       '31':'l','32':'m','33':'n','34':'o','35':'p','36':'y','37':'z'}
SPECIAL = {'~':'s', 'h':'ch', 'n':'es', 'Iam':'{Iam}', 'Qm':'{Qm}', 'o6':'in', 'IMP':'{IMP}', 'ep':'{ep}', 'er':'{er}', '.':'.', ':':':', '|:':'|:', '==':'==', '=':'=', '&c':'&c', '⊥':'{⊥}'}
def dec(t):
    if t.endswith('*'): return '<'+t[:-1]+'>'      # marked with the double-crossed stroke: a real number
    if t.startswith('('): return '(struck)'                 # struck out
    if t in SPECIAL: return SPECIAL[t]
    if t in NUM: return NUM[t]
    if re.fullmatch(r'[a-z][1-5]', t) and t[0] in ROW:
        r = ROW[t[0]]
        return ('qu' if r == 'q' else r) + VOW[t[1]]
    return '[' + t + ']'
n = unk = 0
for f in sys.argv[1:]:
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.split()
        out = [dec(t) for t in p[1:]]
        n += len(out); unk += sum(1 for o in out if o.startswith('['))
        print(p[0], ' '.join(out))
print('tokens', n, 'unread', unk)

