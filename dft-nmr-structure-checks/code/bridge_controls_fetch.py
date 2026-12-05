import json, urllib.request, urllib.parse, sys
names=["cytisine","N-methylcytisine","(-)-sparteine","lupanine","anagyrine","angustifoline","(+)-camphor","borneol","1,8-cineole","cocaine","atropine","scopolamine","morphine","codeine","strychnine","quinine","quinidine","anisatin","pseudoanisatin","ingenol","longifolene","cedrol","patchouli alcohol","alpha-pinene","huperzine A","epibatidine","adamantane","twistane","gelsemine","aconitine","paclitaxel","artemisinin","tetrodotoxin","euphococcinine","pelletierine","granatane","daphniphylline","ryanodine","bicyclo[2.2.2]octane","platensimycin"]
out=[]
for n in names:
    try:
        u="https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"+urllib.parse.quote(n)+"/property/IsomericSMILES,SMILES/JSON"
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'np-stereo-screen/0.1'}),timeout=30))
        p=r['PropertyTable']['Properties'][0]
        s=p.get('IsomericSMILES') or p.get('SMILES')
        out.append((n.replace(' ','_'),str(p['CID']),s))
    except Exception as e:
        print('fail',n,e,file=sys.stderr)
with open('controls_in.tsv','w') as f:
    for n,c,s in out: f.write(f"{n}|{c}\t{s}\n")
print(len(out))
