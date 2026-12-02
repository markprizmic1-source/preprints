#!/bin/bash
# verify.sh POT "params" dir key scale
POT=$1; PAR=$2; DIR=$3; KEY=$4
for f in $(ls $DIR | grep -E '^[0-9]+$' | sort -n); do
  r=$(python3 -c "import json;print(json.load(open('../records.json'))['$KEY'].get('$f','nan'))")
  e=$(../src/bh $POT "$PAR" $f 1 0 1 0.3 $DIR/$f 0 /tmp/v.xyz | awk -F'E=' '{print $2}')
  python3 -c "
r=float('$r');e=float('$e')
if abs(r-e)>2e-5: print('MISMATCH $KEY N=$f rec',r,'mine',e)"
done
echo done $KEY
