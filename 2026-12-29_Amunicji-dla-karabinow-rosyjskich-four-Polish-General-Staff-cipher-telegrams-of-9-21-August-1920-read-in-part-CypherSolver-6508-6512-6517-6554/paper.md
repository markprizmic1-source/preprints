---
title: '"Amunicji dla karabinów rosyjskich": four Polish General Staff cipher telegrams of 9 to 21 August 1920 to Budapest, Helsinki and Bucharest, read in part (Kod St I; CAW-WBH I.301.8.640)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 3"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Four short outgoing cipher telegrams of the Polish General Staff from the weeks around the Battle of Warsaw are read here **in part**, in the staff code *Kod St I*. The table of this code was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). They come from the same file, and the same weeks, as six telegrams read almost in full in a companion paper (10.5281/zenodo.25753027).

- **Ammunition** (6554, Bucharest, 21 August; 14 of 16 words). The attaché is to try to obtain 2 to 3 million rounds "for Russian rifles" and send them as soon as possible to a place that is not read.
- **A purchase in Helsinki** (6512, 10 August; 12 of 14 words). From the Naval Department of the War Ministry: if the legation's efforts over the percentage on the purchase have failed, 15 per cent is to be accepted in some way, most likely paid.
- **A family matter** (6508, Budapest, 9 August; 7 of 9 words). Somebody's wife is not to come to Warsaw, "but only to […]". The Soviet armies were then closing on the city.
- **A lieutenant** (6517, Budapest, 12 August; 7 of 10 words). An answer to letters of 17 July and 10 August; what is said of him, and the last two words, are not read.

Of 87 code units, **78 are read (89.7%)**: 63.2% from the published key's grade A/B values alone, 81.6% with values from other contributors and from earlier papers, and the rest with new values that rest on two or more telegrams. By words: 40 of 49 (81.6%). **None of the four reaches 90% of its words.** The missing words are named below with what is known of each, so that one more telegram with the same code unit can settle them.

**Change in version 3.** The note on priority is corrected. Version 2 said that George Lasry's lists do not date some of his readings; the dates are now given. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 29 December 2026 at 12:45 UTC. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of these telegrams. By the dates in his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`), his readings of all of them were published earlier: 6508, 6512, 6517, 6554 (28 December, 14:03 UTC). The first published readings of these are therefore his.

**Status.** These are not first decipherments: the code was broken by others. As far as checked, no reading of these four telegrams was found (CypherSolver at commit `b493608da0`, its issues and pull requests; six contributors' repositories; Zenodo; the AI Decipherment Register; GitHub-wide code search for the opening groups; web searches; 29 December 2026). CypherSolver lists them as open. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; *Bitwa warszawska 1920. Dokumenty operacyjne*; the Piłsudski Institute's fonds 701.

# The documents

| Cat. | Telegram | Sz. no. | Date (1920) | Military attaché in | PDF p. | Units read | Words read |
|----|------|-------|-----|---------|---|---------:|---------:|
| 6508 | 34460 | 34460/II | 9 Aug | Budapest | 5:108 | 10/12 (83.3%) | 7/9 (77.8%) |
| 6512 | 35251 | 35251/II | 10 Aug | Helsinki | 5:117 | 29/31 (93.5%) | 12/14 (85.7%) |
| 6517 | 34979 | 35334/II | 12 Aug | Budapest | 5:127 | 17/20 (85.0%) | 7/10 (70.0%) |
| 6554 | 36983 | 36678/II | 21 Aug | Bucharest | 6:29 | 22/24 (91.7%) | 14/16 (87.5%) |

"Cat." is the CypherSolver catalogue number; pages are PDF pages of file 640, parts 5 and 6. 6512 also bears the reference 104/M3/T of the Ministry's Naval Department.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). For every telegram all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded.

| Text | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 6508 | 1093456287 | 12 | 7.3 | 4.9 | 7 / 7 |
| 6512 | 1095342768 | 31 | 55.4 | 62.1 | 22 / 13 |
| 6517 | 4876521039 | 20 | 13.9 | 17.4 | 10 / 8 |
| 6554 | 6485273109 | 24 | 28.6 | 37.5 | 17 / 11 |

Three pass. **6508 fails the rule on both counts**: it has only 12 units, and one of the 2,000 random orders reached as many key units. Its order is accepted only because the single best-scoring order gives a connected Polish sentence, *Żona do Warszawy niech nie … tylko do …*; that is a weaker ground, and the reading of 6508 should be taken with that reserve. 6517 passes narrowly.

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new and rests on two or more telegrams (N). Conjectures (C) and open units (U) do not count. A word counts only if all of it is read. All groups were read twice from the scans, the second time blind.

# The open words

| Text | Unit | What is known |
|-----|-----|-----------------------------------------------|
| 6554 | 8977 | *jaknaj-[ ]*: "as […] as possible". Catalogue 6667 has "must be *jaknaj-[ ]* in Warsaw". The sense is plain; *rychlej* or *wcześniej* is likely, since *prędzej* and *szybciej* are spelled out elsewhere |
| 6554 | 0965 | A place. Telegram 1753a (23–25 August, to the Sixth Army at Lwów) has "the command in [ ]" twice. Not Stanisławów or Śniatyn, which have their own units, and hardly Halicz, which 1753a spells out, or Lwów |
| 6512 | 8578 | *z-[ ]-enia procentu*: lowering, reduction or waiver of the percentage |
| 6512 | 5853 | *za-[ ]-ić*: by the sense *zapłacić*, to pay. It stands in one place only, and *zatwierdzić*, to approve, is not excluded |
| 6508 | 4013 | A verb in *-a*, plural *-ają*: "Pavlenko and Bałachowicz [ ] to Warsaw" (6425), "Major Fauntleroy [ ] to Washington on leave" (6395). Comes, arrives or returns |
| 6508 | 8060 | Cut to four letters it is *dzie-* (*odej-dzie* 6402, *wyje-dzie*). *Dzieci* (children) and *Dziedzice* (the border station on the line from Vienna) were both tried; neither passes every place |
| 6517 | 6246 | An adjective in *-y* before *pracownik*. No other place |
| 6517 | 0311 | Also 6290, "Colonel Rybak gave [ ] to the notice of the commission" |
| 6517 | 7977 | Also 6439, "one should not [ ] contact with Ukrainian circles" |

# New values and corrections

- **3954 = list** (letter; also *listopada*, November, with the abbreviation point): 6517 *List z 17/7*; "*tekst list-u* do misji wojskowych" (9285); "*z list-y oficerów*" (6726); "17 i 18 *list.*" (9460); and *list dłużny*, a note of debt, in 36140a.
- **3110 = procent** and **2715 = zakup**. Two telegrams of 19 and 22 August to Helsinki (6551, 6555) belong to the same business; the second speaks of the purchase of two tugs.
- **8444 = dłu-** (long, debt), not *bli-* as in five earlier papers by the author: *dłu-ż-szy* (8974, 9461), *dłu-ż-szym* (9398), *w-z-dłu-ż* (47525), *list dłu-ż-ny* (36140a). *Bli-* gives no word in the last two. The other papers are being corrected.

`values.tsv` has the evidence for all values.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, values with evidence, texts, and `check.py`, which re-derives every order, runs the controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.

# Texts

Square brackets mark holes and supplied parts.

## 6508, 34460, Sz 34460/II, 9 Aug 1920, military attaché, Budapest, 640/5:108

*Polish.* Żona do Warszawy niech nie […], tylko do […]i.

*English.* [Your] wife should not [come] to Warsaw, but only to […].

*Note: too short to pass the statistical rule (see Method).*

## 6512, 35251, Sz 35251/II; War Ministry, Naval Dept 104/M3/T, 10 Aug 1920, military attaché, Helsinki (Kuliński), 640/5:117

*Polish.* Jeżeli starania poselstwa z[…]enia procentu zakupu nie odniosły skutku, to należy za[…]ić 15-go(!) procent.

*English.* If the legation's efforts for the [lowering or removal] of the percentage on the purchase have had no effect, then 15 per cent must be [paid].

## 6517, 34979, Sz 35334/II, 12 Aug 1920, military attaché, Budapest, 640/5:127

*Polish.* List z 17/7, 10/8. Wymieniony porucznik […]y pracownik. […] […]

*English.* Letter(s) of 17 July, 10 August. The lieutenant named is a […] worker. […]

## 6554, 36983, Sz 36678/II, 21 Aug 1920, military attaché, Bucharest, 640/6:29

*Polish.* Należy starać się uzyskać i jaknaj[…] przesłać do […] 2 - 3 miljonów amunicji dla karabinów rosyjskich.

*English.* Efforts must be made to obtain, and send as [soon] as possible to [a place], 2 to 3 million rounds of ammunition for Russian rifles.

