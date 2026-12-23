#!/usr/bin/env python3
"""Recount every number given in the note on DECODE R2223.

usage:  python3 check.py        (run in this folder)
"""
from vig23 import ALPH, KEY, dec, enc, load

pages = load()
print("alphabet:", ALPH, len(ALPH), "letters")
print("key:", KEY, len(KEY), "letters")

# the slip's own worked examples
print("examples: column E, L =", enc("L", 0)[0], "; column L, A =", enc("A", 1)[0],
      "; SENOR from the start =", enc("SEN"))

# page 2: the example sentence
p2 = pages[2]
read2 = "LANEZESIDADOBLIGAAPEDIRIALPODEROSOADARMEMENTOMEI"
print("p. 2 numbers:", len(p2))
print("p. 2 deciphered:", dec(p2))
e2 = enc(read2)
diff2 = [(i + 1, read2[i], p2[i], e2[i]) for i in range(len(p2)) if p2[i] != e2[i]]
print("p. 2: %d of %d numbers fit %s" % (len(p2) - len(diff2), len(p2), read2))
for no, letter, written, wanted in diff2:
    print("   no. %d: letter %s, written %d, the rule gives %d (= %s)" % (no, letter, written, wanted, dec([written], no - 1)))

# page 1: the sentence under the heading
p1 = pages[1]
read1 = "LANEZESIDADMADREDELARVITRIOBVSCAENESTEELALIVIODELPODEROSO"
print("p. 1 numbers:", len(p1), " sentence letters:", len(read1))
e1 = enc(read1)
# the writer left out two numbers: after his no. 17 (the E of DEL) and after his no. 49 (the O of PODEROSO)
omitted = [17, 50]           # positions in the sentence, counted from 0
kept = [i for i in range(len(read1)) if i not in omitted]
diff1 = [(j + 1, read1[i], p1[j], e1[i]) for j, i in enumerate(kept) if p1[j] != e1[i]]
print("p. 1: %d of %d numbers fit, with %d numbers left out (%s)" % (
    len(p1) - len(diff1), len(p1), len(omitted), ", ".join("%s = %d" % (read1[i], e1[i]) for i in omitted)))
for no, letter, written, wanted in diff1:
    print("   no. %d: letter %s, written %d, the rule gives %d" % (no, letter, written, wanted))
# the same numbers deciphered as written, by stretch
print("p. 1 nos. 1-17 (key from E):", dec(p1[:17], 0))
print("p. 1 nos. 18-49 (key one letter on):", dec(p1[17:49], 18))
print("p. 1 nos. 50-55 (key two letters on):", dec(p1[49:], 51))
