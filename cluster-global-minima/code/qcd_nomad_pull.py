import json, sys, requests, time
el = sys.argv[1]
URL = 'https://nomad-lab.eu/prod/v1/api/v1/entries/archive/query'
out = []; after = None
while True:
    body = {"query": {"datasets.dataset_id": "vDrK65kaR1myz2YRXjyZ3A", "results.material.elements": [el], "results.material.n_elements": 1},
            "pagination": {"page_size": 25, **({"page_after_value": after} if after else {})},
            "required": {"metadata": {"mainfile": "*", "entry_id": "*"},
                         "run": {"calculation[-1]": {"energy": {"total": {"value": "*"}}}, "system[-1]": {"atoms": {"positions": "*", "labels": "*"}}}}}
    for att in range(5):
        try:
            r = requests.post(URL, json=body, timeout=180).json(); break
        except Exception:
            time.sleep(5)
    for e in r.get('data', []):
        a = e['archive']
        try:
            run = a['run'][0] if isinstance(a['run'], list) else a['run']
            E = run['calculation'][-1]['energy']['total']['value']
            pos = run['system'][-1]['atoms']['positions']
            out.append({'mainfile': a['metadata']['mainfile'], 'E_J': E, 'pos_m': pos})
        except Exception as ex:
            pass
    after = r['pagination'].get('next_page_after_value')
    print(len(out), file=sys.stderr)
    if not after: break
json.dump(out, open(f'{el}_qcd.json', 'w'))
