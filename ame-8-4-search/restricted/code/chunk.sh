#!/bin/bash
# usage: chunk.sh MODE BUDGET
cd /home/claude/ame
(timeout $(( $2 + 40 )) python3 drive835.py 0 $2 $1 > dr0_$1.log 2>&1 &)
timeout $(( $2 + 40 )) python3 drive835.py 1 $2 $1 > dr1_$1.log 2>&1
sleep 45
echo "$1: p0=$(cat prog835_$1_0.txt) p1=$(cat prog835_$1_1.txt) / 1579"; cat SAT_FOUND.txt 2>/dev/null
