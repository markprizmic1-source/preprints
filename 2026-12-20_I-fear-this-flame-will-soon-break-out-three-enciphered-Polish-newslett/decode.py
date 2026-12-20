"""Decode transcription.txt with key.tsv. Usage: python3 decode.py"""
import csv, pathlib
here = pathlib.Path(__file__).parent
key = {r["code"]: r["value"] for r in csv.DictReader(open(here / "key.tsv", encoding="utf8"), delimiter="\t")}
total = 0
for line in open(here / "transcription.txt", encoding="utf8"):
    line = line.rstrip("\n")
    if line.startswith("##"):
        print(line)
    elif line and not line.startswith("#"):
        n, text = line.split("\t")
        total += sum(c in key for c in text)
        print(n, "".join(key.get(c, c) for c in text), sep="\t")
print("sign groups:", total)
