#!/bin/bash
# blind refit from the bare majority stream: same fitter, same effort (4 restarts x 3,000,000), MU=0.002, offsets +-10
ORD0="5 22 1 12 14 6 8 4 7 15 19 3 13 18 24 9 16 0 23 20 2 11 21 17 10"
export MU=0.002
echo "real order: $(ORD="$ORD0" ./shiftfit stream.txt 4 3000000 1 | head -1)"
for s in 41 42 43 44 45; do echo "shuffled stream seed $s: $(ORD="$ORD0" ./shiftfit stream.txt 4 3000000 $s shuffle | head -1)"; done
for s in 1 2 3 4 5 6 7 8 9 10; do O=$(python3 -c "import random;r=random.Random($s);o=list(range(25));r.shuffle(o);print(' '.join(map(str,o)))"); echo "random order seed $s: $(ORD="$O" ./shiftfit stream.txt 4 3000000 $s | head -1)"; done
