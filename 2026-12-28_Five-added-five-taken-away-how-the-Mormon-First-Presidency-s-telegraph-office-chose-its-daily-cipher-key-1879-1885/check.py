"""Key = day of month + 5 (days 1-15) or - 5 (days 16-31), as a number word.
Vigenere, A=0, plain = cipher - key. Compares each dated telegram with every number word 1-31."""
import csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
C='ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE THIRTEEN FOURTEEN FIFTEEN SIXTEEN SEVENTEEN EIGHTEEN NINETEEN TWENTY'.split()
O='FIRST SECOND THIRD FOURTH FIFTH SIXTH SEVENTH EIGHTH NINTH TENTH ELEVENTH TWELFTH THIRTEENTH FOURTEENTH FIFTEENTH SIXTEENTH SEVENTEENTH EIGHTEENTH NINETEENTH TWENTIETH'.split()
card={i+1:w for i,w in enumerate(C)}; ordn={i+1:w for i,w in enumerate(O)}
for i in range(1,10): card[20+i]='TWENTY'+C[i-1]; ordn[20+i]='TWENTY'+O[i-1]
card[30]='THIRTY'; ordn[30]='THIRTIETH'; card[31]='THIRTYONE'; ordn[31]='THIRTYFIRST'
def dec(c,k): return ''.join(A[(A.index(x)-A.index(k[i%len(k)]))%26] for i,x in enumerate(c))
def rule(d): return d+5 if d<=15 else d-5
ok=n=0; L=M=0
for r in csv.DictReader(open('telegrams.tsv'),delimiter='\t'):
    T=ordn if r['form']=='ordinal' else card
    day=int(r['date'][-2:]); p=r['plain']; c=r['cipher'][:len(p)]
    score={(f,v):sum(a==b for a,b in zip(dec(c,w),p)) for f,t in(('cardinal',card),('ordinal',ordn)) for v,w in t.items()}
    want=(r['form'],rule(day)); top=max(score.values()); best=[k for k,v in score.items() if v==top]
    hit=want in best; n+=1; ok+=hit; L+=score[want]; M+=min(len(c),len(p))
    print(r['date'],f"{r['sender']:17}",f"{T[rule(day)]:12}",f"{score[want]}/{min(len(c),len(p))}",dec(c,T[rule(day)]),'OK' if hit else 'MISS', '' if len(best)==1 else f'tie {[(card if f=="cardinal" else ordn)[v] for f,v in best]}')
print(f'{ok} of {n} dated telegrams: the rule word is the best (or tied best) of 62 number words; letters {L}/{M}')
