#!/bin/bash
# full-pipeline shuffled control at W=29: shuffle body groups, pmo beam 300k on all 29 patterns, best path -> cpolish
i=$1
python3 -c "
from prep4 import *
import random
op,b=load('tr/183.txt'); random.Random($i).shuffle(b); s=stream(b)[:668]
open('ctl/c$i.txt','w').write(s+'\n'+pairtab()+'\n')"
BEAM=300000 ./pmo ctl/c$i.txt 29 29 0 2>/dev/null | sort -k2 -nr | head -1 > ctl/p$i.txt
O=$(awk '{print $4}' ctl/p$i.txt); FX=$(python3 -c "o=list(map(int,'$O'.split(',')));print(0)")
python3 cpolish.py ctl/c$i.txt $O 0 2>/dev/null > ctl/r$i.txt
echo "$i $(cat ctl/r$i.txt)"
