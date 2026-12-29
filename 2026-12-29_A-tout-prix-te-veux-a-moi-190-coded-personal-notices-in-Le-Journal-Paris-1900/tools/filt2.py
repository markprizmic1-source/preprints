import sys,re
for l in open(sys.argv[1]):
    if l.startswith('##'):h=l;print(l[:28].strip());continue
    b=l.split(' ',1)[1].replace('----','')
    m=b.split(' | ');core=' '.join(m[1:-1]) or b
    let=len(re.findall(r'[^\W\d_]',core));sym=len(re.findall(r'[^\w\s]',core));dig=len(re.findall(r'\d',core));up=len(re.findall(r'[A-ZÀ-Þ]',core))
    if '[' in l[:9]or'['==b[0]:pass
    elif let<6 or dig>.25*let or up>.3*let or sym>.4*let:continue
    elif re.search(r'\bfr\b|frcs|francs|nets?\b.*\d{4}|not\.|Adj|p\. an|M\. à p|Téléph|chauss|usine|loyer|S.adr|hypoth|boulev|Théâtre|Obligat|pharm|consult|Maladies|MALADIES|garanti|Voyag|Bén\b|Béné|vendre\b.*\d|appart',core,re.I) and not re.search(r'[bcdfghjklmnpqrstvxz]{6}',core):continue
    if '[' not in l[:9] and not l.split(' ',1)[1].startswith('[') and re.search(r'Bén|Px |cpt|ench|M\. à|S.ad|r\. |Pari[sî]|boulev|pièces|<|>|\||\*|%|=|~|\\',core) and re.search(r'\d{2}',core): continue
    print(l.rstrip()[:1000])
