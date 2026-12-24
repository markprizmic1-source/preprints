# Data for the cipher words of Kemény's letter of 11 June 1658 (DECODE R4933)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| words.tsv | the 92 cipher words: cipher, reading, grade (S sure, P probable, D doubtful) |
| check.py | counts words and letters by grade and decodes the words that are not sure |
| check_output.txt | its output |
| paper.md | the text of the paper |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected: 92 words: 82 S, 7 P, 3 D; 89 read (96.7%); 616 letters.

The transcription was made from the images in the DECODE database by one reader, an AI assistant. There is no blind second transcription. The images are not included.
