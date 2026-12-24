# Data for "Wir sitzen so fröhlich beisammen" (DECODE R3423)

Working paper v2, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| key.tsv | the 26 signs: name, letter, description |
| transcription.txt | the 118 signs by name; the header explains the marks |
| check.py | turns the names into letters, counts, and sets the opening beside the song |
| check_output.txt | its output |
| transcription_v1.txt | the transcription of version 1, the one compared with the blind one |
| blind_final.txt, blind_pass1.txt, blind_pass2.txt | the blind transcription and its two passes (pass 2 was read from line 7 to line 1) |
| blind_inventory.tsv, blind_notes.md | its list of signs and its notes, unedited |
| compare.py, compare_output.txt | aligns transcription_v1.txt with the three blind files; its output |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py
    python3 compare.py transcription_v1.txt blind_final.txt

Expected: 118 signs, 114 read, 2 of them doubtful, 4 not read; 72 signs under the song text, 70 alike. Comparison: 118 aligned, 117 agree, 1 differs; of the 114 signs read, 113 agree.

The transcription was made from the enlargement in K. Schmeh's article of 22 December 2018 and HCPortal's scan (cryptogram 1112) by one reader, an AI assistant. The blind second transcription was made by a separate session of the same AI model, given only the address of the image and a protocol; it was told not to look at the first transcription, the key, the article or the project files, and reported that it did not. It is blind, but it is not a human reader and not a different model, so errors that both would make are not excluded. The differences were settled on the image by the first reader. The images are not included. The card belongs to Tobias Schrödel.
