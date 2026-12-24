# Data for the cipher passages of Zsigmond Rákóczi's letter of 9 October 1648 (DECODE R4941)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| runs.tsv | the twelve passages: number, cipher, reading |
| check.py | decodes the passages and counts the letters that agree with the reading (i = j) |
| check_output.txt | its output |
| paper.md | the text of the paper |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 485 cipher letters, 481 agree (99.2%).

The transcription was made from the images in the DECODE database by one reader, an AI assistant. There is no blind second transcription. The images are not included.
