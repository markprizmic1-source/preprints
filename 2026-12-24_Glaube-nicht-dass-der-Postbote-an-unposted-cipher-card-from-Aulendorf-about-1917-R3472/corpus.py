import re,sys,glob
t=' '.join(open(f,encoding='utf8',errors='ignore').read() for f in sorted(glob.glob(sys.argv[1]))).lower()
t=t.replace('ß','ss')
t=re.sub(r'[^a-zäöü]+',' ',t)
t=t.replace('sch','S').replace('ch','C').replace('eu','E')
open('corpus_tok.txt','w',encoding='utf8').write(t)
print(len(t))
