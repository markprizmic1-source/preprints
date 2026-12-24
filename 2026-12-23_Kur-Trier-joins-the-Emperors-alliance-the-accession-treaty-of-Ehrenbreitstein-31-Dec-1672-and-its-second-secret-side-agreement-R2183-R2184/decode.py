# Decoder for DECODE R2183 and R2184 (Vienna, HHStA, Staatskanzlei Interiora, Chiffrenschluessel Kt. 20 Fasc. 27, ff. 60-67).
# Key: the syllable cipher of R2180 (Prizmic 2026, doi 10.5281/zenodo.25113297) with the German additions found on 23 Dec 2026.
# Usage: python3 -I decode_r2183_r2184.py transcription.txt
# Prints the decoded sign stream (WORD SIGNS in capitals, <n> = a number marked as a real number, [x] = not read) and the counts.
import sys,re,collections
ROW={'a':'b','b':'c','c':'d','d':'f','f':'g','g':'h','h':'j','j':'k','k':'l','l':'m','m':'n','n':'p','p':'qu','q':'r','r':'s','s':'t','t':'v','u':'w','w':'z','W':'z'}
VOW={'1':'a','2':'e','3':'i','4':'o','5':'u'}
NUM={'11':'a','12':'b','13':'c','14':'d','15':'e','16':'q','17':'r','18':'s','21':'f','22':'g','23':'h','24':'i','25':'k','26':'t','27':'u','28':'w','31':'l','32':'m','33':'n','34':'o','35':'p','36':'x','37':'y','38':'z'}
LET={'~':'s','h':'ch','tt':'ss','n':'es','ob':'in','tz':'tz','qx':'d','T':'t'}
WORD={'oy':'und','ib':'Ihr','ot':'sein','oc':'May.','ub':'kayser','71':'Churfuerst','at':'Stadt','ell':'werd','oll':'woll','ut':'soll','eff':'unter','aa':'General','ag':'lass','42':'aber','43':'all','41':'als','ul':'nicht','rr':'hab','it':'welch','uk':'Niederland','ah':'mehr','45':'auf','46':'aus','44':'ander','69':'Chur','ex':'Trier','kk':'geschehen','as3':'zwischen','59':'Brandenburg','68':'Cron','er':'Spanien','uf':'land','eq':'heilig','iq':'roemisch','iff':'reich','ett':'wenig','ed':'Krieg','61':'Braunschweig','64':'Freiherr','ec':'koenig','F':'fuerst','VV':'fried','ux':'tractat','ak':'moeg','Lam':'{paragraph}'}
PUN={':':':','.':'.',',':',',';':';','=':'=','==':'=','|':'|','|:':'(',':|':')','{':''}
def dec(t):
    q=''
    while t and t[-1]=='?': t=t[:-1]; q='?'
    if t.startswith('(') or t.endswith(')'): return ('','','del')
    if t.endswith('*'): return (t[:-1],q,'num')
    if t in PUN: return (PUN[t],'','pun')
    if t in LET: return (LET[t],q,'let')
    if t in WORD: return (WORD[t],q,'word')
    if t in NUM: return (NUM[t],q,'let')
    m=re.fullmatch(r'([a-zW])([1-5])',t)
    if m and m.group(1) in ROW: return (ROW[m.group(1)]+VOW[m.group(2)],q,'syl')
    return ('['+t+']',q,'unk')
tot=collections.Counter(); c=None; rec=None
def report():
    if rec:
        n=sum(c.values())-c['pun']-c['del']-c['doubt']
        print('#',rec,'signs',n,'letters',c['let'],'syllables',c['syl'],'word signs',c['word'],'marked numbers',c['num'],'not read',c['unk'],'doubtful',c['doubt'], file=sys.stderr)
for f in sys.argv[1:]:
    for l in open(f,encoding='utf-8'):
        if l.startswith('# DECODE'):
            report(); rec=l.split()[2].rstrip(':'); c=collections.Counter(); print(l.rstrip()); continue
        if l.startswith('#') or not l.strip(): print(l.rstrip()); continue
        p=l.split(); out=[]
        for t in p[1:]:
            v,q,k=dec(t); c[k]+=1; c['doubt']+=(q=='?')
            if k=='del': continue
            out.append(('<'+v+'>' if k=='num' else v.upper() if k=='word' else v)+q)
        print(p[0],' '.join(out))
report()
