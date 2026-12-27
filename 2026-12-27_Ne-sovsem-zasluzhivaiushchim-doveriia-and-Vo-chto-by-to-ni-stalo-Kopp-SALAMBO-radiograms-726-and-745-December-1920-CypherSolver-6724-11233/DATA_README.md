# Data for: Viktor Kopp's SALAMBO cipher radiograms no. 726 (13 Dec 1920) and no. 745 (15 Dec 1920)
M. V. Prizmic, working paper v1, 27 December 2026. Licence CC BY 4.0 (files made for this paper).

Source: Central Military Archive, Warsaw (CAW-WBH), I.301.8.660 part 6, PDF pp. 41-43 (no. 726) and 55-56 (no. 745). No archive image is included.

| file | content |
|---|---|
| transcription_726_A.txt, transcription_745_A.txt | transcription A, one sheet line per line, as used (operator repeats removed; the groups settled on re-inspection are written as settled: psaiv, tdirc, qaqhs, qolde, qoqsr, eqomi) |
| transcription_726_B_blind.txt, transcription_745_B_blind.txt | transcription B, made blind from the same images, exactly as written by its reader |
| alignB_726.txt, alignB_745.txt | B aligned group for group with A (operator repeats removed, run-on groups split) |
| keys.json | width, column order, lost-group positions, letters settled on the sheet, credit for the orders |
| words_726_tokens.txt, words_745_tokens.txt | the reading as tokens; #n = n unread letters; x = name marker |
| decryption_726.txt, decryption_745.txt | decrypted text in grid order; [ab] = A and B disagree; ? = lost or unread |
| words_726.tsv, words_745.tsv | word tables (L as received, R corrected, U unread, M marker), written by check.py |
| check.py, check_output.txt | recounts every number in the paper; `python3 check.py /path/to/cyphersolver` |
| build_model.py | builds the 4-gram Russian model from a CypherSolver clone (Wikipedia corpus in targets/stomoniakov1921 and 1919-21 decryptions) |

Transcription A, the solve and the reading were made by Mark Vladimir Prizmic with Claude (Anthropic), an AI assistant; transcription B was made by a separate instance of the assistant that saw neither A nor any decryption. The key-90 order of no. 726 is Craig Vander Galien's (CypherSolver, MIT licence).
