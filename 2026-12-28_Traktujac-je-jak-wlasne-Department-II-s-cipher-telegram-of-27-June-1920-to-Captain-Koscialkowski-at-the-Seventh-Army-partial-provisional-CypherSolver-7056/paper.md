---
title: "„Traktując je jak własne”: Department II's cipher telegram of 27 June 1920 to Captain Kościałkowski at the Seventh Army — partial, provisional reading (Kod St I, Ew/6 Nr 26497/II; CAW-WBH I.301.8.640, part 4, p. 54; CypherSolver 7056)"
author: "Mark Vladimir Prizmic (Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029)"
date: "1 January 2027 · working paper, version 3"
---

## Abstract

CypherSolver catalogue no. 7056 is a four-figure Hughes telegram of the Polish Supreme Command, Ew/6 Nr 26497/II (Cipher Bureau register 26344/II), sent from Warsaw on 27 June 1920 to Captain (Marian Zyndram-)Kościałkowski at the command of the Seventh Army in Wilno. It is kept in the Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 4, p. 54. The best of all 3,628,800 digit orders against the published Kod St I frame counts is 3298716540, but its margin (11.0) and its lead over the best of ten shuffled controls (6.7) miss the fixed pass rule used for this code; on the other hand, none of 100 texts with the digits shuffled inside each group reaches its score even with its own best order (maximum 12.8 against 19.9). Under that order the text reads as connected Polish: *“Na depeszę z ⟨…⟩ [czerwca] nr ⟨…⟩ należy ⟨…⟩e transporty nadal [kierować] do [Brześcia], traktując je jak własne.”* — “In reply to the telegram of ⟨day⟩ [June] no. ⟨…⟩: the ⟨…⟩ transports are to continue to be [sent] to [Brest], treating them as [your] own.” Of 16 words, 6 are read with Craig Vander Galien's published key (37.5%), 11 with five values supported by their other places (68.8%), 13 with two conjectures (81.2%); 3 are unread. Because the order misses the pass rule, the reading is offered as provisional. As far as checked, no reading of this telegram was found.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given. Texts, values and counts are unchanged.

**Change in version 2.** The reading by George Lasry is credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 09:02 UTC. By the known dates it is the first published reading of this telegram. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has a reading of it. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his reading later: 28 December, 14:03 UTC.

## 1. The document

- **Archive:** CAW-WBH, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 4, PDF page 54 (linked from the CypherSolver catalogue page for no. 7056).
- **Address and heading (typed):** “Dowództwo 7-ej Armji, Kapitan Kościałkowski. Nacz. Dow. W.P. Ew/6 No. 26497/II dwudziesty siódmy 1345”; foot: Warszawa, 27/VI-20; Sz. No. 26344/II (stamped in red over 26407); Hughes. “Dwudziesty siódmy” (twenty-seventh) is the day; 1345 is the indicator group (not counted as text).
- **Groups:**

```
6191 0308 6093 5629 6568 9304 6552 1303 7390 6469 7231
4316 5844 1504 9328 5418 2660 5315 9982 6781 7204
```

In group 6 the first figure is struck heavily; at full size it looks like a 9 typed over another figure (a 3 cannot be excluded). It is read 9304 and left out of the fit. Group 3 is clearly 6093.

## 2. Code and digit order

Kod St I is a four-figure code with a per-sheet substitution of the ten digits; the substituted group is a frame unit standing for a word, stem, ending, syllable, number or sign. Vander Galien's CypherSolver target `kodst1920` (PR #1926) publishes the key, the frame counts and a fitting program. The pass rule used for this code is a margin of at least 12 over the second order and at least 15 over the best of ten texts with the digits shuffled inside each group.

| Test | Result |
|---|---|
| Best order (20 groups) | **3298716540** |
| Score, margin over the second order | 19.9, 11.0 |
| Best of 10 shuffled controls | 13.2 (real text only 6.7 above): **misses the rule** |
| Best-fit score of 100 shuffled texts, each searched over all orders | maximum 12.8, mean 5.0; **none of 100 reaches the real 19.9** |
| Published orders | not among them; the order of the other indicator-1345 sheet (cat. 6832 B) does not fit |

With this telegram's units removed from the frame counts, the test fails more clearly. That is expected rather than informative here: the telegram is not part of the corpus behind the frame counts (several of its units have a frame count of zero), so the subtraction removes counts that belong to other telegrams.

The order is kept for three reasons: the best-fit score, which none of 100 shuffled texts reaches even when each is given its own best order (`check.py`); the grammar of the result (*należy* + infinitive; *transport-y* … *trakt-ując je jak własne*, with plural agreement, built from units whose values come from other telegrams); and the second- to fourth-best orders, which lose these phrases. Readers should treat the reading as provisional until a second copy or the draft is found.

## 3. Reading

| # | Group | Unit | Value | Source |
|---|---|---|---|---|
| 1 | 6191 | 6202 | Na depeszę z | supported |
| 2 | 0308 | 3834 | ⟨day⟩ | – |
| 3 | 6093 | 6308 | [czerwca] | conjecture |
| 4 | 5629 | 1690 | nr | key |
| 5 | 6568 | 6164 | ⟨number⟩ | – |
| 6 | 9304 | 0837 (or 8837) | ⟨number⟩ | – |
| 7 | 6552 | 6119 | 2 | key |
| 8 | 1303 | 2838 | należy | key |
| 9 | 7390 | 5803 | ⟨…⟩ | – |
| 10 | 6469 | 6760 | e | key |
| 11 | 7231 | 5982 | transport- | key |
| 12 | 4316 | 7826 | y | key |
| 13 | 5844 | 1477 | nadal | key |
| 14 | 1504 | 2137 | [kierować] | conjecture |
| 15 | 9328 | 0894 | do | key |
| 16 | 5418 | 1724 | [Brześć-] | supported (weak) |
| 17 | 2660 | 9663 | trakt- | supported |
| 18 | 5315 | 1821 | ując | key |
| 19 | 9982 | 0049 | je | key |
| 20 | 6781 | 6542 | jak | supported |
| 21 | 7204 | 5937 | własne | supported |

**Text:**

> Na depeszę z ⟨…⟩ [czerwca] nr ⟨…⟩ należy ⟨…⟩e transporty nadal [kierować] do [Brześcia], traktując je jak własne.

**Translation:** “In reply to the telegram of ⟨day⟩ [June] no. ⟨…⟩: the ⟨…⟩ transports are to continue to be [sent] to [Brest], treating them as [your] own.”

**Count** (16 words; *Na depeszę z* is one unit and counted as one word; the cited number, units 5–7, as one word): 6 read with the published key (37.5%); 11 with the supported values (68.8%); 13 with the conjectures (81.2%); 3 unread (the day, the number, the word before *transporty*).

## 4. Values used beyond the published key

- **6202 = *Na depeszę z*** (supported). It opens 10 verified Kod St I telegrams and is followed by a date in all 10, never by a separate *z* or *dnia*; one telegram spells the same opening out (“na depeszę z 14 września nr …”, cat. 6678).
- **9663 = *trakt-*** (supported). “obie sprawy [trakt]ować jako …” (6575, part 2); “należy w dalszym ciągu [trakt]ować z [rządem] rumuńsk[im]” (6659); “[trakt]owania delegatów” (6423).
- **6542 = *jak*** (supported). “a) [jak]ą drogą” (6575, part 2); “[jak] również” (6291, part 2); “dla Polski [jak] i dla Łotwy” (7059, part 3), and three more places.
- **5937 = *własne*** (supported). Five verified and thirteen page-test places, e.g. “co do szyfru [własne]go” (6380), “[własne]mi okrętami” (7007, part 2), “oddziały [własne] zajęły” (page test 9247); the published reading of 7032 already prints [własne].
- **1724 = *Brześć*** (supported, weak). A place-name stem: “w centrum … od [1724]ia …” (6498, 30 July 1920); “… skierowane na [1724]” (6556, 27 August); a front line of 3 August running “…, Niemirów, północ [1724], …, Uhrynów …” (page test 9383) — the Bug line on which Brześć lies. Kobryń fits two of these three places; Zamość one.
- **6308 = *czerwca*** (conjecture). It stands where the month goes in a date before 27 June. The key has no other place that fixes it, and unit 6398 already reads *czerwca* in two telegrams (7009, 7037), so 6308 would be a second unit for the same word.
- **2137 = *kierować*** (conjecture). A whole-word imperfective infinitive after *należy … nadal* and before *do*; *kierować* has no unit, and “transporty kierować do …” is the usual phrase. *Przepuszczać* and *przekazywać* are possible. No other usable place.
- **Not read:** 3834 is a day of the month in four other number places (not after the 26th here; 21–23 if it is not a second unit for a day that has one; the published reading of 6566 prints it [22]). 6164 and 0837/8837 are number chunks: the number is five digits ending in 6x2, most probably Kościałkowski's own (in every “Na depeszę z” opening the number cited is the sender's). 5803 + *e* is a plural determiner or adjective; *te*, *wspomniane*, *owe* and *podobne* fit its other place (6307) but none is fixed.

## 5. Context

The Seventh Army, which watched the Polish–Lithuanian demarcation line from Wilno, was dissolved on 26 June 1920, the day before this telegram. Kościałkowski was a Department II (intelligence) officer in the Wilno area and in July led an operational group. On 8 June another Kod St I telegram (6437) reports that the Latvian military allowed a transport through Dźwińsk to Wilno. Brześć was a rail hub behind the front, where Bułak-Bałachowicz's group was re-formed. Which transports “belonging” to whom are meant is not said in the part read.

## 6. What is not settled

1. The digit order misses the fixed pass rule; the reading is provisional.
2. The day, the cited number and unit 5803.
3. *Czerwca*, *kierować* and *Brześcia*.
4. No draft of 26497/II or 26344/II is in I.301.8.647, parts 1–3, and no second copy in 640/4, pp. 50–63. Kościałkowski's telegram and the Seventh Army's files are not online.

## 7. Check

`check.py` in the data package recomputes the digit-order search, both controls of section 2, the comparison of the best-fit score with 100 shuffled texts, the decoding and the word count from a CypherSolver clone: `python3 -I check.py /path/to/cyphersolver`. The output (`check_output.txt`) was made at CypherSolver commit 7ddff14; key and fit program are unchanged at 8d5e059 (28 December 2026).

## Credits and prior work

The code, frame counts and fitting program are Craig Vander Galien's (CypherSolver target `kodst1920`, PR #1926). The catalogue and page link are Dan Bourdeau's CypherSolver. Searches of CypherSolver (files at 8d5e059, issues and pull requests), Zenodo, the AI Decipherment Register and the web found no reading of this telegram (28 December 2026); the key's notes do not cite this page.

## References

- Bourdeau, D. *CypherSolver*, catalogue no. 7056, https://cyphersolver.com/solve/7056.html; https://github.com/dbourdeau/cyphersolver.
- CAW-WBH, Warsaw, I.301.8.640, part 4, and I.301.8.647, parts 1–3 (digitised files).
- Vander Galien, C. Kod St I key and frame counts, CypherSolver `targets/kodst1920` (PR #1926).
- “7 Armia (II RP)”, *Wikipedia, wolna encyklopedia*; “Stanisław Bułak-Bałachowicz”, *Wikipedia* (accessed 28 December 2026).
