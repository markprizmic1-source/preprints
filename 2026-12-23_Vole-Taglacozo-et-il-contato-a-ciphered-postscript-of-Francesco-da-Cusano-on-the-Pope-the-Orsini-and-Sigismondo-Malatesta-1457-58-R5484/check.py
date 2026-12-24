import re,sys,collections
tot=unread=doubt=lost=0; words={'PER':'per','CHE':'che','QUA':'qua','QUE':'que','QUI':'qui','NON':'non','LA_SV':' la S.V. ','PAPA':' [Papa] ','REX_ARAGONUM':' [Re d\'Aragona] ','D_SIGISMONDUS':' [Sigismondo] ','RE_RENATO':' [Re Renato] ','NULL':'','NAME':' [name] ','VENETI':' [Veneti] '}
vals=collections.defaultdict(set)
for l in open(sys.argv[1], encoding='utf8'):
    if not l.startswith('L'): continue
    ln,body=l.rstrip('\n').split('\t'); out=''
    for it in body.split(' | '):
        if it.startswith('{'): out+=' '+it+' '; continue
        m=re.match(r'\[\.\.(\d+)\]',it)
        if m: n=int(m.group(1)); tot+=n; lost+=n; out+='[..]'; continue
        lab,val=it.rsplit('=',1); tot+=1
        d=val.endswith('?') and val!='?'
        v=val.rstrip('?') if val!='?' else '?'
        if v=='?' : unread+=1; out+='[?]'; continue
        if d: doubt+=1
        vals[lab].add(v); out+=words.get(v,v)
    print(ln,out)
print('signs',tot,'lost/hidden',lost,'not read',unread,'read',tot-lost-unread,'of which doubtful',doubt, 'read %', round(100*(tot-lost-unread)/tot,1))
print('labels with two values:',{k:v for k,v in vals.items() if len(v)>1})
