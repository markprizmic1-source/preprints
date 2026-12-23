#!/usr/bin/env python3
"""The number cipher of DECODE R2223: a Vigenère over 23 letters, keyed on the verse
"El secreto alma del estado".

  alphabet A B C D E F G H I K L M N O P Q R S T V X Y Z  (A = 0 ... Z = 22)
  key      ELSECRETOALMADELESTADO, repeated from its first letter
  number = ((plain + key) mod 23) + 1;   plain = (number - 1 - key) mod 23

usage:  python3 vig23.py            (deciphers numbers.tsv page by page)
"""
ALPH = "ABCDEFGHIKLMNOPQRSTVXYZ"
KEY = "ELSECRETOALMADELESTADO"
IDX = {c: i for i, c in enumerate(ALPH)}


def dec(nums, start=0):
    """Decipher numbers with the key starting at key position `start`."""
    return "".join(ALPH[(n - 1 - IDX[KEY[(start + j) % len(KEY)]]) % 23] for j, n in enumerate(nums))


def enc(text, start=0):
    """Encipher a text (letters of ALPH only) with the key starting at `start`."""
    return [((IDX[c] + IDX[KEY[(start + j) % len(KEY)]]) % 23) + 1 for j, c in enumerate(text)]


def load(path="numbers.tsv"):
    pages = {}
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        p, ln, nums = line.rstrip("\n").split("\t")
        pages.setdefault(int(p), []).extend(int(x) for x in nums.split())
    return pages


if __name__ == "__main__":
    for p, nums in sorted(load().items()):
        print("p. %d (%d numbers): %s" % (p, len(nums), dec(nums)))
