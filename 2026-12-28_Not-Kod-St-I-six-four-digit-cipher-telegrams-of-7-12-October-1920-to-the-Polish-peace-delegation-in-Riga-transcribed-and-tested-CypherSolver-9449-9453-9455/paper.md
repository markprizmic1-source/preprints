---
title: "Kod St I with a second encipherment: six four-digit cipher telegrams of 7–12 October 1920 to the Polish peace delegation in Riga, transcribed and tested, with a correction (CAW-WBH I.301.8.640, part 2; old CypherSolver catalogue 9449–9453, 9455)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 2 (analysis)"
---

# Correction in version 2

**The title and the conclusion of version 1 were wrong.** Version 1 was called "Not Kod St I" and said that these sheets do not have the vocabulary of that code. George Lasry has solved and read all six, with eight more telegrams of the same kind, and the codebook is Kod St I (The WWI Cipher Repository, www.ww1ciphers.com, pages /m/1501 to /m/1505 and /m/1507; method on the page "Four-figure telegrams to the Polish peace delegation in Riga (1920)"; December 2026).

By his account the code groups were enciphered a second time. A key of four groups, used in turn, was added without carrying, and the figures were then replaced in a mixed order; key and order changed from day to day, and the opening *67xx* group stands outside the cipher. The tests in this paper tried only a change of the ten digits, so they could not find that.

His solution was checked here on one sheet, 9452, transcribed in version 1 without knowledge of his work. With his key and orders 225 of its 285 groups after the first have a value in the Kod St I table; 1,000 random digit orders give 47.0 on average and 87 at most. The text runs as Polish from the start ("… Naczdow … stanowisko pana generała wobec delegacji …"). The solution and the readings are his; the other five sheets were not checked.

The transcriptions and the test results below are unchanged. What they show is that the sheets are not Kod St I under a change of digits **alone**.

# Summary

Six outgoing cipher telegrams of the Polish General Staff to the Polish peace delegation in Riga, sent between 7 and 12 October 1920, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 2, PDF pages 123–127 and 129). They lie in the same file as the telegrams in the staff code *Kod St I*, and some were sent on the same days to the same addressee. They differ from those telegrams in three ways: they are written in four-figure groups, every one opens with a group beginning *67* (6725–6783), and they cannot be read with the Kod St I table directly. This note gives full transcriptions of the six sheets and the tests that show they are **not** Kod St I under a permutation of the ten digits, the model by which every other Kod St I sheet of the file is read (CypherSolver target `kodst1920`).

* None passes the target's acceptance rule. Searching all 3,628,800 digit orders gives margins of 0.4–7.2, and no score comes within 15 of the shuffled controls (the best is 2.3 above them). The sheets also fail with the first group kept or the first two to five groups dropped, in windows of 26 groups, and on every second or third group. A Kod St I sheet of the same file, used as a control, passes with a margin of 132.9.
* The two long sheets repeat groups more often than random four-digit groups would: 13 repeats against about 3.1 expected in 9449, and 11 against 1.9 in 9453. This pointed to a code that had not been fully hidden by its encipherment (version 1 wrongly concluded that it was not Kod St I's vocabulary).

No reading is claimed here; George Lasry has read all six. The note is published so that the sheets are on record as transcribed and tested, and so that no one repeats these tests. It also records a lead. A published history quotes deciphered dispatches to the delegation from an attachment in Piłsudski's Supreme Command papers; these could be compared with his readings.

**Status of version 1.** As far as checked then, no reading or analysis of these sheets had been published. The checks were made on 28 December 2026 and covered CypherSolver's files to commit 2dcc8105, a GitHub-wide code search for the opening groups, and Zenodo. CypherSolver lists them as open, with "no interlinear decipherment or associated reading identified" (`research/sweep_2026-12-13_octoberpeace/README.md`). It machine-fitted six other sheets of this family on its audit OCR, with margins below 7 (`fits.tsv`).

# The sheets

| Cat. | Dispatch | Register | Signed | Date | To | PDF p. | Groups | First group |
|---|---|---|---|---|---|---:|---:|---|
| 9449 | 45994 | 45853/II | Rozwadowski | 7 Oct | Gen. Kuliński | 123 | 250 | 6755 |
| 9450 | 46901 | 46901/II | Sapieha, Rozwadowski | 7 Oct | Gen. Kuliński and Dąbski | 124 | 32 | 6728 |
| 9451 | 45984 | 45489/II | Rozwadowski | 7 Oct | Gen. Kuliński | 125 | 102 | 6725 |
| 9452 | 46764 | 45850/II | Starżewski | 9 Oct | Gen. Kuliński | 126 | 286 | 6739 |
| 9453 | 46795 | 45886/II | Starżewski | 11 Oct | Gen. Kuliński | 127 | 194 | 6783 |
| 9455 | 47711 | 45888/II | Rozwadowski | 12 Oct | Gen. Kuliński | 129 | 33 | 6738 |

The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. Each sheet was read from contrast-enhanced crops of the WBH scan and checked group by group against an independent machine reading (tesseract); every disagreement was settled on the image. On 9453 one group is struck out after *8179* and is left out. The group counts agree with the counts written on the sheets where there are any (9451 "101", 9452 "286", 9455 "32", each without the first group).

Two facts set these sheets apart within the file. First, the same office sent Kod St I telegrams to the same delegation on the same days: 45518 of 1 October and 46733 of 12 October are five-figure Kod St I and read (author's paper "Militpologne", 10.5281/zenodo.25731557). So the second system was chosen for particular messages, not forced by date or route. Second, 9450 is signed by the Foreign Minister, Prince Sapieha, with Rozwadowski, and is addressed to the head of the delegation, Jan Dąbski, as well as to Kuliński. The sheet at PDF 122 (dispatch 45537 of 3 October, first group 6744) belongs to the same family. It is not among these six, and CypherSolver holds it aside. In the author's parallel work, six further sheets of this file listed by CypherSolver also open with *67xx* groups and fail in the same way on its audit OCR. They are old catalogue 9307, 9308, 9310, 9311, 9323 and 9324, and this result is not yet published.

# Tests

All tests use the CypherSolver target's own `fit.py` and its frequency table of code units from 299 Kod St I telegrams of the same file. They are run by `check67.py` and `check9453.py`, whose outputs are in the data.

1. **Full search.** Every one of the 10! digit orders is scored against the code's unit frequencies, on the groups after the first. The acceptance rule is at least 8 groups, a margin of at least 12 over the best order that differs on a used digit, and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. The search is repeated with the first group kept, and with two to five leading groups dropped, in case the indicator is longer.
2. **Parts.** Windows of 26 groups (step 13), for a key change in mid-text, and every second and every third group, for an interleaving.
3. **Repeats.** Groups minus distinct groups, against the number expected for random four-digit groups, n(n−1)/2 · 10⁻⁴.

| Sheet | Groups | Margin | Above best shuffle | Rule | Best margin, other starts | Best margin, 26-group windows | Every 2nd / 3rd | Repeats (random) |
|---|---:|---:|---:|---|---:|---:|---|---:|
| 9449 | 250 | 3.4 | −7.1 | fails | 7.1 | 4.8 | 10.7 / 8.3 | 13 (3.1) |
| 9450 | 32 | 1.1 | −6.7 | fails | 5.5 | – | 0.0 / 1.0 | 0 (0.0) |
| 9451 | 102 | 1.6 | −23.0 | fails | 4.6 | 9.9 | 6.4 / 1.2 | 1 (0.5) |
| 9452 | 286 | 0.8 | −19.8 | fails | 4.0 | 10.4 | 4.2 / 2.4 | 7 (4.0) |
| 9453 | 194 | 7.2 | 2.3 | fails | 12.2 | 5.4 | 1.1 / 2.2 | 11 (1.9) |
| 9455 | 33 | 0.4 | −8.4 | fails | 3.2 | – | 0.8 / 0.7 | 0 (0.0) |
| Control: 45945 (Kod St I) | 95 | 132.9 | 222.8 | passes | – | 33.3 | 71.7 / 39.1 | 3 (0.4) |

The control is 45945 (45460/II) of 5 October 1920, a four-figure Kod St I sheet of the same file (part 3, PDF 38). The author's paper on CypherSolver 9417 reads it with the order 7028316945 (10.5281/zenodo.25713849), and the full search here finds the same order.

The one margin over 12 is 9453 with its first group kept (12.2, order 0958412763). It is not a fit: its score lies 1.4 *below* the best shuffled control. Decoded with that order, it gives 41 units of grade A or B in the key, where 2,000 random orders give 26 on average and four of them give 41 or more. A real Kod St I text of that length gives about a hundred.

**What the tests show.** (Text of version 1; the "further step" it allows for is the right answer, see the correction above.) Under a digit permutation the Kod St I vocabulary would show at once in sheets this long, as it does in the 95-group control. Nor do the sheets read as Kod St I after a key change in mid-text or an interleaving, the two irregularities met elsewhere in this file. The excess of repeated groups in 9449 and 9453 points to a code whose groups recur: a different code book, or Kod St I with a further step (a fixed additive, or a transposition of the four places) that keeps repeats but moves the units. A free substitution of each of the four digit places was tried. On a test sheet scrambled that way, the search did not recover the known solution, so that test cannot decide either way and is not used here. Who used the second system, and for what, cannot be settled from the sheets. The Foreign Minister's signature on 9450 suggests that political messages to the delegation went in it.

# A lead: deciphered texts of the same weeks

Borzęcki's history of the Riga peace (*Pokój ryski 1921 roku*, PISM, Warsaw 2012, pp. 188 n. 74 and 209 nn. 43–44; English edition Yale 2008) cites several dispatches by number. Among them are Supreme Command dispatches to Kuliński of 25 and 29 September 1920, including 43100/II, and dispatch 45537/II, the 67xx-family sheet at PDF 122. For 45537/II it gives the substance: the Supreme Command warned that the Entente must be consulted. Borzęcki quotes these dispatches from a letter of Polakiewicz to Kuliński of 6 October 1920, kept as an attachment to file 5279/T1 in the Supreme Command papers (AGND). If that attachment, or the delegation's own files, holds the deciphered text of any of the six sheets above, it can be compared with George Lasry's readings, 45537/II first (/m/1500).

# Sources and credits

* George Lasry: solution of the second encipherment and readings of all fourteen telegrams of this kind, The WWI Cipher Repository, www.ww1ciphers.com (December 2026).
* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 2: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model, the unit frequency table and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* J. Borzęcki, *Pokój ryski 1921 roku i kształtowanie się międzywojennej Europy Wschodniej* (Warsaw: PISM, 2012), pp. 188 and 209.

# Data

The data files are `sheets.txt` (transcriptions of the six sheets and the control), `check67.py` (tests 1–3, about 12 minutes) and `check9453.py` (the 9453 check above), with their outputs `check67_output.txt` and `check9453_output.txt`. New in version 2: `check_9452_lasry.py` and its output, the check of George Lasry's solution on 9452.
