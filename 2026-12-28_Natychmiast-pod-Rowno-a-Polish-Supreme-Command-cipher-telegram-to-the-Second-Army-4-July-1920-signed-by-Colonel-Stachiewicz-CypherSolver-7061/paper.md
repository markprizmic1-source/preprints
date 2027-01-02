---
title: "„Natychmiast … pod Równo”: a Polish Supreme Command cipher telegram to the Second Army, 4 July 1920, signed by Colonel Stachiewicz — partial reading (Kod St I, 7261/III; CAW-WBH I.301.8.640, part 4, p. 81; CypherSolver 7061)"
author: "Mark Vladimir Prizmic (Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029)"
date: "1 January 2027 · working paper, version 3"
---

## Abstract

CypherSolver catalogue no. 7061 is a four-figure Hughes telegram of 4 July 1920, dispatch 7261/III (Cipher Bureau register 27775/II), to the command of the Polish Second Army at Równe (Równo). It is kept in the Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 4, p. 81, during the battle of Równe against Budyonny's First Cavalry Army. It is in the staff code Kod St I. A search of all 3,628,800 digit orders against the published frame counts gives one order, 0632741859, with a margin of 16.2 over the next order and 22.9 over the best of ten shuffled controls; the order is not among the published sheets. With Craig Vander Galien's published key, 9 of 13 words are read (69.2%); with the signature completed from the name, 10 (76.9%); with two conjectured stems, 12 (92.3%). The text reads: *“Natychmiast ⟨…⟩ pod Równo, celem [przesła]nia jej [walcząc]ym oddziałom. Naczdow/3 Sta[chi]ewicz, pułkownik.”* — “Immediately ⟨…⟩ to Równe, in order to [send] it to its [fighting] units. Supreme Command, Department III, Colonel Stachiewicz.” The signatory is Col. Julian Stachiewicz, head of the Operations Department (Oddział III) of the Supreme Command. One word, the object or verb after *natychmiast*, is not read. As far as checked, no reading of this telegram was found.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The reading by George Lasry is credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 08:18 UTC. No earlier dated reading of this telegram is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has a reading of it. For this telegram his lists give no date.

## 1. The document

- **Archive:** CAW-WBH, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 4, PDF page 81 (the digitised file is linked from the CypherSolver catalogue page for no. 7061).
- **Heading:** dispatch 7261/III, register 27775/II, 4 July 1920, to the Second Army command, Równe. The CypherSolver catalogue names General Haller as sender; the signature at the end of the text is that of Department III (below). Indicator group 1385 (not counted as text).
- **Groups:**

```
4320 4410 8174 3821 7606 9780 7950 9408 0059 2449 7229 9114
8221 1472 2491 9183 1312 1208 6903 5757 7331 1919 9680
```

A sister telegram of the same day to the same command, dispatch 7264/III (cat. 7060, p. 79), is read in part in CypherSolver's `kodst1920` target: the Ukrainian Front orders the defence of Równe until the arrival of the 1st and 18th divisions.

## 2. Code and digit order

Kod St I is a four-figure code. Each sheet uses its own substitution of the ten digits; the substituted group is a frame unit standing for a word, stem, ending, syllable, number or sign. Vander Galien's CypherSolver target `kodst1920` (PR #1926) publishes the key, the frame counts and a fitting program. The fit test scores all 10! orders and compares the best with ten controls in which the digits inside each group are shuffled; the pass rule is a margin of at least 12 and at least 15 above the best control.

| Test | Result |
|---|---|
| Best order | **0632741859** |
| Score, margin over the second order | 30.5, 16.2 |
| Best of 10 shuffled controls | 7.6 (real text 22.9 above) |
| Same test with this telegram's units removed from the frame counts | same order; margin 12.8; 24.5 above the best control |
| Published orders | not among them |

## 3. Reading

| # | Group | Unit | Value | Source |
|---|---|---|---|---|
| 1 | 4320 | 7230 | natychmiast | key |
| 2 | 4410 | 7760 | ⟨…⟩ | – |
| 3 | 8174 | 5687 | pod | key |
| 4 | 3821 | 2536 | równo | key |
| 5 | 7606 | 8101 | · (ending or stop) | key |
| 6 | 9780 | 9850 | celem | key |
| 7 | 7950 | 8940 | [przesła-] | conjecture |
| 8 | 9408 | 9705 | nia | key |
| 9 | 0059 | 0049 | je | key |
| 10 | 2449 | 3779 | j | key |
| 11 | 7229 | 8339 | [walcząc-] | conjecture |
| 12 | 9114 | 9667 | m | key |
| 13 | 8221 | 5336 | oddział- | key |
| 14 | 1472 | 6783 | om | key |
| 15 | 2491 | 3796 | . | key |
| 16 | 9183 | 9652 | naczdow | key |
| 17 | 1312 | 6263 | / | key |
| 18 | 1208 | 6305 | 3 | key |
| 19 | 6903 | 1902 | sta | key |
| 20 | 5757 | 4848 | chi | supported by the name |
| 21 | 7331 | 8226 | e | key |
| 22 | 1919 | 6969 | wicz | key |
| 23 | 9680 | 9150 | pułkownik | key |

**Text:**

> Natychmiast ⟨…⟩ pod Równo, celem [przesła]nia jej [walcząc]ym oddziałom. Naczdow/3 Sta[chi]ewicz, pułkownik.

**Translation:** “Immediately ⟨…⟩ to Równe, in order to [send] it to its [fighting] units. Supreme Command, Department III, Stachiewicz, Colonel.”

*Pod Równo* (“towards, near Równe”) uses the key's unit *równo*, attested in 7060 and 6442; the town was then often written Równo. *Jej* (“its”, feminine) most simply refers to the Second Army (*armja*, feminine) as addressee: “to its units”.

**Count** (13 words): 9 read with the published key (69.2%); 10 with *Stachiewicz* (76.9%); 12 with the two conjectures (92.3%); 1 unread (unit 7760).

## 4. The open and proposed units

- **4848 = *chi*** (supported). *Sta-⟨4848⟩-e-wicz*, signing for Naczdow/3, can only be Stachiewicz: Col. Julian Stachiewicz headed Oddział III of the Supreme Command from March to August 1920. *Stankiewicz* is the only other spelling that fits the units, but no such head of Department III is known. The unit has no other readable place.
- **8940 = *przesła-*** (conjecture). It is a stem in *-a* that takes *-ny*, *-na* and *-nia*: “na telegram [8940]ny do Gdańska” (cat. 6584); “depesza … została [8940] na Oddział 2” (page test 9268, margin 83). *Przesła-* and *odda-* fit all three places and have no unit in the key; *przekazania* already has its own unit (3314), and *wysłana* is spelled in pieces elsewhere.
- **8339 = *walcząc-*** (conjecture). An adjective stem before the bare ending *m* (dative plural, as in *polsk m*, *wojskow m*): *walczącym oddziałom* (“to the fighting units”). *Podległym* and *sąsiednim* fit as well. No other place.
- **7760** (not read). It occurs in no other decoded text or page test (237 page tests were decoded under their recorded orders and under all 281 published sheet orders). After *natychmiast* a verb stands in 15 of 33 places in the corpus; but *przesłania jej* then needs an object, so a feminine noun (for example *amunicję*, *brygadę*) is as likely.

## 5. Context

On 3 July 1920 the Ukrainian Front ordered Równe held until the 1st and 18th divisions arrived, and sent the 1st Legion Infantry Division by forced march through Ludwipol to Tuczyn and Równe (Biernacki). Cat. 7060 of 4 July passes on that defence order. No. 7061, sent the same day by the Supreme Command's Operations Department, directs something “immediately” to Równe for the army's units; the missing word would say what.

## 6. What is not settled

1. Unit 7760.
2. The exact stems of 8940 and 8339.
3. No clear-text draft was found in I.301.8.647, parts 1 and 2, and no second copy in 640/4, pp. 50–63 and 76–89.

## 7. Check

`check.py` in the data package recomputes the digit-order search, both controls, the decoding and the word count from a CypherSolver clone: `python3 -I check.py /path/to/cyphersolver`. The output (`check_output.txt`) was made at CypherSolver commit 7ddff14; key and fit program are unchanged at 97762a1 (28 December 2026).

## Credits and prior work

The code, frame counts and fitting program are Craig Vander Galien's (CypherSolver target `kodst1920`, PR #1926). The catalogue and page link are Dan Bourdeau's CypherSolver. Searches of CypherSolver (files at 97762a1, issues and pull requests), other public repositories, Zenodo, the AI Decipherment Register and the web found no reading of this telegram (28 December 2026); the key's notes do not cite this page.

## References

- Biernacki. “The Battle of Równe 2–9 July 1920” (English translation), https://www.pygmywars.com/rcw/history/konarmia_ukraine/biernacki.pdf.
- Bourdeau, D. *CypherSolver*, catalogue nos. 7060 and 7061, https://cyphersolver.com/solve/7061.html; https://github.com/dbourdeau/cyphersolver.
- CAW-WBH, Warsaw, I.301.8.640, part 4 (digitised file).
- Vander Galien, C. Kod St I key and frame counts, CypherSolver `targets/kodst1920` (PR #1926).
- “Julian Stachiewicz”, *Wikipedia, wolna encyklopedia* (accessed 28 December 2026).
