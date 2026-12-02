import re, json, sys
def rows(f):
    h=open(f,errors='ignore').read()
    t=re.sub(r'<[^>]+>',' ',h); t=t.replace('&nbsp;',' '); t=re.sub(r'\s+',' ',t)
    return t
out={}
def simple(f,key):
    t=rows(f)
    d={}
    for m in re.finditer(r'(?<![\d.\-])(\d{1,4}) ((?:[A-Za-z]|\d|\s){1,12}?)(-\d+\.\d+)',t):
        d[int(m.group(1))]=float(m.group(3))
    out[key]=d
for f,k in [('Dzugutov_table.html','Dz'),('mDzugutov_table.html','mDz'),('Gupta_Zn_table.html','Zn'),('Gupta_Cd_table.html','Cd'),('Gupta_Pb_table.html','PbG'),('Gupta_Na_table.html','NaG'),('MM_Na_table.html','NaMM')]:
    simple(f,k)
t=rows('Zetterling_table.html')
z1={};z2={}
for m in re.finditer(r'(?<![\d.\-])(\d{1,3}) ((?:[A-Za-z]|\d|\s){1,10}?)(-\d+\.\d+) ((?:[A-Za-z]|\d|\s){1,10}?)(-\d+\.\d+)',t):
    z1[int(m.group(1))]=float(m.group(3)); z2[int(m.group(1))]=float(m.group(5))
out['Z1']=z1; out['Z2']=z2
for k,v in out.items(): print(k,len(v),min(v),max(v))
json.dump(out,open('../records.json','w'),indent=0)
