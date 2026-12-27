---
title: "The Berlin SWET cipher radiogram no. 288 to Chicherin, 23 April 1921: decoded with Order 077 but read only in part (CAW-WBH I.301.8.660/4, p. 28). A partial result"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Note v1 (partial result), 27 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Summary

The Berlin SWET radiogram no. 288 to Chicherin, 23 April 1921 (CypherSolver catalogue 6451), survives in one Polish reception: CAW-WBH I.301.8.660, part 4, PDF p. 28.

**What is settled.** Its indicators name Order 077 (23 columns) and 404 digits. With the SWET table recovered by Craig Vander Galien and Order 077, which is held in CypherSolver and was published by D. Oranchak, the message decodes to Russian. The order is clearly right: none of 999 shuffled versions, and none of 999 random orders, reaches the real score.

**What is not.** The single copy is too corrupt to read. Only **8 of 50 words are exact (16%)**; 17 more can be restored with doubt (50% in all), and 25 are lost.

This note records the decode, the framing and the checks, so that a second copy, if one is found, can be read at once. It is a partial result, not a reading.

# 1. The copy and its framing

- **The copy.** A Poznań reception, received 26 April 1921: "funkspruch 288 vom 23 april 1921", opener 28460. It has 84 groups including counters; the typist repeated two groups and struck them out.
- **Counters.** They stand at groups 26, 47 and 73. Exactly **5 groups are lost** between 00025 and 00050. That leaves 80 body groups.
- **Indicators.** By the published SWET routine they read a = 077, c = 404, e = 404, b = 377. In this pattern b should repeat the order code. The scan clearly shows "82687" for the group that carries it, so the copy itself has reception errors.
- **Length.** With the 5 lost groups restored as blanks, the stream has 405 digits: payload 404, fill 1.
- **Where the gap goes.** Placing the blank groups at each possible group boundary, the best is before body group 31 (score 0.400), next one group later (0.386).

The transcription was made twice, once independently, and the two agree digit for digit. No image is reproduced here.

# 2. Decode

Order 077 (CypherSolver `targets/lutovinov1921no349`; D. Oranchak, 21 December 2026), as the transmitted blocks fill the grid:

> 5 11 0 19 12 7 9 21 15 14 2 4 6 10 16 8 18 3 20 13 17 22 1

Literal decode (`_` marks a pair lost in the gap or across it; `?` an unread cell):

| `нарвемтру_мыниотстс.жевиду_беригнаниягеобма_кимверавительством__`
| `т?до.пролеупос_лакрадиолскл__итесношифрован_е.лоредитынаш__комин`
| `ысиинасясходе_об"даифвсрочно__ря?кеперевести_выешисегоднявыех_лч`
| `ениобетвельвмос_вусрамиспортсро_мунпимвсосотвеш_стиюсятичеловек.`
| `н_.еииннивятьчет_ре.реероровслои`

**Words that can be made out** (`words.tsv`):

- *Literal:* радио, на, в, срочно, перевести, сегодня, в, человек.
- *With doubt:* [нарком]труд(?), [пр]авительством, шифрован[ное], [к]редиты, [ком]иссии, [ра]сходе, выех[ал], в Мос[к]ву, спорт…, [в] со[о]тветствии, […де]сяти, [де]вять, чет[ы]ре.

The message seems to concern credits or expenses, something "to transfer urgently", someone who "left today for Moscow" and a number of people ("…десяти человек"). That is an impression from fragments, not a reading.

**Count.** 50 words: **8 literal (16%)**; 17 doubtful or restored (50% with them); 25 holes.

# 3. Checks

All are recounted by `check.py`, with fixed random seeds.

- **Shuffled bodies.** With Order 077 fixed, none of 999 shuffled versions of the body reaches 0.400. The best is 0.103.
- **Random orders.** None of 999 random 23-column orders reaches 0.400. The best is 0.100.
- **Other faults tested, none adopted.** None of these beat the same change made on shuffled bodies:
  - one digit dropped and one inserted, or an extra digit;
  - grid faults;
  - moving or swapping single groups;
  - about 3,400 single-digit changes;
  - a 4-gram polish of the order (one 3-column change, 0.374 → 0.431).

The garble is therefore not one framing fault. It fits many reception errors spread through the copy, roughly one digit in twenty.

# 4. Search for a second copy

- **Warsaw part 4 (I.301.8.660/4):** every page header of pp. 1–129 viewed. Repeats of nos. 263 and 271 were found there (pp. 93–95 and 74–75), but no repeat of 288. Pages 130–140 were not available.
- **Warsaw parts 5 and 1:**
  - every header of part 5 pp. 1–140 viewed; it runs from mid-May 1921, with 1920 material;
  - typed pages of part 1 searched by machine reading of the digit groups, with no match;
  - handwritten pages of part 1 not viewed.
- **NARA M316 (US receptions):** checked frames 041-0784–0802, 0875–0973, 1051–1081, every tenth of 0910–1090, and 042-0001–0262. The film has Berlin nos. 289–291 of 23 April (042-0244–0248), but not 286 or 288. Frames 041-0974–1050 and 1082–1100 were not reached.
- **CAW I.301.8.631/1, p. 82** is indexed for 288. But the same page is indexed for 15 dispatches of April–July, so it is probably a register page. It was not obtained.

# 5. Status

Decoded, not read. The order, length and framing are settled; the text needs a second reception. If one is found, `check.py` and `key.json` give everything needed to decode it.

# Data

`transcription_CAW_660-4_p28.txt`, `key.json`, `reading_literal.txt`, `words.tsv`, `check.py` (run `python3 check.py /path/to/cyphersolver`) and `check_output.txt`. The table is CypherSolver's `targets/swet1921/key.tsv`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 4, PDF p. 28: <https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=28>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver> (MIT licence):
  - catalogue entry 6451;
  - `targets/swet1921`: the SWET table recovered by Craig Vander Galien, and the indicator rows;
  - `targets/lutovinov1921no349`: Order 077.
- D. Oranchak, "CypherSolver 6254 radiogram", section "The other open SWET entries", 21 December 2026: <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen>.
