# Data for "General Villaseñor, está Rosendo Márquez" (CEHM-Carso XXI.33.3538.1; CypherSolver catalogue 11452)

- `paper.md`: the paper source.
- `transcription.txt`: the 48 cipher groups with the clear words beside them.
- `key.tsv`: the table.
- `check.py`, `check_output.txt`: recount every number in section 6. Run `python3 -I check.py`.
- `solver.cpp`, `solver_output.txt`: the search of section 4 (runs 1-10 real text, 100 shuffled controls). Build `g++ -O3 -fopenmp solver.cpp -o solver`; run `./solver wordlist.txt 110 30 <seven groups joined by hyphens>`.
- `make_wordlist.py`: writes `wordlist.txt` from the Python package `wordfreq` (Spanish; accents removed; Zipf 2.5 and above). The list itself is not included.

No archive image is included. The transcription was made by one reader, an AI assistant (Claude), with every group re-read on the scan; the search and the reading were made with the same assistant, and the work was directed by the author. Licence: CC BY 4.0.
