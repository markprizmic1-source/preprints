# Data for "Hidden ink under a cipher" (R2236, working paper v4, 1 January 2027)

The paper is `paper.md` (PDF: `Prizmic_2026_R2236_hidden_ink_working_note_v4.pdf`). Version 2 replaced the readings of version 1. Version 3 changes one transcription, `transcriptions/C3_scan085.txt` (weak words checked against the print), and adds `code/pale.py`. Texts A and B are as in version 2. Version 4 changes the paper only: it credits K. de Leeuw (1995) for the decoy numbers and ink, and corrects the note on Naber's volume III. No data file is changed.

Zenodo: [10.5281/zenodo.25890547](https://doi.org/10.5281/zenodo.25890547) (version 4), [10.5281/zenodo.25639136](https://doi.org/10.5281/zenodo.25639136) (version 3), [10.5281/zenodo.25638622](https://doi.org/10.5281/zenodo.25638622) (version 2), [10.5281/zenodo.25616403](https://doi.org/10.5281/zenodo.25616403) (version 1). The folders `version1/`, `version2/` and `version3/` in the GitHub copy keep what the later versions replaced.

## Files

- `transcriptions/`: the hidden French texts, line by line. `[..]` = one unread word; `?` after a word = doubtful; line numbers follow the leaf.
  - A = Résumé d'une Conversation (scans 264, 265, 272, 273); B = Considerations sur l'état actuel des affaires (269, 270, 271); C = the secret convention of 5 August 1796 (89, 90, 85).
  - `letter_1797-05-06_*`: the hidden text of the letter of 6 May 1797 (scans 306 and 307), read with Wilhelmina's clear copy known.
- `first_reading/`: the first reading of texts A and B, for comparison.
- `tests/`: five other pages in hidden ink (`reading_*`) and Wilhelmina's clear copies of the same passages (`copy_*`). Scan 261 was read strictly blind; section 4 of the paper gives the conditions for each page. The header lines are as written at the time. `version1_confirmed_words.tsv` is the word list of version 1.
- `check.py`, `check_output.txt`: recount of every figure in the paper that can be recounted from these files (`python3 check.py`).
- `treaty_check.py`: text C against the printed treaty. It needs the OCR text of De Clercq, vol. I (archive.org, item `recueil-des-traites-de-la-france`, file `bpt6k95781s`), given as its argument. Result: 464 of 535 words near the expected place, 62 to 80 near a wrong place.
- `code/`: the image cleaning, as it was run. Python 3 with numpy, OpenCV, Pillow and PyTorch; start the scripts from inside `code/`.

The transcriptions and the test readings were made by one reader, an AI assistant. They need a second reader.

## Images

No archive images and no trained network weights are included. The scans are public: Royal Collections image id = 177502 + scan number, at `https://cms.koninklijkeverzamelingen.nl/api/images/rendition/<id>/original/`. The scripts expect them beside `code/` as `img/<id>.jpg` (the pages read), `img/s<scan>.jpg` (test pages), `tr/<scan>.jpg` (legible pages for training), `bl/<scan>.jpg` (pages listed as blank), `nu/<scan>.jpg` (number pages), with an empty folder `out/`.

## Order of the scripts

1. `data.py` (flattening and masking), `thru.py` (removing ink that shows through).
2. `build2.py` (training set), `model.py`, `train.py` then `train2.py`: the first network, `f.pt`.
3. `synth.py` (test pages with the archive's own JPEG compression), `train4.py`: the second network, `j1.pt`.
4. `infer.py`, `final2.py`: cleaned pages; the second reading used the mean of the two networks.
5. `lines.py`, `mid.py`, `thirds.py`, `z3.py`: line views, with the raw scan beside the cleaned one.
6. `pale.py A B` (after step 4): removes from page A the pale ink of its other side B, for the four leaves written in hidden ink on both sides; writes `out/A_u.npy`. It did not make the faint lines readable.
7. `blindtest.py` (fading and cleaning a test page), `screen.py` (pages listed as blank, as scanned and mirrored).

## Licence and credit

Text, data and code: CC BY 4.0. The identification of R2236 with KHA A32-630, the page index and the finding that the pale writing is sympathetic ink are the CypherSolver project's (github.com/dbourdeau/cyphersolver).
