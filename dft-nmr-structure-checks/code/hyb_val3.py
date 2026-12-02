import json, os, subprocess
J=json.load(open('job_val3.json'))
for lab in J['isomers']:
    n=len(json.load(open(f'runs/{J["name"]}/{lab}.json'))['confs'])
    for ci in range(min(n, 2)):
        if not os.path.exists(f'runs/{J["name"]}_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'):
            subprocess.run(['python3','hyb2.py',J['name'],lab,str(ci)])
