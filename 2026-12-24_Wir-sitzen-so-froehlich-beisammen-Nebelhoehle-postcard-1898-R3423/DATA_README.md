# Data for "Wir sitzen so fröhlich beisammen" (DECODE R3423)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| key.tsv | the 26 signs: name, letter, description |
| transcription.txt | the 118 signs by name; the header explains the marks |
| check.py | turns the names into letters, counts, and sets the opening beside the song |
| check_output.txt | its output |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 118 signs, 114 read, 3 of them doubtful, 4 not read; 72 signs under the song text.

The transcription was made from the enlargement in K. Schmeh's article of 22 December 2018 and HCPortal's scan (cryptogram 1112) by one reader, an AI assistant. There is no blind second transcription. The images are not included. The card belongs to Tobias Schrödel.
