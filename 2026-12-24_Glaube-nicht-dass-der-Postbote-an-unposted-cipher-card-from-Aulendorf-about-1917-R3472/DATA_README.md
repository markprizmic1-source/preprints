# Data for the working paper on DECODE 3472 (HCPortal 1066), the Aulendorf cipher card

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| R3472_transcription.txt | the 17 lines, one label per sign, words separated by " / "; {..} = irregular sign; "=" = word runs on |
| key_R3472.tsv | label, value, description of the form |
| R3472_reading.txt | the reading, in the writer's spelling |
| check.py, check_output.txt | compares every sign with key and reading; counts; blind test |
| blind_test.tsv | 52 shuffled signs: label given without context, and sign in the transcription |
| corpus.py, solve.py, solve_output.txt | the search without the key (12 restarts) |
| signs_fig.py | draws the schematic chart of the signs |

`python3 check.py` reproduces check_output.txt. For the search, put German plain-text books in one folder and run `python3 corpus.py "folder/*.txt"`, then `python3 solve.py 12`. The books used are Project Gutenberg nos. 2229, 2407, 5323, 6079, 7205, 21000, 22367 and 34811; they are not included. solve.py uses the key only at the end, to count agreements.

The transcription, the readings and the scripts were made by one reader, an AI assistant (Claude). The scans are not included; see HCPortal cryptogram 1066. The card belongs to Tobias Schrödel.
