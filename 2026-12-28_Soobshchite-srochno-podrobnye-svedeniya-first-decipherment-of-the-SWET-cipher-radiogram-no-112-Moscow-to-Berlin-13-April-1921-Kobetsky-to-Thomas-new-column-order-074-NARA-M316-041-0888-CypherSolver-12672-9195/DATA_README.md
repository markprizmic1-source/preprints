# Data for: "Сообщите срочно подробные сведения": the first decipherment of the Soviet SWET cipher radiogram no. 112, Moscow to Berlin, 13 April 1921 (CypherSolver catalogue 12672 = 9195)

M. V. Prizmic, working paper v1, 28 December 2026. CC BY 4.0.

- transcription_A.txt: witness A, NARA RG 59 M316 roll 41 frame 0888, lower message (typed copy).
- transcription_P.txt: witness P, CAW-WBH I.301.8.660/3 PDF p. 125, lower block (pencil copy).
  Both were transcribed from the archives' page images by one reader, an AI assistant, and checked against the scans.
- collation.tsv: the 12 groups where the copies differ, with the reading taken and why.
- key.json: order 074, length, fill, framing.
- reading_literal.txt: the decoded text as it comes out.
- words.tsv: the word list with status (L literal).
- search_log.txt, solver/sa.c, solver/mk.py: the search that recovered order 074 (the annealer was written for the author's earlier SWET work).
- check.py, check_output.txt: recount every number in the paper. Run: python3 -I check.py CYPHERSOLVER_CLONE

Not included: the SWET table (CypherSolver targets/swet1921/key.tsv, MIT licence, used unchanged). No archive images.
