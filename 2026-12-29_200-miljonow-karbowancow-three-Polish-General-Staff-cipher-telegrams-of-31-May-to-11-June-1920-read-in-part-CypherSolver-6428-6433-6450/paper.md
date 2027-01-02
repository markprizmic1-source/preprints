---
title: '"200 miljonów karbowańców": three Polish General Staff cipher telegrams of 31 May – 11 June 1920 to Bucharest, Constantinople and Paris, read in part (Kod St I; CAW-WBH I.301.8.640, part 3; CypherSolver 6428, 6433, 6450)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 2"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Three short outgoing cipher telegrams of the Polish General Staff, from the weeks after the capture of Kiev, are read here **in part**, in the staff code *Kod St I*. The table of this code was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). They come from the same file, and the same weeks, as eight telegrams read almost in full in a companion paper (10.5281/zenodo.25753473).

- **Money from Bucharest** (6428, 31 May; 20 of 23 words). The High Command permits an ensign to be authorised to carry 200 million *karbowańce* (karbovantsi, Ukrainian money) from Bucharest to a place that is not read.
- **A general's family** (6433, Constantinople, 7 June; 19 of 22 words). Something, most likely a search, can be ordered for the family of a General Jasnikov; something else, perhaps a pass or permit, cannot be granted.
- **A cheque** (6450, Paris, 11 June; 17 of 21 words). A cheque for £20.5.0 and some *komisje* (commissions) have been passed on, to be sent to the addressee.

Of 107 code units, **95 are read (88.8%)**: 53.3% from the published key's grade A/B values alone, 83.2% with values from the author's earlier papers, and the rest with six new values (3.7% supported by two or more telegrams or by an outside source, 1.9% fixed at one place). By words: 56 of 66 (84.8%). **None of the three reaches 90% of its words.** The open units are listed below with what is known of each, so that one more telegram can settle them.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`), his readings of the following went online on 28 December 2026 at 14:03 UTC, before they appeared here; **the first published readings are therefore his**: 6428: /m/1585; 6433: /m/1594; 6450: /m/1605. The source of each value used here is named in the values file.

**Status.** These are not first decipherments: the code was broken by others. As far as checked, no reading of these three telegrams was found (CypherSolver at commit `7b7478d52`, with every row of its audit table of this code, and its issues; five other public repositories of cipher solvers; Zenodo; the AI Decipherment Register; GitHub-wide code search for the opening groups and register numbers; web searches; 29 December 2026). CypherSolver lists them as open. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III.

# The documents

| Cat. | Tape no. | Sz. no. | Date (1920) | To | PDF p. | Units read | Words read |
|----|-----|--------|------|------------------|---|---------:|---------:|
| 6428 | 22082 | 22601/II | 31 May | Bucharest, military attaché | 97 | 32/35 (91.4%) | 20/23 (87.0%) |
| 6433 | 22387 | 22689/II | 7 June | Constantinople, military plenipotentiary | 108 | 35/38 (92.1%) | 19/22 (86.4%) |
| 6450 | 23682 | 23986/II | 11 June | Paris (signed Górski) | 126 | 28/34 (82.4%) | 17/21 (81.0%) |

"Cat." is the CypherSolver catalogue number; pages are PDF pages of file 640, part 3.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). For every telegram all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded.

| No. | Digit order | Units | Margin | Above null | Key units: real / best random | Rule |
|---|---|---:|---:|---:|---:|---|
| 6428 | 9540712683 | 35 | 49.5 | 64.9 | 15 / 13 | passes |
| 6433 | 4837165290 | 38 | 65.7 | 75.7 | 26 / 14 | passes |
| 6450 | 7398210564 | 34 | 60.3 | 53.9 | 17 / 12 | passes |

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from the author's earlier papers on this code (X); or if it is new here and rests on two or more telegrams or on an outside source (N), or on one place where the spelling leaves no reasonable choice (S). Open units (U) do not count. A word counts only if all of it is read. The groups were read from the scans twice, once by eye and once by machine, and every difference was looked at again.

**The word count of 6450 is soft.** Four open units stand together after *jak*. They are counted here as the end of one word and one more word. If each were a word of its own, and *jak* stood alone, the count would be 18 of 24 (75.0%). The unit count does not depend on this. On the sheet of 6433 the clerk pencilled "39–21", which fits our 39 groups with the indicator; his 21 words are one fewer than our 22.

# The open units

| Text | Unit | What is known |
|-----|-----|-----------------------------------------------|
| 6428 | 4121 | The day in May of the attaché's no. 1331. The unit is also in 6578 ("no. [ ]8/T") and in 9457, "Słuck was evacuated on [ ]/11", which points to 24, 25 or 26. The attaché's own numbers (1284 on 20 May, 1460 on 19 June) would rather give a slightly later day. Not settled |
| 6428 | 2480 | The start of the ensign's name, before *-enskiemu*. No other place |
| 6428 | 8388 | Where the money goes. No other place |
| 6433 | 4136 | *[ ]-ia rodziny*, plural: by the sense *poszukiwania*, searches. It rests on sense alone and is not counted. No other place |
| 6433 | 9232 | An adjective in *-ą* with *drogą*: diplomatic, private or the like. No other place |
| 6433 | 7586 | A feminine noun; *udzielona być nie może*. In 6393 it has a number of its own ("[ ] … no. N.C. 435"), so perhaps a pass or permit |
| 6450 | 5654 | A number, the end of "no. 11[ ]". Also in 6733 ("to telegram [ ]") and 6808 ("dispatch no. [ ] of 1 March") |
| 6450 | 4543 | Between the sum and *komisje*; "and" would fit. No other place |
| 6450 | 2375, 6139, 5598, 8870 | After *jak*, before *celem*, "for the purpose of". 6139 is also in 6295 ("the peace agreements [ ]*y* … result") and 5598 in 6725; neither gives a word |

# New values

- **8395 = 13.** With 31 after it, it gives the Bucharest attaché's number. Copies in the Piłsudski Institute's fonds 701 have his no. 1284 on 20 May and no. 1460 on 19 June 1920; between them, only 1331 fits. In another telegram of this code it stands in a March date beside "13/3" (9278).
- **4845 = żądania** (request, demand): "our new and final frontier [ ]" (44131), and two more places.
- **1295 = one**, not *ty* as in the published key: *zarządz-one*, *stwierdz-one-go* (44126), *ukończ-one* (6272), *przeprowadz-one* (9254).
- **0566 = chorąż-**, ensign: 6428, and "to a second lieutenant …, to [ ] Kadaski" (6389).
- **6770 = karb-** and **6389 = -ek** rest on one place each: *karb-owań-ców* after "200 million", and *cz-ek*, cheque, before a sum in pounds.

**Notes on the readings.** In 6428 *karbowańców* is spelled *karb-owan(e)-ców*. In 6450 the pound is sent as the unit *ł*, and the sum as *20.5.0*, taken here as 20 pounds 5 shillings. In 6433 the date is sent as "25-go 2.", taken here as 25 February; the reply went out in June, so the month figure may be a slip. General Jasnikov (*Jasnikow*) and the ensign are not identified. `values.tsv` has the evidence for all values.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed. The data file has the transcriptions, digit orders, values with evidence, texts, and `check.py`, which repeats every search, runs both controls and recounts the numbers here; `check_output.txt` is its output.

Józef Piłsudski Institute of America, New York, fonds 701 (Adiutantura Generalna Naczelnego Wodza), archiwa.pilsudski.org.

# Texts

Square brackets mark holes and supplied parts, which are not counted as read. Punctuation is partly added.

## 6428, Bucharest, military attaché, 31 May 1920

*Polish.* Na tamtejszy nr 1331 z […] maja. Naczdow zezwala na wydanie upoważnienia chorążemu […]enskiemu na przewiezienie 200 miljonów karbowańców z Bukareszt do […].

*English.* To your no. 1331 of […] May. The High Command permits an authorisation to be issued to Ensign […]enski to carry 200 million karbovantsi from Bucharest to […].

## 6433, Constantinople, military plenipotentiary, 7 June 1920

*Polish.* Na tamtejszy nr żądania 8 z 25-go 2. […]ia rodziny generała Jasnikowa mogą być zarządzone drogą […]ą. […] udzielona być nie może.

*English.* To your request no. 8 of 25 February. [Searches (?)] for the family of General Jasnikov can be ordered by […] means. [A pass or permit (?)] cannot be granted.

## 6450, Paris, 11 June 1920

*Polish.* Na tamt. nr 11[…] z 28 maja. Czek na ł 20.5.0 […] komisje zostały przekazane jak[…] […] celem skierowania do adresata.

*English.* To your no. 11[…] of 28 May. The cheque for £20.5.0 [and (?)] the commissions have been passed on as […], to be sent on to the addressee.

