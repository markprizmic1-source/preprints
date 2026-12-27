# Data for: "Сопровождаю[щ…] врачом": a partial first decipherment of the Soviet SWET cipher radiogram no. 316, Moscow to Berlin, 7 July 1921 (CypherSolver catalogue 9157)

M. V. Prizmic, working paper v1, 27 December 2026. CC BY 4.0.

- key.json: order, length, framing and the placement of the lost groups.
- reading_literal.txt: the decoded text as it comes out (· = a letter pair with a lost digit).
- reading_restored.txt: the same with 17 restored pairs in capitals (not counted as read). The restorations were chosen by a language model and checked against a Russian dictionary (pymorphy3) by a second, independent reader, an AI assistant.
- check.py, check_output.txt: recount every number in the paper. Run: python3 -I check.py CYPHERSOLVER_CLONE ORANCHAK_misc-crypto-mysteries_CLONE.

Not included: the SWET table (CypherSolver targets/swet1921/key.tsv, MIT licence, used unchanged) and the transcription (D. Oranchak, swet_open/transcripts/9157.txt). No archive images.
