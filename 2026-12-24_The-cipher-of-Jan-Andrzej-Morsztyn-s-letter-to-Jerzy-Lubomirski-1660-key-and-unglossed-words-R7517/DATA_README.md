# Data for the cipher of J. A. Morsztyn's letter to J. S. Lubomirski, after 20 July 1660 (DECODE R7517)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| transcription.txt | the seven cipher runs, each pair with its mark (" two dots, - bar, o ring), clear text in braces |
| gloss.txt | the glosses of the time, as far as they can be seen |
| key.py | the key as a table |
| words.tsv | the 52 cipher words: pairs, reading (? = name code not read), g = glossed at the time |
| decode.py, decode_output.txt | decodes the runs with the key |
| check.py, check_output.txt | checks the word list against the transcription and counts groups and words |
| paper.md | the text of the paper |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py
    python3 decode.py

Expected: 115 groups, 11 nulls, 15 name codes not read, 89 read; 52 words, 37 read (19 glossed, 18 not), 15 not read.

The transcription was made from the images in the DECODE database by one reader, an AI assistant. There is no blind second transcription. The images are not included.
