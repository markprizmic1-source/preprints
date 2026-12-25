"""Text C against the printed convention (De Clercq, Recueil des traites de la France, I, pp. 281-283).
usage: treaty_check.py PRINT.txt   (PRINT.txt = OCR text of archive.org item recueil-des-traites-de-la-france, file bpt6k95781s)
A firm word of 4+ letters counts as found if a word at least 75% alike stands within 25 words of the expected place in the print.
The same test against the print shifted by 300 to 700 words (running round from the end to the start) gives the chance level."""
import re,sys,unicodedata,difflib,os
here=os.path.dirname(os.path.abspath(__file__))
t=open(sys.argv[1],encoding='utf8',errors='ignore').read()
i=[m.start() for m in re.finditer('La République Française et S. M. le Roi de Prusse anim',t)][0]; P=t[i:t.find('Fraitô do paix',i)]
def nz(s):
    s=re.sub(r'[-—]\??\s*\n\s*','',s); s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn').replace('&',' et '); return re.findall(r'[a-z]+',s)
p=nz(P); W=[]
for f in ('C1_scan089.txt','C2_scan090.txt','C3_scan085.txt'):
    s='\n'.join(re.sub(r'^\S+\s+','',l.rstrip()) for l in open(os.path.join(here,'transcriptions',f),encoding='utf8') if l.strip() and not l.startswith('#')); s=re.sub(r'-(\??)\n',r'\1',s)
    for w in s.split():
        if w.startswith('[..]'): continue
        for x in nz(w): W.append((x,'?' in w))
def run(shift):
    hit=n=0
    for k,(w,q) in enumerate(W):
        if q or len(w)<4: continue
        n+=1; c=int(k/len(W)*len(p))+shift; win=[p[(c+d)%len(p)] for d in range(-25,26)]
        hit+=any(difflib.SequenceMatcher(None,w,x).ratio()>=.75 for x in win)
    return hit,n
h,n=run(0); print('words in the print',len(p),'| firm words of 4+ letters',n,'| found near the expected place',h,'= %.0f%%'%(100*h/n))
print('chance:',[run(s)[0] for s in (300,400,500,600,700)])
