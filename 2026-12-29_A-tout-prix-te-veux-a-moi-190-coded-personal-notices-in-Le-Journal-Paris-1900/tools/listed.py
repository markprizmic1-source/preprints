import sys;M=sys.argv[1]
import json,glob,csv,re
T={}
for f in glob.glob('out/*.jsonl'):
    for l in open(f):
        r=json.loads(l)
        if r['date'].startswith(M):T[r['id']]=r
A='/home/claude/dl/cs/research/audit_2026-12-13_french_shifts/'
for r in sorted(csv.DictReader(open(A+'review.tsv'),delimiter='\t'),key=lambda r:r['issue']):
    a=r['url'].split('/')[-1]
    if a in T:
        m=re.search(r'\[(\d+):(\d+)\]',r['source_slice']);print(r['original_id'],r['issue'],m[1],r['score'],r['sign'],r['offset'],'|',T[a]['text'][int(m[1]):int(m[2])].replace('\n',' / '))
