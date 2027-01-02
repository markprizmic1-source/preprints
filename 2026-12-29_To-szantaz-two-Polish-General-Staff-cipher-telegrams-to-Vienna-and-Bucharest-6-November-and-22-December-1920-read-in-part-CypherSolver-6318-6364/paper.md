---
title: '"To szantaż": two Polish General Staff cipher telegrams to Vienna and Bucharest, 6 November and 22 December 1920, read in part (Kod St I; CAW-WBH I.301.8.640; CypherSolver 6318, 6364)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 2"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Two short outgoing cipher telegrams of the Polish General Staff are read here in part, in the staff code *Kod St I*. The table of the code was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). The sheets are in file I.301.8.640, parts 1 and 2, of the Central Military Archive in Warsaw (CAW-WBH). The numbers are those of the CypherSolver catalogue.

- **6318** (6 November 1920, Vienna). Warsaw judges something that the Vienna post had sent in: "the Bolshevik committee in Galicia is a hoax. The material is worthless." Part of the reference number and three words before this sentence are not read.
- **6364** (22 December 1920, Bucharest). An answer to a message of the same day. The answer itself, one word, is not read. Something is payable in the first days of January.

Of 56 code units, **50 are read (89.3%)**: 71.4% from the published key's grade A/B values alone, 85.7% with values from other contributors and from earlier papers, and two more with new values. By words: 24 of 30 (80.0%); 6364 stands at 13 of 15 (86.7%), 6318 at 11 of 15 (73.3%). Square brackets mark the holes. A word with a hole is not counted as read.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`), his readings of the following went online on 28 December 2026 at 14:03 UTC, before they appeared here; **the first published readings are therefore his**: 6318: /m/1408; 6364: /m/1428. The source of each value used here is named in the values file.

**Status.** This is a partial reading, and not a first decipherment: the code was broken by others. As far as checked on 29 December 2026 (CypherSolver at commit `b493608da0`, its issues and pull requests; GitHub code search for the opening groups; five other solvers' repositories; Zenodo; the AI Decipherment Register; web searches), no reading of these two telegrams was found. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III; the Piłsudski Institute's fonds 701 for these two telegrams, and the files of the Vienna and Bucharest posts, where the messages they answer may be.

# The documents

| No. | Dispatch | Sz. no. | Date (1920) | To | Part: PDF p. | Units read | Words read |
|-----|---------|----------|--------|-----------|-------|-------:|-------:|
| 6318 | 50586 | 51283/II | 6 Nov | Vienna | 1:118 | 28/32 | 11/15 |
| 6364 | 58944 | 58947/II | 22 Dec | Bucharest | 2:17 | 22/24 | 13/15 |

The number in the column "Dispatch" is the one typed in the message; "Sz. no." is the register number of the Cipher Bureau.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). The first five-figure group is an indicator; the others are joined and cut again in fours. For each telegram all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded. Both telegrams pass.

| No. | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 6318 | 3718945062 | 32 | 46.9 | 54.4 | 24 / 14 |
| 6364 | 9248316750 | 25 | 36.1 | 44.1 | 16 / 9 |

A unit counts as read if its key value is grade A or B, if its value comes from other contributors or from the author's earlier papers, or if it is new and rests on two or more telegrams. In 6364 the digits exactly fill the last five-figure group and the last unit makes no sense: it is filler and is left out (`emendations.tsv`). All groups were read twice from the scans, the second time without sight of the first reading; the two readings of these sheets are the same. In each sheet one typed-over figure was settled by the sense (`transcriptions.txt`).

# Texts

Endings are given as sent; (x) is an ending that the code leaves out.

## 6318, 6 November 1920, Vienna

*Polish.* Na 4[…]/t. […] już […]. […]my, że komitet bolszewicki w Galicja - to szantaż. Materiał bezwartościowy.

*English.* On your 4[…]/t. […] already […]. We […] that the Bolshevik committee in Galicia is a hoax. The material is worthless.

*Szantaż* is spelled *sza-n-ta-ż*. Its usual meaning is "blackmail"; here, said of a committee whose material is worthless, it is taken as "a hoax, a fraud got up for money". *Galicja* is sent without its case ending.

## 6364, 22 December 1920, Bucharest

*Polish.* Na tam. nr 23[…] z dnia 22 grudnia. Odpowiedź […]na. Płatne w pierwszych dniach stycz(nia).

*English.* On your no. 23[…] of 22 December. The answer is […]. Payable in the first days of January.

# Notes

**The committee.** The Soviet revolutionary committee for Galicia at Tarnopol was dissolved in September 1920, when the Red Army withdrew (*Encyclopedia of Ukraine*, "Galician Revolutionary Committee"). The telegram is of November. Whether it means a report on remains of that body, on another group, or on an invention offered for sale in Vienna, the text does not say.

**The open units, and what is known of them.**

- 6318: 8582 is a figure or number (before "dywizje" in catalogue 6516, and in dispatch numbers in 6357, 9424 and 8986). 0311 is the object of "podał […] do wiadomości komisji" in 6290. 7494 and 6552 have no second place; 6552 ends in *-my*, "we".
- 6364: 7046 is a two-figure number. A number 2331 of the Bucharest post belongs to 8 December, so this one should be higher. 3926 is an adjective in *-na* that says what the answer is; *przychylna* ("favourable") would fit, but nothing proves it, and with an opposite word the sense would be reversed.

**New values.** 8128 *wartośc-*: *bez-wartośc-o-wy* here, "zbadać wartość wymienionego" in 6478, "żadnej wartości" in 9463. 9065 *płat-*: *płat-ne* here, *za-płat-y* in 6733.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, the filler unit, values with evidence, texts, and `check.py`, which re-derives both orders, runs both controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.
