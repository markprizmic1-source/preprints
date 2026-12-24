# Data for the shorthand notes on six postcards of the Monument à la République (DECODE R3477 to R3482)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| paper.md | source of the paper |
| readings.tsv | the readings group by group: card, DECODE record, line, group, outline as noted, reading, mark (S firm, C from the context, U not read, L longhand) |
| check.py | recounts every figure in the tables and checks that paper.md prints them |
| check_output.txt | its output |

To reproduce (Python 3, no other packages), in the folder of the files:

    python3 check.py

Expected, all six cards: 1,075 shorthand groups; firm 860, context 157, not read 58; read 1,017 (94.6%); longhand 43.

The script counts the marks. It cannot test whether a reading is right.

In the outlines a hyphen separates consonant signs and "+" marks a final hook. They are one reader's working notes, not a full description of the signs.

The readings were made from HCPortal's public scans by one reader, an AI assistant, in up to five passes. There is no blind second reading. The images are not included. The cards belong to Tobias Schrödel.
