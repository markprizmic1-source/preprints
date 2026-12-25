# Data for the cipher passages of Pápai's letter to Rákóczi, 6 March 1710 (DECODE R731)

Working paper v2, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| key.tsv | the 23 signs: label, letter, description |
| transcription.tsv | the six passages in 16 pieces: signs by label (. = mark not counted), reading |
| check.py | decodes the text and counts the signs that agree with the reading (i = j, u = ü) |
| check_output.txt | its output |
| paper.md | the text of the paper |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 364 signs, 362 agree (99.5%), 23 sign types, 2 marks not counted.

The transcription was made from the images in the DECODE database by one reader, an AI assistant. There is no blind second transcription. The images are not included.
