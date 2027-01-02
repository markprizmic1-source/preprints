---
title: '"Akcja partyzantów w Witebszczyźnie i Smoleńszczyźnie": six Polish General Staff cipher telegrams of 4 to 28 August 1920 to Riga, Reval and Bucharest (Kod St I; CAW-WBH I.301.8.640)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 3"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Six outgoing cipher telegrams of the Polish General Staff from the weeks around the Battle of Warsaw are read here in the staff code *Kod St I*. The table of this code was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). Each is read to more than 90% of its words.

- **Partisans behind the Soviet front** (6503, Riga, 4 August; 6549, Reval, 18 August). The staff wants an action to be speeded up, promises money, and wants "Śmyrnow" (Smirnov) brought into the partisans' action; two weeks later it asks what stage "the partisans' action in the Vitebsk and Smolensk regions" has reached and refers Reval to Myszkowski, its officer in Riga.
- **Warsaw, 11 August** (6515, Bucharest). News of riots in Warsaw is "entirely false"; the legation is to deny it.
- **Polish officers handed over by the Lithuanians to the Bolsheviks** (6558, Riga, 26 August): more exact information is wanted.
- **The Śniatyn line** (6509, Bucharest, 10 August) is not threatened.
- **A correction to another cipher telegram** (6568, Riga, 28 August), which mends a text that could not be read at its beginning before (see below).

Of 201 code units, **196 are read (97.5%)**: 67.2% from the published key's grade A/B values alone, 90.0% with values from other contributors and from earlier papers, and the rest with new values (5.5% supported by two or more places or by outside proof, 2.0% fixed at one place by spelling). By words: 101 of 106 (95.3%).

**Change in version 3.** The note on priority is corrected. Version 2 said that George Lasry's lists do not date some of his readings; the dates are now given. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 29 December 2026 at 11:53 UTC. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of these telegrams. By the dates in his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`), his readings of the following were published earlier: 6503, 6509, 6515, 6558, 6568 (28 December, 14:03 UTC). The first published readings of these are therefore his. 6549 is probably his /m/1792, with the same date.

**Status.** These are not first decipherments: the code was broken by others. As far as checked, no reading of these six telegrams was found (CypherSolver at commit `b493608da0`, its issues and pull requests; six contributors' repositories; Zenodo; the AI Decipherment Register; GitHub-wide code search for the opening groups; web searches; 29 December 2026). CypherSolver lists them as open. This paper gives the texts. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II-III; *Bitwa warszawska 1920. Dokumenty operacyjne*; the Piłsudski Institute's fonds 701.

# The documents

| Cat. | Telegram | Sz. no. | Date (1920) | Military attaché in | PDF p. | Units read | Words read |
|----|------|-------|-----|---------|---|---------:|---------:|
| 6503 | 31800a | 33564/II | 4 Aug | Riga | 5:92 | 44/44 (100%) | 22/22 (100%) |
| 6509 | 34817 | 34465/II | 10 Aug | Bucharest | 5:113 | 14/15 (93.3%) | 11/12 (91.7%) |
| 6515 | 35232a | 35294/II | 11 Aug | Bucharest | 5:124 | 31/32 (96.9%) | 17/18 (94.4%) |
| 6549 | 36944 | 35397/II | 18 Aug | Reval | 6:7 | 45/47 (95.7%) | 20/22 (90.9%) |
| 6558 | 37290 | 38554/II | 26 Aug | Riga | 6:49 | 33/33 (100%) | 17/17 (100%) |
| 6568 | 38911 | 38911/II | 28 Aug | Riga | 6:87 | 29/30 (96.7%) | 14/15 (93.3%) |

"Cat." is the CypherSolver catalogue number; pages are PDF pages of file 640, parts 5 and 6. The catalogue gives 6549 as dispatch 35944; the smudged sheet reads better as 36944.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). Telegrams in groups of five figures are joined and cut again in fours. For every telegram all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded.

| Text | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 6503 | 0123456789 | 44 | 81.9 | 94.1 | 30 / 15 |
| 6509 | 3026718495 | 15 | 14.7 | 11.2 | 6 / 7 |
| 6515 | 6247398051 | 32 | 38.8 | 48.5 | 21 / 14 |
| 6549 | 3912476805 | 47 | 73.3 | 108.7 | 33 / 16 |
| 6558 | 6097834521 | 33 | 59.5 | 77.0 | 22 / 11 |
| 6568 | 3784926015 | 30 | 34.9 | 60.4 | 21 / 11 |

Five pass. **6509 is too short to pass the rule** (15 units: its margin is enough, but it stands only 11.2 above the null), and for it the random control is no proof either. Its order is accepted because the one order that scores best gives connected Polish of the right kind, with the names and dates of a real reply; this is a weaker ground.

**6503 went out in the bare code.** Its best order is 0123456789: the clerk sent the code groups without replacing the digits at all.

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new here and rests on two or more telegrams or on outside proof (N), or on one place where spelling leaves no choice (S). Conjectures (C) and open units (U) do not count. A word counts only if all of it is read. All groups were read twice from the scans, the second time blind, and compared with a machine reading. The second reading changed one group in 6558: it is overtyped, 4 with 1, and reads 00894, which gives the published value *przez*.

# The correction in 6568

6568 says that in telegram 38301 "the 15th group (55349)" is to be [left out], and that the rest goes normally. Telegram 38301, to Captain Bogusławski in Reval (640/6, p. 47; old catalogue number 9328), is a separate sheet. Its 14th and 15th groups are both 55349: the encipherer had typed one group twice. This proves the reading of 6568 from outside, and with it the value 7003 = 34.

It also mends 38301. With the doubled group in place, the digits before and after it cannot be cut into units at the same offset, and the beginning gave nonsense. Without it the whole text falls into place at offset 0: the frequency score rises from 170.0 to 239.5 and the units with a grade A/B key value from 93 of 141 to 103 of 140. It now opens: "Należy b. […] uwagę zwrócić obecnie na sytuację wewnętrzną w Rosji, […]jąc wywiad w tym kierunku […]": great attention must now be paid to the internal situation in Russia, and intelligence work directed there. The full text of 38301 is not part of this paper.

# New values and slips

- **1059 = 28.** A list of daily lines of 22 November 1920 (9460) runs 26, 27, [1059], 29, 30 November, 1 December; and catalogue 6689, dated 28 September, says "by courier on the [1059] of this month".
- **3866 = Witebsk, 9360 = Smoleńsk.** *Psków - Newel - [3866]*, *w rejonie Psków - [3866] - [9360]*; here cut by length signs to *Witebs-z-czyź-nie* and *Smoleńs-z-czy-ź-nie*.
- **9180 = al** (*al-jan-tów*, *lok-al-u*, *norm-al-nie*); **6804 = natomiast**; **4301 = wymaga**; **0621 = przyśpieszen-**; **2952 = zagroż-**.
- **6200 = należy**, not *ane* as in an earlier paper: four telegrams need it (*trzeba* would give the same sense, but has its own unit).

`values.tsv` has all of them with evidence. Two units are emended as clerk's slips (`emendations.tsv`): 0849 for 0894 in 6503 (*do akcji*, two figures the wrong way round), and in 6515 one figure of the fourth group (*roz-ruchach*). Without these, 6503 stands at 21 of 22 words and 6515 at 16 of 18 (88.9%). In 6515 the fourteenth group is overtyped, a 7 with a round figure; the 7 is the heavier and gives *patrjotyczne*, the 8 gives no sense. Three groups of 6515 are cut off at the binding; they are taken from a pencilled note on the sheet, which agrees with what is left of them.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, emendations, values with evidence, texts, and `check.py`, which re-derives every order, runs the controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.

# Texts

Square brackets mark holes and supplied parts; words marked (?) are conjectures. Neither is counted as read.

## 6503, 31800a, Sz 33564/II, 4 Aug 1920, military attaché, Riga (Kuliński), 640/5:92

*Polish.* Z dnia 28 lipca nr 1544. Naogół na naszym front(cie) wymaga przyśpieszenia wymienianj(!) akcji. Pomoc finansowa zapewniona. Śmyrnowa wciągnąć do akcji partyzantów.

*English.* [Re yours] of 28 July, no. 1544. In general, on our front, [the situation] requires the action mentioned to be speeded up. Financial help is assured. Bring Smirnov into the partisans' action.

## 6509, 34817, Sz 34465/II, 10 Aug 1920, military attaché, Bucharest, 640/5:113

*Polish.* Na tamt. nr 1656(?) z 5 sierpnia. Linja Śniatyn· również nie zagrożona.

*English.* Re yours no. 1656(?) of 5 August. The Śniatyn line is likewise not threatened.

*Note: this text is too short to pass the statistical rule (see Method). The first two figures of the number answered, 16, are a conjecture.*

## 6515, 35232a, Sz 35294/II, 11 Aug 1920, military attaché, Bucharest, 640/5:124

*Polish.* Wiadomości o rozruchach w Warszaw(ie) zupełnie fałszywe. Natomiast patrjotyczne nastroje(?) i smobilizowania(!) sił w celu obrony bezsprzeczne. Sprostować.

*English.* The news of riots in Warsaw is entirely false. On the contrary, the patriotic mood(?) and the mobilising of forces for the defence are beyond dispute. Issue a correction.

## 6549, 36944, Sz 35397/II, 18 Aug 1920, military attaché, Reval (Kuliński), 640/6:7

*Polish.* Zawiadomić, w jakm(!) stadjum znajduje się akcja partyzantów w Witebszczyźnie i Smoleńszczyźnie. Należy przyśpieszyć(?) i popierać(?). Fundusz będzie. Porozumieć się z Myszkowsk(im).

*English.* Report what stage the partisans' action in the Vitebsk and Smolensk regions has reached. It must be speeded up(?) and supported(?). There will be funds. Get in touch with Myszkowski.

## 6558, 37290, Sz 38554/II, 26 Aug 1920, military attaché, Riga (Kuliński), 640/6:49

*Polish.* Na raport nr 1524. Zasięgnąć dalszych i ściślejszych informi(!) w sprawie wydania przez Litwinów oficerów polsk(i)ch bolszewikom.

*English.* Re report no. 1524. Obtain further and more exact information on the handing over by the Lithuanians of Polish officers to the Bolsheviks.

## 6568, 38911, Sz 38911/II, 28 Aug 1920, military attaché, Riga (Kuliński), 640/6:87

*Polish.* Na depeszę nr 1705. W tutejsz. depesz. 38301 należy opuścić(?) 15-go grupę (55349), idzie normalnie.

*English.* Re telegram no. 1705. In our telegram 38301 the 15th group (55349) is to be left out(?); [the rest] goes normally.

