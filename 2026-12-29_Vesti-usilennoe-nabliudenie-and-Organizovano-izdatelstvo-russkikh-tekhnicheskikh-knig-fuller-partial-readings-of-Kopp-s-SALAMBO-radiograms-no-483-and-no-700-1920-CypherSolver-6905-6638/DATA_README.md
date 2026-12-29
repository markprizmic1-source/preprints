# Data: CypherSolver catalogue 6905 and 6638 (CAW-WBH I.301.8.660, parts 7 and 5)

Zenodo record: https://doi.org/10.5281/zenodo.25743574

Licence: CC BY 4.0. Author: Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029).

| file | what it is |
|---|---|
| ct_483.txt, ct_700.txt | the cipher groups as transcribed by agp1p7 (CypherSolver targets/salambo1920no483, no700), unchanged |
| key_483.json, key_700.json | the 25-column orders, gap places, and (no. 700) the 14 letter changes with positions |
| alignment_483.py, alignment_700.py | the reading aligned letter by letter to the key's output |
| check.py | recounts every number in the paper; `python3 check.py /path/to/cyphersolver` also runs the 1000-random-order control with CypherSolver's general Russian text sample |
| check_output.txt | output of check.py (CypherSolver at commit 8ecac5c69, 29 December 2026) |
| paper.md | source of the paper |

The transcriptions are those of the CypherSolver contributor agp1p7 (MIT licence, CypherSolver). The keys were recovered by others, as the paper says. The readings were made by one reader, an AI assistant (Claude, Anthropic) working under the author's direction, and have not been checked by a second reader.
