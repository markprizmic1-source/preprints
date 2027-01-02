---
title: "„Po odszyfrowaniu jest nie[jasn]ą”: the Polish General Staff's cipher telegram of 20 February 1920 to the military attaché in Copenhagen about an unreadable telegram — partial reading (Kod St I, Ew/6 Nr 7676/II; CAW-WBH I.301.8.652, part 2, p. 42; CypherSolver 6801)"
author: "Mark Vladimir Prizmic (Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029)"
date: "1 January 2027 · working paper, version 3"
---

## Abstract

CypherSolver catalogue no. 6801 is a four-figure Hughes telegram from Department II of the Polish Supreme Command (register Ew/6 Nr 7676/II) to the Polish military attaché in Copenhagen, dated 20 February 1920. It is kept in the Central Military Archive, Warsaw (CAW-WBH), I.301.8.652, part 2, p. 42. It is in the staff code Kod St I. A search of all 3,628,800 digit orders against the published frame counts gives one order, 5237486910, with a margin of 35.2 over the next order and 41.6 over the best of ten shuffled controls; the order is not among the published sheets. With Craig Vander Galien's published key, 11 of 15 words are read (73.3%); with three conjectured values, 14 (93.3%). The telegram tells the attaché that his telegram of 16 February could not be read after decipherment: *“Depesza tamtejsza nr [50] z dnia 16-go lutego po odszyfrowaniu jest nie[jasn]ą. Prze[sł]ać i ve⟨…⟩ie.”* — “Your telegram no. [50] of 16 February is, after decipherment, un[clear]. [Re-send] and …”. The last word is not read. As far as checked, no reading of this telegram was found.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The reading by George Lasry is credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 08:18 UTC. No earlier dated reading of this telegram is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has a reading of it. For this telegram his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page.

## 1. The document

- **Archive:** CAW-WBH, Naczelne Dowództwo WP, Oddział II, I.301.8.652, part 2, PDF page 42 (linked from the CypherSolver catalogue page for no. 6801).
- **Heading:** Ew/6 Nr 7676/II, 20 February 1920, to the Polish military attaché, Copenhagen. Indicator group 2130 (not counted as text).
- **Groups:**

```
5337 3940 2337 7243 9694 0020 5057 2309 0025 0587 5141 5898 6811 7234
3865 4923 5843 3143 4038 3998 2376 0160 9651 0824 8828 6154 9294 1685
```

In group 24 the first figure is lost in a filing punch hole; the rim of a typed small “0” is visible, so the group is read 0824. It was left out of the fit. Of the ten possible first figures, only 0 gives a unit with a value (*ać*).

## 2. Code and digit order

Kod St I is a four-figure code with a per-sheet substitution of the ten digits; the substituted group is a frame unit standing for a word, stem, ending, syllable, number or sign. Vander Galien's CypherSolver target `kodst1920` (PR #1926) publishes the key, the frame counts and a fitting program. The pass rule is a margin of at least 12 and at least 15 above the best of ten shuffled controls.

| Test | Result |
|---|---|
| Best order (27 groups) | **5237486910** |
| Score, margin over the second order | 41.3, 35.2 |
| Best of 10 shuffled controls | −0.3 (real text 41.6 above) |
| Same test with this telegram's units removed from the frame counts | same order; margin 28.6; 33.9 above the best control |
| Published orders | not among them |

## 3. Reading

| # | Group | Unit | Value | Source |
|---|---|---|---|---|
| 1 | 5337 | 8779 | depesz- | key |
| 2 | 3940 | 7045 | tamt- | key |
| 3 | 2337 | 3779 | j | key |
| 4 | 7243 | 9347 | sza | key |
| 5 | 9694 | 0604 | nr | key |
| 6 | 0020 | 5535 | [50] | conjecture |
| 7 | 5057 | 8589 | z | key |
| 8 | 2309 | 3750 | dnia | key |
| 9 | 0025 | 5538 | 16 | key |
| 10 | 0587 | 5819 | -go | key |
| 11 | 5141 | 8242 | lutego | key |
| 12 | 5898 | 8101 | · (ending or stop) | key |
| 13 | 6811 | 6122 | po | key |
| 14 | 7234 | 9374 | od | key |
| 15 | 3865 | 7168 | szyfrowan- | key |
| 16 | 4923 | 4037 | iu | key |
| 17 | 5843 | 8147 | jest | key |
| 18 | 3143 | 7247 | nie | key |
| 19 | 4038 | 4571 | [jasn-] | conjecture |
| 20 | 3998 | 7001 | ą | key |
| 21 | 2376 | 3796 | . | key |
| 22 | 0160 | 5265 | prze- | key |
| 23 | 9651 | 0682 | [sł] | conjecture |
| 24 | 0824 | 5134 | ać | key |
| 25 | 8828 | 1131 | i | key |
| 26 | 6154 | 6284 | ve | key |
| 27 | 9294 | 0304 | ⟨…⟩ | – |
| 28 | 1685 | 2618 | ie | key |

**Text:**

> Depesz[a] tamtejsza nr [50] z dnia 16-go lutego po odszyfrowaniu jest nie[jasn]ą. Prze[sł]ać i ve⟨…⟩ie.

**Translation:** “Your telegram no. [50] of 16 February is, after decipherment, un[clear]. [Re-send it] and …”

**Count** (15 words): 11 read with the published key (73.3%); 14 with the three conjectures (93.3%); 1 unread (*ve⟨…⟩ie*). *Depesz[a]* has its ending supplied, as usual in this code.

## 4. The open and proposed units

- **5535 = 50** (conjecture). A numeral: “na 40 do [5535] tysięcy ludzi” (cat. 6582, part 3: 0 and 5 are impossible, 60 possible); “karabinów 44 [5535]” (page test 9398); “nr 7 [5535]” (6845, part 3). The key already has another unit for 50; numbers often have several units.
- **4571 = *jasn-*** (conjecture). *Nie⟨4571⟩ą* after *jest*; the other place, “w Niemczech dalej naogół nie[4571]a” (page test 9276, three copies of one page), fits *niejasna* (“unclear”). *Pewn-* fits there but less well here.
- **0682 = *sł*** (conjecture). *Prze⟨0682⟩ać*: *przesłać* (“send”, here “send again”) is the plain sense; *sł* has no unit. *Przeszyfrować* (“re-encipher”) fits the subject but would repeat a value that already has a unit; *przekazać* and *przepisać* are possible.
- **0304** (not read). It stands between *ve* (unit 6284, a value taken from a French address, *a-ve-n-u-e*) and *ie*, at the very end. Its other place (page test 9274, two copies that disagree) gives no sense. The expected sense, “and again” (*ponownie*, *powtórnie*), would need 6284 to be *po*. None of the 144 single-digit variants of groups 25–28 gives a sensible ending, and the Warsaw operators' known slip of typing 3 for 8 cannot apply (groups 23–28 have no 3).

## 5. Context

The attaché in Copenhagen early in 1920 was probably ppłk Roman Małachowski, appointed by order Ew/2 Nr 20488/II of 28 December 1919 (Majzner 2018); that he was in post on 16 February is not confirmed. Garbled telegrams were a common problem: in early March 1920 the Cipher Bureau answered another post's complaint (Sz. Nr 8581/II, I.301.8.647, part 2, p. 40) that the Warsaw Hughes operator had typed 3 for 8 eleven times and that the original deciphered without error. No. 6801 is the reverse case: Warsaw could not read the attaché's telegram of 16 February and asks for it again. Other Kod St I telegrams to Copenhagen are read in part in CypherSolver's `kodst1920` (for example 6730 of 6 January 1920, which asks to repeat names given in an earlier telegram, using the unit *powtórzyć*).

## 6. What is not settled

1. Unit 0304, the last word.
2. The values of 5535, 4571 and 0682.
3. No clear-text draft of 7676/II was found in I.301.8.647, parts 1 and 2. The attaché's files (CAW I.303.4.7100 and 7724) are not online.

## 7. Check

`check.py` in the data package recomputes the digit-order search, both controls, the decoding and the word count from a CypherSolver clone: `python3 -I check.py /path/to/cyphersolver`. The output (`check_output.txt`) was made at CypherSolver commit 7ddff14; key and fit program are unchanged at 97762a1 (28 December 2026).

## Credits and prior work

The code, frame counts and fitting program are Craig Vander Galien's (CypherSolver target `kodst1920`, PR #1926). The catalogue and page link are Dan Bourdeau's CypherSolver. Searches of CypherSolver (files at 97762a1, issues and pull requests), other public repositories, Zenodo, the AI Decipherment Register and the web found no reading of this telegram (28 December 2026); the key's notes do not cite this page.

## References

- Bourdeau, D. *CypherSolver*, catalogue no. 6801, https://cyphersolver.com/solve/6801.html; https://github.com/dbourdeau/cyphersolver.
- CAW-WBH, Warsaw, I.301.8.652, part 2, and I.301.8.647, part 2 (digitised files).
- Majzner, R. (2018). List of Polish military attachés as of 1 August 1920, in a volume published by the Agencja Bezpieczeństwa Wewnętrznego (Warsaw).
- Vander Galien, C. Kod St I key and frame counts, CypherSolver `targets/kodst1920` (PR #1926).
