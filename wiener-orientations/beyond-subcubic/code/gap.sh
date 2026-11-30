#!/bin/bash
# gap.sh label gengflags n  -> prints summary; gap graphs to logs/gap_label_n.txt
lab=$1; fl=$2; n=$3
./geng $fl -q $n | ./minc | ./col3t | awk -v L=$lab -v N=$n -v F=logs/gap_${lab}_$n.txt '{t++; if($4<0) nc++; else if ($3<$4) {g++; d=$4-$3; if(d>mx) mx=d; print > F}} END {print L, "n="N, "total",t,"gap",g+0,"maxgap",mx+0,"non3col",nc+0}'
