#!/bin/bash
for n in $1; do
  for r in $(seq $(( n/2 )) $((n-2))); do
    if [ $((2*r)) -lt $((n-1)) ]; then continue; fi
    for s in $(seq 1 $((n-1))); do
      if [ $(( (r*n+s) % 2 )) -ne 0 ]; then continue; fi
      m=$(( (r*n+s)/2 ))
      ub=$(python3 -c "
from math import sqrt
g=lambda a,b: sqrt(a*a+b*b)/(a+b)-1/sqrt(2)
n,r,s=$n,$r,$s
M2=max(s*(r+2-s),(n-s)*(r+1-n+s))
print(M2*g(r,r+1)+1e-12 if M2>0 else '')")
      timeout 900 python3 exact.py $n $m $ub >> $2 2>&1 || echo "n=$n m=$m r=$r s=$s TIMEOUT" >> $2
    done
  done
done
