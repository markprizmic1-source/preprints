#!/bin/bash
cd /home/claude/ame
for i in $(seq $1 $2 1578); do
  grep -q "^$i " b1check_0.txt && continue; grep -q "^$i " b1check_1.txt && exit 0
  s=$(date +%s); r=$(timeout 180 python3 b1one.py $i); [ -z "$r" ] && r=TIMEOUT
  echo "$i $r $(( $(date +%s)-s ))s" >> b1check_0.txt
done
