# Data for the two cipher lines of a news letter to the Grand Marshal of Lithuania, 21 February 1748 (DECODE R7466)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| transcription.txt | the two cipher lines, one label per sign (labels explained in its header) |
| key.tsv | sign, letter, and whether the pair is proved both ways |
| check.py | decodes the lines with the key and counts signs, mutual pairs and words |
| check_output.txt | its output |
| paper.md | the text of the paper |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 51 signs, 19 different, 14 signs in 7 mutual pairs, 10 cipher words, 2 cut by the hole.

The transcription was made from the images in the DECODE database by one reader, an AI assistant. There is no blind second transcription. The images are not included.
