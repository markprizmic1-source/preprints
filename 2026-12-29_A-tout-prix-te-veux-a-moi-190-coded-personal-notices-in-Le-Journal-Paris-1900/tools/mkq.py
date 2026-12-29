import sys,re,json,subprocess
out=[]
for m in sys.argv[1:]:
    txt=subprocess.run(['python3','filt2.py',f'd{m}.txt'],capture_output=True,text=True).stdout
    ark=d=None;cur=None
    for l in txt.split('\n'):
        if l.startswith('##'):
            if cur and cur['a']:out.append(cur)
            p=l.split();d,ark=p[1],p[2];cur=dict(d=d,ark=ark,a=[]);continue
        mm=re.match(r'(\d+) (\[[^\]]*\] )?(.*)',l)
        if not mm or not cur:continue
        if mm.group(2):continue
        segs=[s.strip() for s in mm.group(3).split(' | ')]
        core=segs[1:-1] if len(segs)>2 else segs
        if re.search(r'Ad\. sur|maison|MAISON|Superf|louée|avoué|notaire|Mise à prix|Rev\. |PARIS|Restaurant|Bénéf|Prix|fr\.|Concess|Tél\.|bould|Institut|BOURSE|SOCI',' '.join(core)):continue
        for s in core:
            s=re.sub(r"[^\w\s.,;:!?'éèàùâêîôûçÉ-]",' ',s).strip()
            if len(s)>12:cur['a'].append(s[:70])
        cur['a']=cur['a'][:7]
    if cur and cur['a']:out.append(cur)
print(json.dumps(out,ensure_ascii=False))
