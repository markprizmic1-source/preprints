#!/usr/bin/env python3
"""Decode the telegram with the key Z W U P and compare it with the reading."""
START = {1: "z", 27: "w", 53: "u", 79: "p"}   # first number of each row -> its letter
def dec(s):
    n = int(s) or 100
    b = max(k for k in START if k <= n)
    return chr(97 + (ord(START[b]) - 97 + n - b) % 26)
L = lambda f: [l.split() for l in open(f, encoding="utf8") if l.strip() and l[0] != "#"]
nums = [x for l in L("telegram.txt") for x in l]
words = [w for l in L("reading.txt") for w in l]
want = "".join(words)
assert len(nums) == len(want), (len(nums), len(want))
i = bad = exact = 0
for w in words:
    g = nums[i:i+len(w)]; i += len(w)
    got = "".join(map(dec, g))
    slips = [(a, dec(a), c) for a, c in zip(g, w) if dec(a) != c]
    bad += len(slips); exact += not slips
    print(f"{w:13} {got:13} {' '.join(g)}" + ("   slip: " + ", ".join(f"{a}={b} for {c}" for a, b, c in slips) if slips else ""))
print(f"numbers {len(nums)}, different {len(set(nums))}; as sent {len(nums)-bad} ({(len(nums)-bad)/len(nums):.1%}), slips {bad}")
print(f"words {len(words)}; exact as sent {exact} ({exact/len(words):.1%})")
row = {k: sum(k <= int(x) < k+26 for x in nums) for k in START}
print("numbers in each row:", row)
