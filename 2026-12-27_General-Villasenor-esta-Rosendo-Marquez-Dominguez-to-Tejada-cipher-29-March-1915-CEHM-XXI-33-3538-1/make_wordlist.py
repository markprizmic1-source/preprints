from wordfreq import top_n_list,zipf_frequency
import unicodedata,re
def n(w):
    return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn')
D={}
for w in top_n_list('es',300000):
    k=n(w)
    if re.fullmatch('[a-z]{3,12}',k):
        z=zipf_frequency(w,'es'); D[k]=max(D.get(k,0),z)
open('wordlist.txt','w').write('\n'.join(f'{k} {v}' for k,v in D.items() if v>=2.5))
print(sum(v>=2.5 for v in D.values()))
