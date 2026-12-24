# Data for "Meine liebe Dora" (DECODE R3109, R3345)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| key.tsv | the 26 signs: name, letter, description |
| transcription.txt | the 198 signs by name; the header explains the marks |
| check.py | turns the names into letters and counts |
| check_output.txt | its output |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 198 signs, 5 doubtful, 26 sign types, 41 words.

The transcription was made from HCPortal's scans (cryptograms 897 and 1181) by one reader, an AI assistant. There is no blind second transcription. The images are not included. The card belongs to Tobias Schrödel.
