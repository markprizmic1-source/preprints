# Data for "A memory artist's alphabet on picture postcards" (DECODE 3121, 3469, 3470 = HCPortal 911, 1054, 1055)

Working paper v1, 22 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| R3121_transcription.txt, R3469_transcription.txt, R3470_transcription.txt | the three messages, one line per manuscript line; figures and letters as written; the header of each file explains the marks |
| R3121_reading.txt, R3469_reading.txt, R3470_reading.txt | the readings, line by line and word by word, with the writers' syllable hyphens and spellings |
| check.py | compares every figure and letter with the reading and the key, and counts them |
| check_output.txt | its output |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: R3469 144 figures, R3470 194 figures, no mismatch; R3121 49 figures, one mismatch (the first figure of "vergeben").

The transcriptions were made from the images on DECODE (de-crypt.org) by one reader, an AI assistant. There is no blind second transcription. The images are not in the public domain and are not included. The cards belong to Tobias Schrödel.
