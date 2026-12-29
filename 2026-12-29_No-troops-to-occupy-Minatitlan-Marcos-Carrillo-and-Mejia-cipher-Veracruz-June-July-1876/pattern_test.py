# Which Spanish forms fit the sixteen numbers of no. 4, letter for letter (same number = same letter, other number = other letter)?
# Word list: wordfreq (300,000 commonest Spanish forms) and the place names below. pip install wordfreq
from wordfreq import top_n_list
import unicodedata
C="71 94 48 27 29 34 62 96 33 29 59 96 59 95 29 33".split()
n=lambda w:''.join(c for c in unicodedata.normalize('NFD',w.lower()) if c.isascii() and c.isalpha())
PLACES="minatitlan tlacotalpan alvarado coatzacoalcos acayucan cosamaloapan jaltipan sotavento medellin tuxtepec tuxtla veracruz orizaba cordoba jalapa tampico tuxpan huatusco papantla misantla amatlan perote antonlizardo tlalixcoyan ulua oaxaca puebla campeche tabasco frontera carmen catemaco".split()
W={n(w) for w in top_n_list('es',300000)}|set(PLACES)
def fit(w,o):
    m={};r={}
    return all(m.setdefault(c,p)==p and r.setdefault(p,c)==c for c,p in zip(C[o:],w))
for L in range(8,17): print(L,'letters: forms',sum(len(w)==L for w in W),'| fit the end of the passage:',sorted(w for w in W if len(w)==L and fit(w,16-L)))
print('verbs in -ar, -er, -ir that fit before "minatitlan":',sorted(w for w in W if len(w)==6 and w[-2:] in('ar','er','ir') and fit(w+'minatitlan',0)))
