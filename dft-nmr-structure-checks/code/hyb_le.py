import json, os, subprocess
for lab in ['bicLE_A_4R_5R_10R','bicLE_B_4S_5R_10R']:
    n=len(json.load(open(f'runs/phaeoH_bicLE/{lab}.json'))['confs'])
    for ci in range(n):
        if not os.path.exists(f'runs/phaeoH_bicLE_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'):
            subprocess.run(['python3','hyb2.py','phaeoH_bicLE',lab,str(ci)])
