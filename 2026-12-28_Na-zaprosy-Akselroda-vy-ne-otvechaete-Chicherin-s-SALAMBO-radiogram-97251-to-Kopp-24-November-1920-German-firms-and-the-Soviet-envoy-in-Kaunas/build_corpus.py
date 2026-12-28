"""Rebuild corpus2.txt (the letter model's training text) from a clone of github.com/dbourdeau/cyphersolver.
Usage: python3 -I build_corpus.py /path/to/cyphersolver
Part 1: every Cyrillic run of 21+ characters in targets/**/*.md and *.txt, transliterated to the SALAMBO letter scheme
(ж j, х h, ц c, ч ch, ш sh, щ shch, ь q, ы y, й i, я ia, ю iu; no spaces; . and , become x).
Part 2: decryption.txt of the 1920 letter-radiogram targets (kopp1920*, salambo1920*, chicherin1920*, karakhan1920*,
moscow1920*, rossia1920*), letters only, repeated three times."""
import sys,glob,re,os
R=sys.argv[1]
txt=[]
for f in glob.glob(R+'/targets/**/*.md',recursive=True)+glob.glob(R+'/targets/**/*.txt',recursive=True):
    try: s=open(f,encoding='utf-8').read()
    except Exception: continue
    c=re.findall(r'[А-Яа-яЁё][А-Яа-яЁё ,.\-]{20,}',s)
    if c: txt.append(' '.join(c))
T={'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'j','з':'z','и':'i','й':'i','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'h','ц':'c','ч':'ch','ш':'sh','щ':'shch','ъ':'','ы':'y','ь':'q','э':'e','ю':'iu','я':'ia','.':'x',',':'x'}
cyr=re.sub('x+','x',''.join(T.get(ch,'') for ch in ' '.join(txt).lower()))
lat=''
D=sorted(d for p in ['kopp1920','salambo1920','chicherin1920','karakhan1920','moscow1920','rossia1920'] for d in glob.glob(R+'/targets/'+p+'*'))
for d in D:
        f=d+'/decryption.txt'
        if os.path.exists(f): lat+=re.sub('[^a-z]','',open(f,encoding='utf-8',errors='ignore').read().lower())
open('corpus2.txt','w').write(cyr+lat*3)
print('corpus2.txt', len(cyr), 'Cyrillic-derived +', len(lat), 'x3 Latin')
