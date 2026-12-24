# Data for the shorthand notes on five postcards of the Monument à la République (DECODE R3483 to R3487)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| paper.md | source of the paper |
| readings.txt | the readings unit by unit; the header explains the marks |
| check.py | recounts every figure in the tables |
| check_output.txt | its output |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected, all five cards: 711 shorthand units; firm 610, context 65, not read 36; read 675 (94.9%); longhand 75.

The script counts the marks. It cannot test whether a reading is right.

The readings were made from HCPortal's and DECODE's scans by one reader, an AI assistant, in three passes. There is no blind second reading. The images are not included. The cards belong to Tobias Schrödel.
