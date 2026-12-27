# Data for "132 coded personal notices in Le Journal (Paris), 1902, not in CypherSolver's list"

Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029), working paper v1, 27 December 2026. Licence CC BY 4.0.

| File | What it is |
|---|---|
| readings_1902.tsv | One row per candidate notice (144). Columns: no, date, gallica_id, image_transcription (from the Gallica page image), reading (capitals = words that were in cipher; square brackets = expansions), pct_read (first reading), verify_pct (blind second reading), final_pct (strict: the lower of the two), status, word_pct (share of words not marked doubtful by either reading), doubtful_words |
| candidates_1902.tsv | The 144 candidates as found in the OCR text, with issue id and position |
| check.py / check_output.txt | Recomputes the counts in the paper and tests each key on a sample. Run: python3 check.py |
| dsh.py | Shift back k letters in the 25-letter alphabet without W: echo text \| python3 dsh.py 1 |
| lxo.py | Undoes the L.X.O. word split |
| get.py, coded2.py | Extract Le Journal issues from PleIAs/French-PD-Newspapers and mark candidate lines in the "Petite correspondance" column |
| independent_check_blind.tsv, independent_check_compare.tsv | Blind second reading of 118 notices from the same crops, and its comparison with the first reading |

Page images: https://gallica.bnf.fr/ark:/12148/<gallica_id> (no images are included here).

The transcriptions, readings and code were made with the help of an AI assistant (Claude, Anthropic), working under the author's direction; the blind second reading was made by a separate instance that had not seen the first readings. The author is responsible for the content.

The notices were written by private people more than a century ago. No attempt was made to identify them; names are given only as printed.

## md5

    a9ce707b2001018853cf14e961c6c956  readings_1902.tsv
    f2b0c27a47005f1d981e60df318abc93  candidates_1902.tsv
    8676eba8d5a67de4f9c131b81150dd2f  check.py
    1b1a4b6e1af0970873a8377106bb553a  check_output.txt
    640fb8b4aad3ba2f0b57ae18e39cb865  dsh.py
    4612e098fffc84acecb5d186a2898f4e  lxo.py
    5a82aa273d777bdf32d41234d8ddad55  get.py
    17bfdaff8833d15cf40bb5e22847fc7c  coded2.py
    cc109e733d5b35c5e91e68092cf4c7ff  independent_check_blind.tsv
    3a4f0a50647effbbd0f751a02215452e  independent_check_compare.tsv
