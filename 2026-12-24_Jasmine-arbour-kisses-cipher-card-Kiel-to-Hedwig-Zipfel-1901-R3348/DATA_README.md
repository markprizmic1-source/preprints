# Data for "Jasmine-arbour kisses" (DECODE R3348)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| key.tsv | the alphabet: arms and letters |
| transcription.txt | the 406 signs, each as the arms seen; the header explains the marks |
| check.py | computes the alphabet from its rule, turns the arms into letters and counts |
| check_output.txt | its output |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 406 signs, 2 doubtful, 94 groups, 18 single letters.

The transcription was made from HCPortal's scan (cryptogram 1185) by one reader, an AI assistant. There is no blind second transcription. The images are not included. The card belongs to Tobias Schrödel.
