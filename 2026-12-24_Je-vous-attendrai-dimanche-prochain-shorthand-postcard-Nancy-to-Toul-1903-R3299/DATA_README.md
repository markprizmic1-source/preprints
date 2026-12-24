# Data for the shorthand postcard from Nancy to Toul, 7 March 1903 (DECODE R3299)

Working paper v1, 24 December 2026, Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029). Licence of these files: CC BY 4.0.

| file | content |
|---|---|
| paper.md | source of the paper |
| R3299_reading.txt | the reading: line label, tab, then the shorthand groups separated by " \| " |
| signs.tsv | the signs used, with their values |
| check.py | recounts every figure in the table and checks that paper.md prints them and the reading |
| check_output.txt | its output |

Marks in the reading: a plain word is firm; {word} is doubtful; [..] is not read, with a note of the signs seen.

To reproduce (Python 3, no other packages), in the folder of the files: `python3 check.py`

The script counts the marks. It cannot test whether a reading is right.

The reading was made from HCPortal's public scan by one reader, an AI assistant, in several passes. There is no blind second reading. The image is not included. The card belongs to Tobias Schrödel.
