# Data for three shorthand postcards to Marthe Poulain, 1910 (DECODE R3138, R3190, R3191)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| paper.md | source of the paper |
| R3138_reading.txt, R3190_reading.txt, R3191_reading.txt | the readings: line label, tab, then the shorthand groups separated by " \| " |
| signs.tsv | outlines compared with Zryd's manual of 1906, with the printed page |
| check.py | recounts every figure in the tables and checks that paper.md prints them and the readings |
| check_output.txt | its output |

Marks in the readings: a plain word is firm; {word} is doubtful; [..] is not read, with a note of the signs seen (one reader's working notes). H = greeting, C = close, P = postscript, 00 = heading.

To reproduce (Python 3, no other packages), in the folder of the files: `python3 check.py`

The script counts the marks. It cannot test whether a reading is right.

The readings were made from HCPortal's public scans by one reader, an AI assistant, in several passes. There is no blind second reading. The images are not included. The cards belong to Tobias Schrödel.
