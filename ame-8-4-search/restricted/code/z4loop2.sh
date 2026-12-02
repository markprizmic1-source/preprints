#!/bin/bash
# usage: z4loop.sh START STEP ; processes indices START, START+STEP, ... ; records to z4res.txt
cd /home/claude/ame
i=$1
while [ $i -lt 1579 ]; do
  if ! grep -q "^$i " z4res.txt 2>/dev/null; then
    s=$(date +%s)
    r=$(timeout 120 python3 z4one.py $i plain)
    [ -z "$r" ] && r=$(timeout 120 python3 z4one.py $i core) && r="$r(core)"
    [ -z "$r" ] && r="TIMEOUT"
    echo "$i $r $(( $(date +%s)-s ))s" >> z4res.txt
  fi
  i=$(( i + $2 ))
done
