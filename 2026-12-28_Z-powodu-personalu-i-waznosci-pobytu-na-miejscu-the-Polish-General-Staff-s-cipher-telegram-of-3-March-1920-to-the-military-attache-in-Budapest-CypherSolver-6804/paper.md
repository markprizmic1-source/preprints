---
title: "„Z powodu … personalu i ważności pobytu na miejscu”: a Polish General Staff cipher telegram to the military attaché in Budapest, 3 March 1920 (Kod St I, Ew/4 Nr 8553/II; CAW-WBH I.301.8.652, part 2, p. 61; CypherSolver 6804)"
author: "Mark Vladimir Prizmic (Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029)"
date: "1 January 2027 · working paper, version 3"
---

## Abstract

CypherSolver catalogue no. 6804 is a four-figure Hughes telegram from Department II of the Polish Supreme Command (register Ew/4 Nr 8553/II) to the Polish military attaché in Budapest, dated 3 March 1920. It is kept in the Central Military Archive, Warsaw (CAW-WBH), I.301.8.652, part 2, p. 61, as a typed copy with the Hughes tape pasted on the same sheet; the two give the same 28 groups. The telegram is in the staff code Kod St I. A search of all 3,628,800 digit orders against the published frame counts gives one order, 2970841536, with a margin of 21.3 over the next order and 30.2 over the best of ten shuffled controls. It is the published order of cat. 6797, part 2, another telegram of the same office to the same attaché (15 February 1920). With Craig Vander Galien's published key, 16 of the 21 words are read; with two values proposed here from their other places, 18 (85.7%). The telegram answers the attaché's telegram of 25 February and reads, with two words conjectured: *“On your no. … of 25 February it is communicated that, owing to [lack of] staff and the importance of [your] presence on the spot, [you] are to [remain].”* Together with cat. 6805 (8562/II, 27 February 1920), which deals with the attaché's intended recall, it appears to stop that recall. This is not a first decipherment: notes in the published key quote two phrases of this telegram. As far as checked, no text or translation of it was found.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The reading by George Lasry is credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 07:52 UTC. No earlier dated reading of this telegram is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has a reading of it. For this telegram his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication.

## 1. The document

- **Archive:** CAW-WBH, Naczelne Dowództwo WP, Oddział II, I.301.8.652, part 2, PDF page 61 (the digitised file is linked from the CypherSolver catalogue page for no. 6804).
- **Heading:** Ew/4 Nr 8553/II, 3 March 1920, to the Polish military attaché, Budapest. Indicator group 3595 (not counted as text).
- **Groups** (typed copy; the pasted Hughes tape agrees group for group):

```
3308 7563 3067 1646 5010 4050 2361 3955 8000 9128 1704 8921 0207 0182
2252 8600 5829 3943 6686 8424 1568 6785 6804 5224 4430 3680 4464 2804
```

The groups were read at full size from the scan. No group is damaged.

## 2. Code and digit order

Kod St I is a four-figure code. Each telegram sheet uses its own substitution of the ten digits, so a cipher group becomes a frame unit by replacing each digit; the unit stands for a word, stem, ending, syllable, number or sign. Vander Galien's CypherSolver target `kodst1920` (PR #1926) publishes the key (`key.tsv`), the frame counts and a fitting program (`fit.py`).

The fit test scores all 10! orders against the frame counts and compares the best with ten controls in which the digits inside each group are shuffled. The pass rule used for this file of telegrams is a margin of at least 12 and at least 15 above the best control.

| Test | Result |
|---|---|
| Best order | **2970841536** |
| Score, margin over the second order | 29.0, 21.3 |
| Best of 10 shuffled controls | −1.2 (real text 30.2 above) |
| Same test with this telegram's own units removed from the frame counts | same order; margin 16.3; 23.6 above the best control |
| Published orders | identical to the order of cat. 6797, part 2 (Ew/4 Nr 6802/II, Budapest, 15 February 1920; `kodst1920/sheet_keys.tsv`) |

The second line rules out the order being found only because the telegram's own units were counted into the frame. The identity with 6797, part 2, found without using it, is independent confirmation.

## 3. Reading

Under order 2970841536 the 28 groups give the units below. “key” = value in the published `key.tsv`; “prop.” = agp1p7's proposal 3222 = *uje* (CypherSolver PR #3597); “new” = proposed in section 4; ⟨…⟩ = no value.

| # | Group | Unit | Value | Source |
|---|---|---|---|---|
| 1 | 3308 | 0023 | na tamt. nr | key |
| 2 | 7563 | 5410 | ⟨number⟩ | – |
| 3 | 3067 | 0215 | ⟨number or series mark⟩ | – |
| 4 | 1646 | 9181 | z | key |
| 5 | 5010 | 4292 | 25 | key |
| 6 | 4050 | 8242 | lutego | key |
| 7 | 2361 | 7019 | komunikow- | key |
| 8 | 3955 | 0644 | ^7 (keep 7 letters) | key |
| 9 | 8000 | 3222 | uje | prop. |
| 10 | 9128 | 6973 | się | key |
| 11 | 1704 | 9528 | że | new |
| 12 | 8921 | 3679 | z | key |
| 13 | 0207 | 2725 | powod- | key |
| 14 | 0182 | 2937 | u | key |
| 15 | 2252 | 7747 | [brak-] | new, conjecture |
| 16 | 8600 | 3122 | · (case ending) | key |
| 17 | 5829 | 4376 | personal- | new |
| 18 | 3943 | 0680 | u | key |
| 19 | 6686 | 1131 | i | key |
| 20 | 8424 | 3878 | ważn- | key |
| 21 | 1568 | 9413 | ości | key |
| 22 | 6785 | 1534 | pobyt- | key |
| 23 | 6804 | 1328 | u | key |
| 24 | 5224 | 4778 | na | key |
| 25 | 4430 | 8802 | miejsc- | key |
| 26 | 3680 | 0132 | u | key |
| 27 | 4464 | 8818 | należy | key |
| 28 | 2804 | 7328 | [pozostać] | new, conjecture |

**Text** (square brackets = conjecture):

> Na tamt. nr ⟨…⟩ z 25 lutego komunikuje się, że z powodu [braku] personalu i ważności pobytu na miejscu należy [pozostać].

**Translation:** “On your no. ⟨…⟩ of 25 February it is communicated that, owing to [lack of] staff and the importance of [your] presence on the spot, [you] are to [remain].”

**Count** (21 words; *na tamt. nr* counted as three): 16 read with the published key (76.2%); 18 with the two supported values *że* and *personalu* (85.7%); 20 with the two conjectures (95.2%); 1 unread (the number of the attaché's telegram). *Komunikuje* uses agp1p7's proposal 3222 = *uje*.

## 4. Values proposed here

Each was found by searching about 610 decoded Kod St I streams (the `kodst1920` and `kodst1920b` texts, the page tests of the December 2026 audit, and sister telegrams) for every place of the unit.

- **9528 = *że*** (supported). “komunikuje się [że] wojska polskie” (6289); “donoszą również [że] rząd rumuński zgodził się” (7057); “na tym [że]” (6414, part 2); “jednak[że] ma się …” (6294), which excludes a colon and *iż*; “rozkaz został wydany, [że] korespondencja tym szyfrem …” (page test 9261, p. 127).
- **4376 = *personal-*** (supported), the 1920 spelling of *personel*: “z obsadą [personal]ną” (6324, locomotives with their crew; *obsad-* is unit 4711 cut to five letters); “… MSWojsk … [Personal]. nr 15” (6726, the Personnel Department); “zamiar odwołania: … [personal]u” (6805, Warsaw to the same attaché, 27 February 1920).
- **7747 = *brak-*** (conjecture). It stands between *z powodu* and the case-ending sign 3122, so it is a noun or adjective stem in the genitive. *Braku* gives the best sense but would be a third unit for *brak* (2355 and 4177 exist; about 28% of valued units in the key repeat a value); *szczupłego* (“small”) has no unit and fits as well. Its only other place (page test 9397) has no readable context.
- **7328 = *pozostać*** (conjecture). An infinitive after *należy*; “… ma [7328], zaj…” (page test 9245, 652/2 p. 47) fits *ma pozostać*. *Wrócić* or *przybyć* are grammatically possible but run against the reason given.
- **0215** closes the attaché's own reference numbers in every place: “w odpowiedzi na nr ⟨5095⟩/[0215] z dnia 25/10” (6738), “depeszę nr ⟨5818⟩ [0215] z 10/2” (6790), “na tamtejszy nr ⟨5019⟩/[0215]” (6850), all to or about Budapest. It is probably a series mark such as *At.*; its value is not fixed, so the number is counted as unread.

## 5. Context

The attaché in Budapest from 15 November 1919 was rtm. hr. Albert Wielopolski, with kpt. Franciszek Cechak as his assistant (Varga 2016, docs. 216–231). A letter of 2 March 1920 from Vienna to Wielopolski confirms receipt of “depeszy z dn. 25 ub.m.” (doc. 223), so he did send telegrams on 25 February. A file note of 1 March (doc. 222) concerns his family in Warsaw.

Warsaw's telegram 8562/II of 27 February 1920 (cat. 6805, 652/2 pp. 62–63, read in part in `kodst1920b`) opens with “zamiar odwołania:” (the intended recall) and, as read here, *personalu*. No. 6804, five days later and on the preceding page of the file, answers his telegram of 25 February and gives reasons tied to staff and to the value of his presence in Budapest, ending with an infinitive after *należy*. The simplest reading is that the recall was dropped and the attaché told to stay. This rests on the conjecture *pozostać* and is not confirmed by another source.

## 6. What is not settled

1. The number of the attaché's telegram (units 5410, 0215).
2. *Braku* against *szczupłego* (unit 7747).
3. *Pozostać* (unit 7328).
4. The clear-text drafts of this office for February–March 1920 were not found in I.301.8.647, parts 1 and 2. The attaché's own files (CAW I.303.4, sygn. 7164 and 7749) are not online; they may hold the received copy or the telegram of 25 February.

## 7. Check

The data package has `check.py`, which recomputes the digit-order search, both controls, the decoding and the word count from a CypherSolver clone:

```
python3 -I check.py /path/to/cyphersolver
```

Its output (`check_output.txt`) was made at CypherSolver commit 7ddff14.

## Credits and prior work

The code, frame counts and fitting program are Craig Vander Galien's (CypherSolver target `kodst1920`, PR #1926). His key's notes to units 1534 (*pobyt*) and 8242 (*lutego*) cite this page and quote “-u na miejscu” and “z 25 [lutego]”, so the digit order of this telegram was known to his group by December 2026. Value 3222 = *uje* is agp1p7's (PR #3597). Cat. 6805 and 6797 are read in part in CypherSolver's `kodst1920b`. The catalogue and page links are Dan Bourdeau's CypherSolver. What is new here is the full text, the translation, the count, the values in section 4 and the historical context. Searches of CypherSolver (files, issues and pull requests), other public repositories, Zenodo, the AI Decipherment Register and the web found no published text of this telegram (28 December 2026).

## References

- Bourdeau, D. *CypherSolver*, catalogue no. 6804, https://cyphersolver.com/solve/6804.html; repository https://github.com/dbourdeau/cyphersolver.
- Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (CAW-WBH), Warsaw, I.301.8.652, part 2 (digitised file).
- Vander Galien, C. Kod St I key and frame counts, CypherSolver `targets/kodst1920` (PR #1926).
- Varga, E. L. (ed.). *Dwa bratanki. Dokumenty i materiały do stosunków polsko-węgierskich 1918–1920*, ed. G. Nowik. Warszawa: Naczelna Dyrekcja Archiwów Państwowych, 2016.
