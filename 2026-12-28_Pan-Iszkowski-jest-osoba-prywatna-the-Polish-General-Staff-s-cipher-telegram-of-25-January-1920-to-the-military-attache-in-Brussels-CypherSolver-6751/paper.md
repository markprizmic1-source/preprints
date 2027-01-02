---
title: "\"Pan Iszkowski jest osobą prywatną\": the Polish General Staff's cipher telegram of 25 January 1920 to the military attaché in Brussels, a partial reading with a known key (CAW-WBH I.301.8.652/1, p. 115; CypherSolver catalogue 6751)"
author: "Mark Vladimir Prizmic"
date: "1 January 2027 · working paper, version 3"
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 25 January 1920 the Polish Supreme Command in Warsaw answered a message from its military attaché in Brussels with a short cipher telegram, Ew/1 no. 3173/II (Central Military Archive, Warsaw, CAW-WBH, I.301.8.652, part 1, PDF p. 115). CypherSolver lists it as catalogue 6751, with no reading.

Warsaw says that a Mr Iszkowski is a private person and has no connection with the attaché. The attaché is to keep strictly to a paper, probably a certificate, issued to Iszkowski under an earlier Warsaw number.

**Method.** The code is the four-figure staff code Kod St I. Its table was rebuilt by Craig Vander Galien and later contributors to CypherSolver; it is used here as published, with the additions of section 5. The ten figures are replaced by others on each sheet. The replacement was found by testing all 3,628,800 orders against the vocabulary of the code.

**Reading.** 28 words, counted by `check.py`:

| basis | words | running total |
|---|---|---|
| published key alone | 14 | 14 (50.0%) |
| values supported by other telegrams or by the context | 10 | 24 (85.7%) |
| conjecture | 3 | 27 (96.4%) |
| unread (the earlier file number) | 1 | |

**Priority.** I found no earlier reading before publishing (section 2; but see the note on priority). **This is a partial reading, and by the known dates the first published one. The code table is not mine.** Who Iszkowski was is not settled (section 6).

# 1. The copy

The sheet is the office copy, typed, and headed in French "Bruxelles. Attaché militaire polonais". It bears the dispatch number 003337. The clear heading reads "NaczDow. Ew/1 No. 3173/II z dnia 25 stycznia 1920". The indicator 3195 and 59 four-figure groups follow. Below are the lines for the cipher clerk and for the head of the Cipher Bureau (Szef Biura Szyfrowego), both signed, and the order to send by Hughes telegraph.

The telegraph strip is pasted across the foot of the same sheet. It carries the same dispatch number and date. It is blotted, and where its figures are clear they agree with the typed groups. The transcription follows the typed text. No image is reproduced here.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given. Texts, values and counts are unchanged.

**Changes in version 2.** A conjectured value is corrected: unit 7901 is 19, not 20. It does not change the text. The reading by George Lasry is credited.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 06:55 UTC. By the known dates it is the first published reading of this telegram. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has a reading of it. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his reading later: 28 December, 14:03 UTC.

# 2. Earlier work

- **The code.** Kod St I and its table are in CypherSolver, `targets/kodst1920` (Craig Vander Galien, pull request #1926, with later review), and a further 113 telegrams in `targets/kodst1920b`. All unit numbers below are the "frame" numbers of that table.
- **This telegram.** The CypherSolver catalogue (commit e129e0b, still the latest on 28 December 2026, 06:38 UTC) says that no exact reading was located. No target folder has the telegram, and no note in the key table cites its page.
- **Other searches,** 28 December 2026: CypherSolver issues and pull requests; D. Oranchak's misc-crypto-mysteries; NoAutopilot/cipher-lab; KubaFracek's lab; JOPPA5/hcsolve; computational-philology-cryptanalysis (OrjanLax345); y22t19053/verified-archival-ciphers-oeis-2026; aaymeloglu/unsolved-ciphers; the AI Decipherment Register (full JSON); Zenodo; web searches in Polish. Nothing turned up.
- **Drafts.** I.301.8.630, part 1 (Cipher Bureau drafts, January 1920) was paged in full. No draft of 3173/II is there.
- **Not searched.** The attaché's own files, printed collections of documents, and GitHub code search.
- **A companion paper** reads no. 1348/II of 22 January 1920 to Captain Myszkowski in Riga, from the same file and in the same code: doi:10.5281/zenodo.25707728.

# 3. Method and controls

The CypherSolver test scores every order of the ten figures by how well the groups then fall on units that are common in 299 telegrams of file I.301.8.640. This telegram is in file 652, so it had no part in those counts. The best order is 2138956074 (cipher figure 0 to 9 becomes 2, 1, 3, 8 …).

- Its score is 107.6. The next different order is 98.7 lower.
- Ten copies with the figures shuffled inside each group reach −44.2 at best, 151.8 lower. The project's rule asks for 12 and 15.

With this order, 42 of the 59 units (71.2%) have a value of grade A or B in the published table, 5 have one of grade C, and 12 have none. The unedited output is in `check_output.txt`. Each open unit was then looked up in the 325 decoded telegrams of the two CypherSolver folders.

# 4. Reading

> **Na tamt. nr** [9]. **Pan Iszkowski jest osobą prywatną, w żadnym stosunku do attaché nie stoi. Trzymać się ściśle** za[świadcz]enia **wydanego** [panu] **Iszkow**[skiemu] **pod tutejsz. nr Ew/1** <…>**/II.**

Bold: published key or supported values. Square brackets: conjecture. <…>: unread.

*English.* To your no. [9]. Mr Iszkowski is a private person and has no connection with the attaché. Keep strictly to the [certificate] issued to [Mr] Iszkowski under our no. Ew/1 …/II.

Words are counted as in the table `reading_6751.tsv`: *Na tamt. nr* is one unit and three words; the earlier file number is one word.

**What is firm.** The second sentence: the name is spelled *Is-z-kow-ski* with published values. Only *osob-* and *prywatn-* are supplied, and the last letter of *żadnym* has grade C. No. 6397 has the same phrase, *osoba prywatna*.

**What is less firm.** The last sentence, which rests on section 5.

# 5. Values supplied

| unit | value | evidence |
|---|---|---|
| 7877 | trzymać | 6400: "3 (trzy)", where the sign for four letters cuts it; 7009: "trzymać się rozkazu" |
| 9706 | prywatn- | 6397: "tylko jako osoba prywatna" |
| 9045 | osob- | stands before *prywatną*; the code has another unit for it (7865, in 6397) |
| 7035 | ściśl-, ścisł- | 6377: "podać ścisłe i wyczerpujące informacje" |
| 3957 | wyda- | 6750: "komisja … wydała opinję, iż" |
| 2551 | pod | a second place only in a machine-read row: "pod Warszaw(ą)" |
| 3442 | [świadcz-] | *za-* + seven letters + *-enia* |
| 6105 | [panu] | 6668: "wysłan- <6105> 12 września" |
| 8819 | [9] | occurs in 13 telegrams, nearly always as a figure in a number or date; 8 is also possible |

- **ściśle.** *Dokładnie* ("exactly") would give the same sense, but it has its own unit in the published table (4410).
- **wydanego.** The four letters taken from 3957 must go with *-ła* in 6750 and with *-nego* here. *Poda-* also does so, but one gives (*wydać*) an opinion and issues (*wydać*) a paper.
- **pod.** This is the weakest supported value. Without it the figure is 23 of 28 (82.1%).
- **zaświadczenia.** In a list of 453,320 Polish words only 15 have the shape *za* + seven letters + *enia*. Three make sense: *zaświadczenia* (certificate), *zawiadomienia* (notice), *zatwierdzenia* (approval). A certificate is what is issued to a private person, and *zawiadomi-* has its own unit (0383).
- **panu.** The place in 6668 excludes *o* ("about"). *Już* ("already") would also fit both places.
- **The ending** of the second *Iszkow-* is one unknown unit (2129), so its case is not proved.

# 6. Open points

- **The earlier file number.** Between *Ew/1* and */II* stand the units 3567, 7901, 1482 and 3149. 3567 has the published value *-go*, which is out of place here. 7901 is probably 19 (version 1: 20) and 3149 is 1. The certificate, or its register entry, would settle the number and the unit 3442.
- **Who is Iszkowski?** The telegram gives no first name and no rank. One man of that rare surname is well known in this setting: Gustaw Iszkowski (born 1878), an officer of the Austro-Hungarian General Staff. He had handled the contact between Austrian intelligence in Lwów and Piłsudski before the war, was attaché in The Hague in 1917–1918, stood on a War Ministry list of officers barred from the Polish army in 1919, and settled in the south of France in 1919 or 1920. A former attaché in the Low Countries might well need the remark that he is a private person. But I found no source that puts him in Brussels in January 1920, and he is offered only as a candidate.
- **The message from Brussels,** no. [9], is not known. Neither is the name of the attaché.

# 7. Credits and sources

- **Code table, vocabulary counts and test:** Craig Vander Galien and contributors, CypherSolver `targets/kodst1920`; the further telegrams in `targets/kodst1920b` were gathered by agp1p7. The machine-read rows are from the CypherSolver audit of 13 December 2026 (`research/audit_2026-12-13_kodst`).
- **Catalogue entry:** Dan Bourdeau and the CypherSolver project, <https://github.com/dbourdeau/cyphersolver>, <https://cyphersolver.com/solve/6751.html>.
- **The telegram:** Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne, Warsaw, I.301.8.652, part 1, PDF p. 115: <https://web.archive.org/web/20200703165229id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_1.pdf#page=115>.
- **Gustaw Iszkowski:** R. Świętek, *Lodowa ściana. Sekrety polityki Józefa Piłsudskiego 1904–1918* (Kraków 1998); family site <https://iszkowski.eu/bio-gustaw>.

# Data

The zip file deposited with this paper holds the transcription, the digit order, the word table, the supplied values with their evidence, and `check.py` with its output. `python3 check.py /path/to/cyphersolver` repeats the test, its controls, the decoding and every count of words and units.
