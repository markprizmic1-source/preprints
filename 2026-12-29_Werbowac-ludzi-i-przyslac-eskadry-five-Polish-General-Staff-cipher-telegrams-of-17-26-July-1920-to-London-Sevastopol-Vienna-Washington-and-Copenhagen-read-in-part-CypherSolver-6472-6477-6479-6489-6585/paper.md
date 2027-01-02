---
title: '"Werbować ludzi i przysłać eskadry": five Polish General Staff cipher telegrams of 17–26 July 1920 to London, Sevastopol, Vienna, Washington and Copenhagen, read in part (Kod St I; CAW-WBH I.301.8.640, part 5)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 3"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Five short outgoing cipher telegrams of the Polish General Staff, from file I.301.8.640, part 5, of the Central Military Archive in Warsaw (CAW-WBH), are read here in part, in the staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). They date from ten days of July 1920, while the Polish armies were in retreat before the Red Army. Each is named by its CypherSolver catalogue number. They supplement the author's paper on five other telegrams of the same file and weeks (10.5281/zenodo.25753038).

- **6585** (17 July, to London). The military plenipotentiary is to ask on what terms a General "Croier" means to organise his own legion.
- **6472** (19 July, to Sevastopol, Lieutenant Michalski). In view of the situation, no visa is to be issued to certain Ukrainian officers and others.
- **6477** (23 July, to Vienna). A General Reuter is wanted as an expert in artillery, in something not read, and in transport.
- **6479** (24 July, to Washington, signed by General Rozwadowski). On help "in men and material": recruit men, and send air squadrons as soon as possible.
- **6489** (26 July, to Copenhagen). The legation is to be asked how much of something it can do at once; the object and the verb are not read.

Of 71 words **61 are read (85.9%)**; by telegram 90.0%, 86.7%, 88.9%, 85.7% and 76.9%. Of 120 code units, 110 are read (91.7%): 65.0% from the published key's grade A/B values alone, 84.2% with values from earlier work, 6.7% with new values supported by two or more places, 0.8% with one value fixed at one place. Square brackets mark holes; a word with a hole is not counted as read. No telegram is complete. In 6489 the missing words carry the sense, and its text should be used only with that in mind.

**Change in version 3.** The note on priority is corrected. Version 2 said that George Lasry's lists do not date some of his readings; the dates are now given. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 29 December 2026 at 12:25 UTC. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of these telegrams. By the dates in his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`), his readings of all of them were published earlier: 6472, 6477, 6479, 6489, 6585 (28 December, 14:03 UTC). The first published readings of these are therefore his.

**Status.** These are partial readings with a known key, not first decipherments: the code was broken by others. As far as checked (CypherSolver at commit `b493608da0`, its issues and pull requests; Zenodo; GitHub code search; nine repositories of other solvers; web searches; 29 December 2026), no reading of these telegrams was found. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; *Bitwa warszawska 1920. Dokumenty operacyjne*; the Piłsudski Institute's fonds 701, where clear copies may survive.

# The documents

| Cat. | Disp. no. | Sz. no. | Date (1920) | To | PDF page | Units read | Words read |
|------|---------|-----------|--------|----------------------|----|-------------:|-------------:|
| 6585 | 29457 | 30433/II | 17 Jul | military plenipotentiary, London | 28 | 29/31 (93.5%) | 18/20 (90.0%) |
| 6472 | 26045 | 30494/II | 19 Jul | military mission, Sevastopol, Lt Michalski; Kuliński | 34 | 20/22 (90.9%) | 13/15 (86.7%) |
| 6477 | 30880 | 31180/II | 23 Jul | military attaché, Vienna | 49 | 17/18 (94.4%) | 8/9 (88.9%) |
| 6479 | 30223 | 31736/II | 24 Jul | military plenipotentiary, Washington; Rozwadowski | 52 | 28/30 (93.3%) | 12/14 (85.7%) |
| 6489 | 32051a | 31759/II | 26 Jul | military attaché, Copenhagen | 63 | 16/19 (84.2%) | 10/13 (76.9%) |

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded.

| Telegram | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 6585 | 2459708163 | 31 | 56.2 | 60.9 | 21 / 11 |
| 6472 | 9540283716 | 22 | 26.4 | 38.4 | 14 / 10 |
| 6477 | 8325614907 | 18 | 21.7 | 23.6 | 11 / 8 |
| 6479 | 8519647203 | 30 | 43.1 | 52.1 | 22 / 13 |
| 6489 | 0516423798 | 19 | 16.3 | 15.2 | 10 / 10 |

All five pass the rule. 6489, with 19 units, passes only narrowly, and one random order in 2,000 also gave ten key units; what speaks for its order is that it opens *Na tamtejszy nr 298. Zapytać poselstwo, ile …*, as such replies do.

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new here and rests on two or more telegrams (N), or on one place where the sense leaves no choice (S). Open units (U) do not count. All groups were read twice from the scans and compared with a machine reading.

**New values.** `values.tsv` has all of them with evidence.

- 4739 *ludz-*: *werbować ludz-i* (6479), and in catalogue 6293 the Germans supply the Lithuanians with *materjał wojskowy i ludz-ki*. Only this stem takes both endings.
- 3546 *artylerji*: 9398 has *drobne części i […]-skie* at the end of a list of rifles, machine guns and guns; also "regiments of […] and infantry" (6741). *Kawalerji* is not strictly excluded.
- 5720 *legjon* (from the author's companion paper on 6385–6665): the 7th, 8th and 9th regiments *legjonów* in 6580, and the *3-go dywizji legjonów* on the Dvina in 6746.
- 6662 *ze względu na*, which corrects *uwzględniając*, a conjecture in an earlier paper of the author: 6472, 9304, 9283 and *ze względ-ów politycznych* in 6848.
- 6079 *żądan-*, 0437 *własny*, 7918 *werbować*, and 0742 *przysła-* (*nadesła-* or *przesła-* would mean the same). 5831 *nicz*, until now a conjecture, is confirmed by *lotnicz-*, *cynicz-ne* and *nicz-ego*.
- 4900 *pytać* rests on one place, *należy za-pytać, na jakich warunkach* (6585).

**Open units.** 7821 is one figure (also "no. 17[.] of 18/8" in 6561). 1604 stands also in 9333, *należy […]*. 8284 may be *amunicji*, which would suit 6477 and 6489, but this is not proved. In 6479 the opening may be *Oczekujemy jednak* ("We do, however, expect"); this too is only a guess. 7046, 1880, 0527 and 8245 have no reliable second place in about 1,200 machine-read pages of files 640 and 652.

**The names.** "Croier" is spelled *c-ro-ie-r*. It may stand for Brigadier-General F. P. Crozier, who had served with the Lithuanian army until March 1920,[^1] but no source for an offer by him to Poland was found, and the identification is a conjecture. General Reuter is not identified.

[^1]: "Frank Percy Crozier", *Wikipedia* (English), consulted 29 December 2026.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver. The data file has the transcriptions, digit orders, values with evidence, texts, and `check.py`, which re-derives every order, runs both controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.

# Texts

## 6585, 17 Jul 1920, military plenipotentiary, London, 640/5:28

*Polish.* Na depeszę nr 15[…]. Należy zapytać, na jakich warunkach generał Croier ma zamiar organizować własny legjon i […] na siłę.

*English.* Re dispatch no. 15[…]. Ask on what terms General Croier intends to organise his own legion and […] force.

*Note: the name is spelled c-ro-ie-r.*

## 6472, 19 Jul 1920, military mission, Sevastopol, Lieutenant Michalski; Gen. Kuliński, 640/5:34

*Polish.* Na nr 927. Wizę […]-go oficerom i […]om ukraińskim ze względu na sytuację nie wydawać.

*English.* Re no. 927. In view of the situation do not issue a visa to the […] Ukrainian officers and […].

## 6477, 23 Jul 1920, military attaché, Vienna, 640/5:49

*Polish.* Generał Reuter żądany jako fachowiec artylerji, […] i transportów.

*English.* General Reuter is wanted as an expert in artillery, […] and transport.

## 6479, 24 Jul 1920, military plenipotentiary, Washington; Gen. Rozwadowski, 640/5:52

*Polish.* […]ujemy jedn[…] pomoc w ludziach i materiale. Werbować ludzi i przysłać jaknajprędzej eskadry lotnicze.

*English.* We […] help in men and material. Recruit men and send air squadrons as soon as possible.

*Note: "lotnicze" is coded y-t-nicz-e, as in 6683 and 36140.*

## 6489, 26 Jul 1920, military attaché, Copenhagen, 640/5:63

*Polish.* Na tamtejszy nr 298. Zapytać poselstwo, ile natychmiast […] a […] może […].

*English.* Re your no. 298. Ask the legation how much […] immediately and […] can […].

