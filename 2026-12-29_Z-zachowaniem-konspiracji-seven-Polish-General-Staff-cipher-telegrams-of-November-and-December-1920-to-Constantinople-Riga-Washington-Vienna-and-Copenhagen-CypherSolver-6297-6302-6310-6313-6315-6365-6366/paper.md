---
title: '"Z zachowaniem konspiracji": seven Polish General Staff cipher telegrams of November and December 1920 to Constantinople, Riga, Washington, Vienna and Copenhagen (Kod St I; CAW-WBH I.301.8.640)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: 'Working paper v1, 29 December 2026'
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Seven short outgoing cipher telegrams of the Polish General Staff, sent in the weeks after the armistice with Soviet Russia, are read here in the staff code *Kod St I*. The table of the code was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). The sheets are in file I.301.8.640, parts 1 and 2, of the Central Military Archive in Warsaw (CAW-WBH). The numbers are those of the CypherSolver catalogue.

- **6297** (12 November, Constantinople). The post is to find out, through Ostrowski in Tiflis, what communication with Persia is possible.
- **6310** (14 November, Riga). "For the colonel": get information about one Engelhard.
- **6313** (18 November, Washington). Regular reports on Russian affairs by courier are enough; only urgent matters are to be wired.
- **6315** (25 November, Vienna). The post may pay Mr Sowski up to 100,000 crowns from its discretionary fund.
- **6302** (29 November, Copenhagen). A visa is to be refused.
- **6366** (24 December, Vienna). Sowski is to use the cipher of the Vienna post, because his first dispatch could not be deciphered.
- **6365** (27 December, Vienna). 10,000 crowns are to be paid at once to a Eugeniusz W-r-n-r at a Vienna address, "z zachowaniem konspiracji", that is, in secrecy.

Of 200 code units, **198 are read (99.0%)**: 69.5% from the published key's grade A/B values alone, 87.0% with values from other contributors and from earlier papers, and the rest with new values (9.0% supported by two or more places or by print, 3.0% fixed at one place). By words: 93 of 95 (97.9%). Five telegrams are read in full, 6315 and 6365 to 94–95% of their words. Square brackets mark the two holes; they are not counted as read.

**Status.** These are not first decipherments: the code was broken by others. As far as checked on 29 December 2026 (CypherSolver at commit `b493608da0` and its issues and pull requests; GitHub code search for the opening groups; five other solvers' repositories; Zenodo; the AI Decipherment Register; web searches), no reading of these telegrams has been published. This paper gives the first published texts, as far as checked. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III; the Piłsudski Institute's fonds 701 for these seven telegrams.

# The documents

| No. | Dispatch | Sz. no. | Date (1920) | To; signed | Part: PDF p. | Units read | Words read |
|-----|---------|----------|--------|---------------------------|-------|-------:|-------:|
| 6297 | 50569 | 51940/II | 12 Nov | Constantinople; Gen. Kuliński | 1:78 | 19/19 | 11/11 |
| 6310 | 51542 | 51956/II | 14 Nov | Riga; Gen. Kuliński | 1:106 | 21/21 | 9/9 |
| 6313 | 41969 | 53367/II | 18 Nov | Washington | 1:110 | 34/34 | 18/18 |
| 6315 | 53967 | 53992/II | 25 Nov | Vienna; Kierzkowski | 1:114 | 43/44 | 18/19 |
| 6302 | 53625 | 55127/II | 29 Nov | Copenhagen; Gen. Kuliński | 1:92 | 14/14 | 7/7 |
| 6366 | 58952 | 58952/II | 24 Dec | Vienna; Stanslicki | 2:27 | 25/25 | 13/13 |
| 6365 | 59875 | 58949/II | 27 Dec | Vienna; Przeździecki | 2:26 | 42/43 | 17/18 |


The number in the column "Dispatch" is the one typed in the message; "Sz. no." is the register number of the Cipher Bureau.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). The first five-figure group is an indicator; the others are joined and cut again in fours. For each telegram all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded.

| No. | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 6297 | 5937412860 | 20 | 9.1 | 4.0 | 12 / 8 |
| 6310 | 3859172604 | 21 | 13.0 | 30.0 | 16 / 10 |
| 6313 | 4203619758 | 35 | 54.2 | 84.6 | 24 / 12 |
| 6315 | 1974562083 | 45 | 73.4 | 101.3 | 28 / 15 |
| 6302 | 5392847061 | 15 | 9.6 | 14.7 | 11 / 8 |
| 6366 | 9645301872 | 25 | 30.1 | 44.7 | 20 / 11 |
| 6365 | 9180326475 | 43 | 52.2 | 89.9 | 30 / 16 |


**Two telegrams, 6297 and 6302, miss the rule.** With 20 and 15 units they are too short for it. Their digit orders are still the best of all permutations, and no random order comes near their count of key units. They are accepted because each text reads through without a gap. 6297 has outside support too: Wacław Ostrowski was the head of the Polish representation in Tiflis, documented there from 1918 to early 1920 (M. Mądzik, *Rocznik Lubelski* 29–30, 1987–88, pp. 77–87).

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new here or in the author's last papers and rests on two or more telegrams or on an outside source (N), or on one place where spelling leaves no choice (S). Open units (U) do not count. A word counts only if all of it is read. In 6297, 6302, 6313 and 6315 the digits exactly fill the last five-figure group and the last unit makes no sense: it is filler and is left out (`emendations.tsv`). All groups were read twice from the scans, the second time without sight of the first reading; the two readings of these seven sheets are the same. Four figures typed over or smeared are listed in the transcription.

# New values

Those that help most with other telegrams:

- **0218 is a sign: drop the last letter of the entry before it.** *Przekraczan-* (2277) with it gives *przekracza-jącej* (6315) and *przekracza* (9332); alone it gives *przekraczan-iu* (8984). *Wyposażenie* and *wyszkolenie* with it take the ending *-a* (8984, 9322). The known signs of the code say how many letters to keep, from three to nine; this one says how many to drop.
- 7299 *konspirow-* and 6593 *-acj(i)*: *konspir-acji* here, *za-konspirow-ać* in catalogue 6265, *deleg-acji* in 6548.
- 0339 *regularn-*; 4116 *pilne*; 5252 *-ować*; 0724 *pan, panu*; 9322 *sto* (6315 writes "100 (sto)"); 9435 *koron*; 5224 *szos-*, cut to *szo* in *Eugeniuszowi*, *Łotyszów* and *szoferów*; 3945 *ste*; 3972 *Persj-*, cut to *pers* in *pers-pek-tywą* (9316).

`values.tsv` has all of them with the evidence.

# Notes on the texts

**6315, 6366.** The code spells *s-ow-ski*. Unit 4351 is *s* also in *Biały-s-tok*. A telegram to Vienna of 20 November (catalogue 6316, mostly unread) is addressed in clear "VIENNE pour Ołowski". This may be the same man, but the spelling differs, and the two are not merged here. In 6315 the word after *koron*, an adjective in *-ch* that says which crowns, is not read.

**6365.** The first name is spelled *E-uge-niu-szo-wi*. The surname has no vowels in the code: *w-r-n-r-owi*, perhaps Werner. The street ends in *-kagasse*; its first part is not read.

**6310.** The informant is spelled *h-pol-ste-na*. Whether *h* is an initial or belongs to the name is open.

**6313.** The telegram answered is dated 15 July, four months earlier.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, filler units, values with evidence, texts, and `check.py`, which re-derives every order, runs both controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.

# Texts

Names and some endings are given as sent; (x) is an ending that the code leaves out.

## 6297, 12 Nov 1920, Constantinople; Gen. Kuliński, 640/1:78

*Polish.* Proszę stwierdzić przez Ostrowski, Tyflis, możliwości i rodzaj łączności z Persją.

*English.* Please establish through Ostrowski, Tiflis, the possibilities and the kind of communication with Persia.

## 6310, 14 Nov 1920, Riga; Gen. Kuliński, 640/1:106

*Polish.* Dla pułkownika. Zasięgnąć informacji o Engelhardzie od H. Polstena.

*English.* For the colonel. Get information about Engelhard from H. Polsten.

## 6313, 18 Nov 1920, Washington, 640/1:110

*Polish.* Na tamt. nr 1024 z 15 lipca: wystarczy regularne przesyłanie informacji o sprawach rosyjskich kurjerami. Pilne sprawy depeszować.

*English.* On your no. 1024 of 15 July: regular sending of information on Russian affairs by courier is enough. Wire urgent matters.

## 6315, 25 Nov 1920, Vienna; Kierzkowski, 640/1:114

*Polish.* Upoważnia się pana do wypłacenia z funduszu dyspozycyjnego panu Sowskiemu żądanej sumy, nie przekraczającej 100 (sto) tysięcy koron […]ch.

*English.* You are authorised to pay Mr Sowski out of the discretionary fund the sum he asks for, not exceeding 100 (one hundred) thousand […] crowns.

## 6302, 29 Nov 1920, Copenhagen; Gen. Kuliński, 640/1:92

*Polish.* Na tamt. nr 561. Udzielenia wizy odmówić.

*English.* On your no. 561. Refuse the visa.

## 6366, 24 Dec 1920, Vienna; Stanslicki, 640/2:27

*Polish.* Dla Sowski. Szyfrow(ać) szyfrem tamtejszej placówki, gdyż pierwsza depesza nie daje się odszyfrować.

*English.* For Sowski. Encipher with the cipher of the post there, since the first dispatch cannot be deciphered.

## 6365, 27 Dec 1920, Vienna; Przeździecki, 640/2:26

*Polish.* Prosi się o natychmiastową wypłatę W-r-n-r-owi Eugeniuszowi 10 tysięcy koron z zachowaniem konspiracji. Adres: […]kagasse 8, Tür 11.

*English.* Please pay 10 thousand crowns at once to Eugeniusz W-r-n-r, keeping it secret. Address: […]kagasse 8, door 11.

