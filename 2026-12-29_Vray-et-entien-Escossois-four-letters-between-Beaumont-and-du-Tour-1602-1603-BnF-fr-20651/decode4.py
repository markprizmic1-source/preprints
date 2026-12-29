"""Decode the blind transcriptions B4_*.txt with the key only. Run in this folder."""
import re,unicodedata
V={'S/':'a','8/':'g','X\\':'a','ff-':'a','40':'b','m_':'b','f~':'b','ny':'c','ooo':'c','an':'d','g':'d','#p':'d','13':'e','17':'e','=':'e','///':'f','1c':'f','5L':'f','o':'g','16':'h','c(':'h','Y':'i','uq':'i','phi/':'i','tri':'l','oo-':'l','w_':'l','12':'m','xoo':'m','SS':'m','10':'n','r':'n','3':'n','HH':'o','th':'o','o+':'o','H2':'p','7':'p','o=':'p','4t':'q','6':'q','sq.':'q','o^+':'r','sq':'r','phi@':'r','mo':'s','n,':'s','a-':'s','m,':'s',':.':'t','oo':'t','sl':'t','X':'u','T':'u','+=':'u','p|':'x','-o':'y','q=':'y','14=':'z','3z':'z'}
C={'200':'je','201':'il','203':'luy','204':'les','205':'la','206':'le','208':'de','209':'du','210':'des','211':'que','212':'qui','213':"quil",'214':'quelque','216':'quel','217':'pour','218':'par','219':'plus','220':'comme','221':'ce','230':'vous','45':'anglois','55':'roy','59':'prince','100':'royaume','dd':'elizabeth','4X':'Jroydescosse','viij':'escosse','vij':'angleterre'}
C.update({'214':'quelque','215':'quoi','216':'quel','223':'celle','224':'ceux','227':'sil','229':'nostre','232':'avec','236':'occasion','240':'au','44':'escossois','46':'espagnols','56':'monsieur','60':'duc','62':'comte','66':'ambassadeur','77':'paix','99':'lettres','vj':'france','ix':'espagne','245':'<245>','246':'<246>','26':'<26>','iv':'<iv>','iiij':'<iv>','90':'agent'})
NEW={}
NEW.update({'{S-b}':'ff','{o-xx}':'g','{o-x}':'g','{f-}':'b','{#p1}':'d','{q-}':'y','{rev-c}':'h','{S-bm}':'escosse','{S-bn}':'<vj>','{np}':'espagne','{ex}':'espagne','{oo^+}':'ct','{C-r}':'x','{e3}':'z','{e3-}':'z','{e3-loop}':'z','{omega-loops}':'elizabeth','{p}':'x','{Y-below}':'i','{S/-}':'a','{c#}':'<plus>','{caret}':'l','{o+f}':'<b>','{8tri}':'<8>','{sq-sq}':'<sqsq>','{sq-stem}':'<sq>','{tb-loop}':'part','{7-blot}':'p','226':'si','231':'uostre','234':'beau','222':'ces','109':'je','105':'la','24':'au','5':'x','8':'','4':'q','77':'paix',
'{large z}':'','{fs}':'','{2p}':'','{phiphi}':'','{ct}':'','{double-x}':'','{E}':'','{8}':'','{EE}':'','{zigzag}':'','{er}':'','{zp}':'','{E6}':'','{2s}':'','{s s}':'roy','{Tr}':'royespagne','{Pr}':'prince','{1xo-bowl}':'espagne','{r-bowl}':'x','{ooo-oo}':'','{a}':'a','{phi-long}':'i','{c3}':'z','{p-curl}':'x','{11B}':'ff','{o-x}?':'g'})
NEW.update({'229':'sa','{f}':'b','{hb}':'ff','{o-feather}':'g','{d-hook}':'g','{hm}':'escosse','{hq}':'<all>','{3-loop}':'','{E}':'','{ir}':'','{xp}':'','{A-bar}':'<estatz>','{phi}':'','{7-tail}':'samaieste','{z-arc}':'x','{w-arc}':'<iv>','{backward-c}':'h','{8-open}':'','{d-long}':'','202':'de','903':'agent','{hb}?':'ff','62':'comte'})
C['229']='sa'
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('v','u').replace('j','i')
    return re.sub(r'[^a-z<>0-9?]','',s)
def dec(line):
    o=[]
    for t in re.findall(r'\{[^}]*\}\??|\S+',line):
        t=t.lstrip('^'); q=t if t.startswith('{') else (t.rstrip('?') or '?'); q=re.sub(r'\}\?$','}',q)
        if q in('[clear]','{struck}'):v='|'
        elif q in NEW:v=NEW[q]
        elif q in V:v=V[q]
        elif q in C:v=C[q]
        else:v='?'
        o.append((v,t))
    return o

for n in ('letter1','letters2_3','letter4'):
    print('#',n)
    for l in open(f'B4_{n}.txt',encoding='utf8'):
        m=re.match(r'(P\d\d) (\d+): ?(.*)',l.strip())
        if not m: continue
        s=''.join('' if (n=='letter4' and t=='p|') else a for a,t in dec(m[3]))
        if s.strip('|'): print(m[1],m[2],s)
