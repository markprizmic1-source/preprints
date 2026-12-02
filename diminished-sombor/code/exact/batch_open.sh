#!/bin/bash
# open middle-range cases only; UB = M2*b if M2>0, fallback to annealer
for n in $1; do
  for r in $(seq 3 $(( (n-1)/2 ))); do
    for s in $(seq 1 $((n-1))); do
      if [ $(( (r*n+s) % 2 )) -ne 0 ]; then continue; fi
      m=$(( (r*n+s)/2 ))
      info=$(python3 -c "
import sys; sys.argv=['x']
exec(open('annotate.py').read().split('def M2')[0])
from math import sqrt
n,r,s=$n,$r,$s
p=predict(n,r,s)
M2=max(s*(r+2-s),(n-s)*(r+1-n+s))
if p: print('COVERED')
else: print(M2*g(r,r+1)+1e-12 if M2>0 else '')")
      if [ "$info" = "COVERED" ]; then continue; fi
      if grep -q "^n=$n m=$m .*min_eps" out_even.txt out_odd.txt 2>/dev/null; then continue; fi
      out=$(timeout 900 python3 exact.py $n $m $info 2>&1)
      if echo "$out" | grep -q "no graph"; then out=$(timeout 900 python3 exact.py $n $m 2>&1); fi
      [ -z "$out" ] && out="n=$n m=$m r=$r s=$s TIMEOUT"
      echo "$out" >> $2
    done
  done
done
