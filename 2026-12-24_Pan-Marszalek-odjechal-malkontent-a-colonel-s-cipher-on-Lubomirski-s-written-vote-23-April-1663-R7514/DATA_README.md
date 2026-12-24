# Data for the cipher runs of a colonel Morsztyn's letter of 23 April 1663 (DECODE R7514)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| transcription_v3.txt | the three cipher runs, one label per sign shape (labels explained in its header) |
| key.tsv | sign, letter, the words that prove it |
| words.tsv | the 31 cipher words as enciphered, in modern spelling, with notes |
| check.py | decodes the runs with the key, checks them against the word list, counts signs and words |
| check_output.txt | its output |
| paper.md | the text of the paper |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 158 signs, 21 different signs, 31 cipher words, all read, 2 slips of the writer.

The transcription was made from the images in the DECODE database by one reader, an AI assistant. There is no blind second transcription. The images are not included.
