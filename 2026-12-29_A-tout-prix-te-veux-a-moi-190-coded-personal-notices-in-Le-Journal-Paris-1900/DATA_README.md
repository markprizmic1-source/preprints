# Data for "190 coded personal notices in Le Journal (Paris), 1900, that are not in earlier lists"

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), working paper v1, 29 December 2026. Licence CC BY 4.0.

| File | What it is |
|---|---|
| readings_1900.tsv | One row per coded notice found (196). Columns: no, date, ark (Gallica identifier), signature, image_transcription (from the Gallica page image), key, french (reading; square brackets = expansions; "…" = plain words left out, see the transcription), english, pct (share read, by sense), rating (1-10 scale of interest), status |
| check.py / check_output.txt | Recomputes the counts in the paper, applies each notice's key to its transcription and gives the word count. Run: python3 check.py |
| fr_vocab.txt | French words seen 40 or more times in 120 files of the newspaper text, used by check.py for plain words |
| NOTES_1900.md | Notes by month, with the CypherSolver notices of the same issues |
| tools/ | Code used to read PleIAs/French-PD-Newspapers by HTTP range requests (probe.py, win.py, win2.py, sn.c), find the column (colx.py, coded.py, cand2.py, cand_lib.py, filt*.py) and try keys (keys.py, invol.py) |

Page images: https://gallica.bnf.fr/ark:/12148/<ark> (no images are included here).

The transcriptions, readings and code were made with the help of an AI assistant (Claude, Anthropic), working under the author's direction. The author is responsible for the content.

The notices were written by private people more than a century ago. No attempt was made to identify them; names are given only as printed.
