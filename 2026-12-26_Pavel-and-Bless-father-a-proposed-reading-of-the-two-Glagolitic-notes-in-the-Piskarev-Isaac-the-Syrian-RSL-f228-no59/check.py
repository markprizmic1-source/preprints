"""Tests of the reading. Needs: pip install wordfreq (3.1.1 used).
Signs, after Speransky 1929 figs 31-32: f.487r = S1 + X E L Y ; f.453r = B L X I (raised C) | w T Q E. X, E, L recur in both."""
import re
from wordfreq import top_n_list
W=set(w for w in top_n_list('ru',300000) if re.fullmatch('[а-яё]+',w))
print('Russian word forms:',len(W))
for s1 in 'пн':
    for x in 'бвгджзклмнпрстфхцчшщ':
        h=[s1+'а'+x+'ел'+e for e in ('','ь','а') if s1+'а'+x+'ел'+e in W]
        if h: print(f'first sign {s1}, third sign {x}:',', '.join(h))
for n,f in {'бл(с)ви':'блви','блг(с)в':'блгв'}.items(): print(f'{n}: third sign {f[2]}, fourth {f[3]}; f.487r would read па{f[2]}ел')
S487=dict(zip('123456',['form','form','recurs','form','form','word']))
S453=[('Б','form'),('Л','form'),('В','recurs'),('И','form'),('С raised','word'),('Ѡ','form'),('Т','word'),('Ч','word'),('Е','form')]
a=list(S487.values())+[k for _,k in S453]
print('signs',len(a),'; by letter form',a.count('form'),'; by recurrence',a.count('recurs'),'; by the expected word only',a.count('word'))
