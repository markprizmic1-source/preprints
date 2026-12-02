import json, os, subprocess
J=json.load(open('job_sangA.json'))
for lab in J['isomers']:
    n=len(json.load(open(f'runs/sanguisorbaolA_validation/{lab}.json'))['confs'])
    for ci in range(n):
        if not os.path.exists(f'runs/sanguisorbaolA_validation_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'):
            subprocess.run(['python3','hyb2.py','sanguisorbaolA_validation',lab,str(ci)])
