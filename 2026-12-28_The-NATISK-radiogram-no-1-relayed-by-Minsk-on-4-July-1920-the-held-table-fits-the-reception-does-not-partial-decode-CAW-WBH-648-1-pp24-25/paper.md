# The NATISK radiogram no. 1 relayed by Mińsk on 4 July 1920: the held table fits, the reception does not (CAW-WBH I.301.8.648/1, pp. 24–25; CypherSolver catalogue 7079). A partial decode, not a reading

Mark Vladimir Prizmic (markvprizmic@alumni.ucla.edu)

28 December 2026. Version 1.

## Summary

The Polish relay sheet I.652 and II.652 of 4 July 1920 (Central Military Archive, Warsaw, Military Historical Bureau, I.301.8.648, part 1, PDF pp. 24–25) preserves a Soviet field radiogram headed "nr 1 . 110 gr 0704 2057 = natism = 53265". It was relayed to Warsaw from General Szeptycki's front command at Mińsk; the operator, Radymski, noted that reception was doubtful because of strong atmospherics. The CypherSolver catalogue lists it as open (no. 7079).

The NATISK table reconstructed in CypherSolver (`targets/natisk1920`, from the Polish glosses on CAW I.301.8.670/2 pp. 72–74) fits the message at its own numbers (shift 0): 145 of 278 two-figure pairs have a value in the table, against 118 at the best other shift. The fit is far weaker than in the sister telegrams (90–97%), the opening strip of 76 pairs shows no preference for any shift, and the pair boundary moves inside runs where digits were lost. Read as received, the stream yields only scattered words: пять (twice), июля (in …ыр июля, presumably "[чет]ыре июля", the date of the message), мерами and семь, with fragments such as …рошу, …становле… and a surname ending …рупченко. That is 5 exact words of an estimated 48 (10%). The message is decoded in fragments; it is not read, and no claim to a decipherment is made.

## 1. The document

- CAW-WBH I.301.8.648/1, PDF p. 24 (sheet "I. 652") and p. 25 ("II. 652"): a Polish telegraph form with Hughes tape strips pasted on.
- Heading strip: "4 oue" ae "3 nr" = 11 nr 1 . 110 gr 0704 2057 = natism = 53265. "natism" is the operator's rendering of NATISK.
- Body: eleven strips of five-figure groups. Stops are sent in clear (typed *tooeka* for точка), with zero pads after some of them, as in the other NATISK telegrams; one strip has "opuszczono" (omitted) in Polish and a gap.
- Footer on p. 25: reception doubtful because of strong atmospherics; Polish no. 3, 4 July, 18:20; signed Radymski.
- Transcription: `transcription.txt` (one reading, from the archive's PDF at 2424 px; lost digits as typed dots are written ?).

## 2. Method

The table (30 cells, `natisk_table.json`) is CypherSolver's, used unchanged. Following the NATISK notes there, pair boundaries restart after a clear stop or a zero pad. For each of the 100 shifts the number of pairs with a table value was counted, taking the better of the two pair phases in each run (`check.py`). At shift 0 the stream was then decoded in both phases, and a simple path search was used to show where a lost or extra digit moves the pair boundary.

## 3. Results

- Shift scan: shift 0 gives 145 of 278 pairs a table value; the best other shift (41) gives 118. Runs 2, 3, 5 and 6 prefer shift 0 (43, 29, 20 and 15 pairs); run 1 (76 pairs) and the short run 4 do not.
- Exact words, read in one phase as received (`words.tsv`): пять (run 1), июля (run 2), мерами (run 3), семь and пять (run 5).
- Fragments counted as holes: …рошу (прошу, its first letter lost with a dropped digit), …ановле…, …индватри, …рупченко.
- Extent: 291 letter pairs, about 48 cipher words (pairs ÷ 6); 5 exact (10%).

## 4. Why it does not read further

In the sister telegrams about 90% of the pairs fall in the 30 known cells; here 61%. A ciphertext-only fit of the remaining cells over all ten NATISK telegrams (`extended_cells_analysis.tsv`; not used for the count) agrees with three of the six cells that ragEWHeG proposed for 6979 (CypherSolver issue #2170: 87 с, 72 и, 86 я) but leaves 7079 with many pairs in cells that the other telegrams hardly use. Together with the operator's note, this points to a badly received copy rather than a different table. A second reception of the same message, if one survives, would be needed for a reading.

## 5. Prior work

As of 28 December 2026, 05:44–05:47 UTC: CypherSolver (commit 1ff23cf57) lists 7079 as open, and its NATISK folder does not include it; no CypherSolver issue or pull request reads it; Zenodo and the AI Decipherment Register have nothing on it. Printed editions of Polish radio-intelligence readings of July 1920 were not searched page by page.

## 6. Credits

The NATISK table and the conventions for stops and pads: CypherSolver `targets/natisk1920` (contributors credited there, from the Polish glosses of 1920). The comparison cells for 6979: ragEWHeG (issue #2170). Catalogue entry: CypherSolver (D. Bourdeau and contributors). Scan: Wojskowe Biuro Historyczne, CAW-WBH.

## Files

`transcription.txt`, `natisk_table.json`, `words.tsv`, `check.py`, `check_output.txt`, `extended_cells_analysis.tsv`.
