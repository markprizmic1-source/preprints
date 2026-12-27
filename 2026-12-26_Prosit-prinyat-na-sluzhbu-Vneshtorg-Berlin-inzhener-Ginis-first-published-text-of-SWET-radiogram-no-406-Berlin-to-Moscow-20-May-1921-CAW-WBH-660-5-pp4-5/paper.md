---
title: "\"Просит принять на службу Внешторг Берлин инженер Гинис\": the first published text of the Soviet SWET cipher radiogram no. 406, Berlin to Moscow, 20 May 1921 (CAW-WBH I.301.8.660/5, pp. 4–5; CypherSolver catalogue 6535)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 26 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 20 May 1921 the Soviet mission in Berlin sent Georgy Chicherin a cipher radiogram numbered 406. Polish radio intelligence took it down; the copy is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 5, PDF pp. 4–5). It is a SWET radiogram: a fixed Russian two-digit substitution table, followed by a columnar transposition whose order changes from message to message and is named by indicator digits hidden in the text.

**Priority.** David Oranchak identified this message and its column order and published a one-sentence summary of it on 21 December 2026, in section 12 of his report on CypherSolver catalogue 6254 (see section 2). The order used here is his. **This paper is not a first decipherment.** It gives what has not been published before: the Russian text, read from a transcription checked against the scan, with a word count, the controls, and a script that recounts every number.

The message is a personnel request. Engineer Lev Petrovich Ginis asks to be taken on at Vneshtorg (the Soviet trade mission) in Berlin. He states that he was head of the trade department of the Baku economic council (совнархоз), and that its former chairman, Solovyov, knows him. Because of the great need for staff, the sender asks Moscow to check and report urgently whether he may take Ginis on as an engineer. The signature in the cipher text is **Stomonyakov** (Boris Stomonyakov, head of the Soviet trade mission in Berlin). The Polish clear heading gives Lutovinov.

**33 of the 47 words are exact (70.2%).** 13 more are clear but restored, and one short stretch is unread. Under the order, the text scores 0.623 on a Russian letter model. None of 999 shuffled versions of the message reaches it (best 0.159). Of the 69 column orders held in CypherSolver, only this one gives Russian.

# 1. The copy

A Polish reception form of the Toruń radio station (pencilled file number 3501), two sheets.

- **Heading:** "w 275 berlin w 97 21 – tschitscherin moskau funksprüch nummer 406 vo 20 mai 1921 swet".
- **Closing:** "lütowinow ar."
- **Contents:** the opener 80626, 82 body groups, and three service counters (00025, 00050 and one written "0075").
- **Gaps:** in five groups the copyist left a gap or a short group ("275·0", "2·280", "475", "754?9" and "1899"). These digits are masked in the transcription.

The transcription (`transcription.txt`) was made from the clean 300 dpi page images inside the archive's PDF, below its watermark layer. One group was settled on the scan: the sheet's "7549", with a mark, has a legible 4 in third place (754?9).

Following the published SWET routine, the third digit of body groups 1–10 and the two groups before the last carry the indicators:

- early indicators **072** and **387**;
- late indicators **386** and **073**.

So the length is 386 digits, and the payload of 390 digits ends in 4 digits of fill. The order number reads 073 at the end and 072 at the start, one digit apart.

No image is reproduced here.

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table. CypherSolver (Dan Bourdeau and contributors) edits it with 116 dispatches and a bank of column orders (`targets/swet1921`). The table is used here unchanged.
- **The order.** The 20-column order needed here is not in the `swet1921` bank under 073, which there names a 23-column order. A 20-column order labelled 073a is held in CypherSolver's `targets/kametsky1921no506/key.json` (no. 506, 11 June 1921). That folder says the order matches one David Oranchak published on 21 December 2026. In his report Oranchak calls it "new 073 (9012+9150)".
- **This message.** David Oranchak, "cyphersolver 6254 radiogram", §12, "The other open SWET entries (update of 21 December 2026)", <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>, table row 6535:
  - status: "read (bank order)"; indicators "072/387 · 386/073";
  - summary: "Asks to take on at Vneshtorg Berlin engineer Ginis Lev Petrovich, formerly head of the trade department of the Baku Sovnarkhoz, known to its former chairman Solovyov; given the staff shortage, check and report urgently. Stomonyakov."
  - Russian text: none.
  - His report says that its transcripts were made by AI sub-agents and that "nobody has checked them against the scans".
  - His transcript of no. 406 (`swet_open/transcripts/6535.txt`) and mine were made separately. I found his page only when checking prior art before this paper; my transcription and reading were already done.
- **Other searches,** 26–27 December 2026, ending 00:53 UTC: no Russian text of this message in
  - CypherSolver's files (commit bd9239e28), issues and pull requests; the catalogue lists 6535 as "open";
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab and JOPPA5/hcsolve;
  - GitHub code search, Zenodo and the web.
- **Print.** *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), was searched and does not print this message. Neither does A. Nowak's study of Kopp's reports (2025). *Sovetsko-germanskie otnosheniia*, vol. II, was not searched. A second reception was looked for and not found:
  - CAW I.301.8.660 parts 1, 3 and 4 (all pages);
  - NARA RG 59, M316, rolls 42 (frames 600–1300) and 43 (frames 1–900): 1,622 frames, searched by OCR and group matching.

# 3. The order

Under the frozen table, every column order held in CypherSolver was applied with fills of 0–4 digits (69 distinct orders; `check.py`). Order 073a with fill 4 scores **0.623**; the next best order scores 0.089. The score is the mean log-probability gain per letter of a Russian trigram model built from the CypherSolver SWET readings.

As a control, the 82 body groups were shuffled 999 times and read under the same order and length. **None** reached the real score (best 0.159, mean −0.126).

The order is 20 columns wide; 386 = 20 × 19 + 6, so six columns are 20 digits long and fourteen are 19.

# 4. The text

As decoded (`reading_literal.txt`; ? marks a pair with a masked digit):

> проситпр?нятьнаслужбувнешкаргберлининженергинислевпетровичоспвеявляячтоселзаведующимтор?тделомсовнаипизавбакуичтоегохорошвзнаетбывшиип?дседательсовнархозабакусоловьев.в?дубольшвинуждсевперсонашпрошупроверитьисрочносообщи?могуливзятьгинисаинженеромвовнешторгберлинствмоня?в

Read (word division and capitals are editorial; [ ] marks a restored word or letters, […] an unread stretch):

> Просит [принять] на службу [Внешторг] Берлин инженер Гинис Лев Петрович, […] что [был] заведующим торг[овым] отделом [совнархоза] Баку и что его [хорошо] знает бывший [председатель] совнархоза Баку Соловьев. [Ввиду] [большой] [нужды] в [персонале] прошу проверить и срочно [сообщить], могу ли взять Гиниса инженером во Внешторг Берлин. [Стомоняков].

> "Engineer Lev Petrovich Ginis asks to be taken into service at Vneshtorg Berlin, […] that he was head of the trade department of the Baku economic council and that the former chairman of the Baku economic council, Solovyov, knows him well. In view of the great need for staff, I ask you to check and report urgently whether I may take Ginis on as an engineer at Vneshtorg Berlin. Stomonyakov."

**Count** (`words.tsv`): **47 words**, of which:

- **33 literal (70.2%)**;
- **13 restored**;
- **1 unread** (*оспвеявляя*, perhaps a participle such as *заявляя*, "stating").

The restorations fall into two kinds:

- **Five** fall on digits the copyist left out: принять, торг[овым], председатель, ввиду, сообщить. The digits each word needs would fill the gaps: 47561 for "475", 24280 for "2·280", 75409 for "754?9", 18999 for "1899", 27550 for "275·0". These remain restorations, because the digits are not on the sheet.
- **Eight** need a legible digit to be wrong: Внешторг, был, совнархоза, хорошо, большой, нужды, персонале, Стомоняков.
  - Three of these words have в (47) where о (46) is needed.
  - Three faults draw on the same two groups ("67387 77107"), which may have been received badly.

# 5. Notes

- **The sender.** The cipher signature *ствмоня?в* reads Стомоняков with one restored letter. Boris S. Stomonyakov was then the Soviet trade representative in Berlin; *DVP* IV prints his agreement with HAPAG of May 1921. The Polish heading's "lütowinow" is the outer address of the mission's traffic, as in other SWET receptions.
- **Ginis and Solovyov.** I have not identified engineer L. P. Ginis or the Baku Solovyov in other sources. The message gives only what Ginis said of himself.
- **A single copy.** No second reception was found (section 2). The unread stretch and the eight faulty words cannot be checked against another copy.

# 6. Limits

- One reader made the transcription and the reading. My transcription and Oranchak's were made separately, but nobody has compared them figure by figure.
- The order is Oranchak's (section 2). It was not recovered here.
- The control tests the order and the transcription as a whole; it does not prove each word.
- *Sovetsko-germanskie otnosheniia* II and the Moscow originals were not consulted.

# 7. Data

The data file holds:

- the transcription and the key (order, length, fill, framing);
- the decoded text and the word list;
- a script that recounts every number above from a clone of CypherSolver (`check.py`, with its output).

The SWET table itself is not copied. It is CypherSolver's `targets/swet1921/key.tsv`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 5, PDF pp. 4–5. Scan: <https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=4>.
- D. Oranchak, "cyphersolver 6254 radiogram" (report of 19 December 2026, updated 21 December 2026), §12 and table `swet_open`, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; CypherSolver issue #3005 (21 December 2026).
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entry 6535; `targets/swet1921` (SWET table recovered by Craig Vander Galien); `targets/kametsky1921no506/key.json` (Order 073a); commit bd9239e28, 26 December 2026. MIT licence.
- *Dokumenty vneshnei politiki SSSR*, vol. IV (Moscow, 1960), <https://dvp.sssr.su/IV.pdf>.
- A. Nowak, "The Road to Rapallo: Germany in the Soviet Russia's Policy in the Light of Viktor L. Kopp's Reports for Georgy V. Chicherin from 1920–1921", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60/3 (2025), 99–132.
- National Archives (NARA), RG 59, Central Decimal File 861.00, microfilm M316, rolls 42–43.
