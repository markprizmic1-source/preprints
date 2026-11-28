# Tomokiyo 2018 Fig.4 "Cipher (1476-1479)" + letter signs as labelled in z24 transcription
syl={12:'cu',3:'ba',4:'be',5:'bi',6:'bo',7:'bu',8:'ca',9:'ce',10:'ci',11:'cu',13:'da',14:'de',15:'di',16:'do',17:'du',
18:'ga',19:'ge',20:'gi',21:'go',22:'gu',23:'fa',24:'fe',25:'fi',26:'fo',27:'fu',28:'la',29:'le',30:'li',31:'lo',32:'lu',
33:'na',34:'ne',35:'ni',36:'no',37:'nu',38:'ma',39:'me',40:'mi',41:'mo',42:'mu',43:'pa',44:'pe',45:'pi',46:'po',47:'pu',
48:'sa',49:'se',50:'si',51:'so',52:'su',53:'ra',54:'re',55:'ri',56:'ro',57:'ru',58:'ta',59:'te',60:'ti',61:'to',62:'tu',
63:'xa',64:'xe',65:'xi',66:'xo',67:'xu',68:'za',69:'ze',70:'zi',71:'zo',72:'zu',73:'ya',74:'ye',75:'yi',76:'yo',77:'yu'}
code={'82':'[Rey]','de':'[como]','do':'[por]','du':'[que]','fu':'[del]','gi':'[V.A.]','Q':'a','QQ':'aa','E':'n','Ec':'n','T':'s','Tc':'t','Te':'e','Ta':'e',
'D':'l','U':'u','UU':'u','Lc':'u','L':'u','GT':'r','GTc':'r','II':'co','I':'s','O':'y','F':'c','FF':'p','f':'o','SS':'c','S':'b','B':'f','H':'t','HH':'e','CT':'i','c':'i','Cc':'i','G':'q','K':'?','X':'?','V':'?','Qr':'§','N':'y','Oe':'?','a':'?','R':'t','P':'p'}
def dec(tokens):
    out=[]
    for t in tokens:
        if t.isdigit() and int(t) in syl: out.append(syl[int(t)])
        elif t in code: out.append(code[t])
        else: out.append('<'+t+'>')
    return ''.join(out)
if __name__=='__main__':
    import sys
    for l in open(sys.argv[1]):
        if l.startswith('L'):
            n,rest=l.split(':',1); print(n, dec(rest.split()))
