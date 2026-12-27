---
title: "\"Нам крайне необходим Кричевский\": the full text of the Soviet SWET cipher radiogram relayed as Polish no. 180, Berlin to Moscow, 16 June 1921, to Litvinov, on Iordansky, Krichevsky and a Doctor Kern alias Klein (CAW-WBH I.301.8.660/5, pp. 67–68; CypherSolver catalogue 6672)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 27 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

A Soviet radiogram in the SWET cipher, sent from Berlin to Moscow on 16 June 1921, survives in one handwritten Polish reception in the Central Military Archive, Warsaw (CAW-WBH I.301.8.660, part 5, PDF pp. 67–68), under the Polish relay number 180. CypherSolver lists it as catalogue 6672.

**This is not a first decipherment.** On 21 December 2026 D. Oranchak recovered the column order for indicator 020 (width 29) by search on another dispatch, applied it to this message, marked it read and gave a short summary of its content. The same order was found again, independently, in the present work. What is new here is the **full Russian text, word by word**, from a transcription collated against the scan, with every number recounted by a script.

With the SWET table recovered by Craig Vander Galien and Order 020, **66 of 78 words come out of the table letter for letter (84.6%)**. Eleven more are restored from sense, each with a garble in one or two cipher pairs, and one short fragment is unread. None of 999 shuffled versions of the message and none of 999 random 29-column orders comes near the real score.

The message is addressed to Litvinov. Iordansky cannot come and wants to fight the Finnish government to be left in Helsingfors; the senders therefore urgently need Krichevsky and ask that he be seconded to them as editor of *Novy Mir*. A second paragraph answers Moscow's no. 255 and supplements the senders' no. 479: a Doctor Kern, alias Janus, Klein, says he was sent abroad by Rakovsky on a secret assignment and is now returning; there is no evidence about him, hence the enquiry.

# 1. The copy

One Polish reception, in pencil, on two sheets (PDF p. 67, lower half, and p. 68; WBH folios 626–627). The heading reads "No 180 Berlin w 150. 16/6 11,30 h. Tschitscherin Moskau. Swet:".

- The sheet holds **139 groups**: the opener 28640, five counters (00025 to 00125, after every 25 groups, the opener counting in the first block) and **133 body groups**.
- The fourth counter is written so that it can be taken for 90160; it stands exactly where 00100 belongs and is read as the counter.
- Five groups were checked again on the scan after a first transcription, and corrected: 63567 → 63367, 82604 → 82004, 60963 → 60965, 93110 → 33110, and 92987 → **92984**. The last correction follows D. Oranchak's independent transcription of the same sheet (his `swet_open/transcripts/6672.txt`); the final digit is a crossed 4. It makes the name Керн, set off by the name marks like the other names in the text.
- Oranchak's transcription differs from the one used here in two other groups: 69507 for 69504 (body group 6) and 96289 for 95289. Decoded, each spoils a word (литвинову, приехать); neither is taken.

No image is reproduced here.

# 2. Indicators and key

By the published SWET routine, the third digits of body groups 1–10 and the two groups before the last give the indicators. Both ends agree: **order 020, length 644**.

- The body yields **645 digits** once the third digits of groups 1–10 and the two late indicator groups are removed. With length 644 the fill is 1, leaving 322 pairs.
- **Order 020** (width 29), as the transmitted digits fill the columns (column numbers from 0):

> 1 6 24 2 5 8 13 0 10 17 23 9 18 28 21 22 20 25 7 12 3 11 14 16 15 4 19 27 26

- **Source.** D. Oranchak, `new_orders.tsv`, entry "new 020 (9069)", found by search on catalogue 9069; his page of 21 December 2026 applies it to 6672 and lists the message as read. The author found the same order by search on 6672 without knowing this, which confirms it.
- **Table.** CypherSolver `targets/swet1921/key.tsv`, the SWET table recovered by Craig Vander Galien, used unchanged.

# 3. Text

The decrypted letter stream is given in `decryption.txt`; the name marks of the table appear there as `"`. In the reading below, square brackets mark words restored from sense and […] marks a fragment not read.

> Литвинову. [Иорданский] не может [приехать] и желает повести борьбу с финпра за оставление его в Гельсингфорсе […]. Ввиду [этого] нам [крайне] необходим Кричевский. Убедительно просим откомандировать его в наше распоряжение в качестве редактора Нового [мира]. Абзац. Ваш номер два пять пять. Дополнение к нашей четыре семь девять. Доктор Керн он же Янус Клейн был по его [словам] командирован за [границу] Раковским с секретным поручением и [сейчас] после его исполнения [возвращается] обратно. Доказательств [о] [нём] никаких нет поэтому запрашиваем.

> "To Litvinov. Iordansky cannot come and wishes to fight the Finnish government to be left in Helsingfors. In view of this we urgently need Krichevsky. We earnestly request that he be seconded to us as editor of *Novy Mir*. Paragraph. Your number 255. Supplement to our 479. Doctor Kern, alias Janus, Klein, was, by his own account, sent abroad by Rakovsky on a secret assignment and is now returning after carrying it out. There is no evidence about him, so we are enquiring."

**Count** (`words.tsv`): 78 words, the numbers spelled out as words.

- **66 literal (84.6%).**
- 11 restored: Иорданский (иопданскииш), приехать (привихать), этого (етота), крайне (ктеине), мира (тира), словам (спевам), границу (гращцу), сейчас (сеибс), возвращается (возвращамеся), о нём (об него).
- 1 unread: the fragment "ся" after Гельсингфорсе.
- Spellings without й or with е for э (кричевскии, клеин, нашеи, поетому) are counted as literal: the table has no separate letters for them.

**Notes.**

- The garbles fall in groups written clearly on the sheet, so they were made in reception, not in transcription. Group 12, written 997(5/8)4 with an overstrike, would give Иорданский and приехать exactly if read 00754; that contradicts the sheet, so both words stay restored.
- "Финпра" is the telegraphic abbreviation for the Finnish government (финляндское правительство). "Новый мир" is probably the Russian-language Soviet paper of that name in Berlin; the decryption has "новоготира", one pair from "нового мира".
- Who the senders were is not stated in the text; the Polish heading addresses the radiogram to Chicherin, and the text to Litvinov. Iordansky may be the journalist and later diplomat N. I. Iordansky, but the text gives only the surname; Krichevsky and Doctor Kern alias Janus Klein are not identified here. Nos. 255 and 479 have not been found.

# 4. Controls

All are recounted by `check.py` with fixed seeds.

- **Shuffled bodies.** With Order 020 fixed, none of 999 shuffled versions of the body reaches the real score of 1.075. The best is 0.190.
- **Random orders.** On the real stream, none of 999 random 29-column orders reaches 1.075. The best is 0.120.

The score is a letter-trigram model built from CypherSolver's SWET texts (`targets/swet1921/texts/*/ru.txt`).

# 5. Limits

- One reader made the transcription and the reading; Oranchak's transcription was used as a second reading of the sheet only where noted in section 1.
- The restorations are from sense. Two of them (о нём) could also be read "об нём".
- Print editions (DVP SSSR IV) and Russian archives were not searched for a clear copy.

# 6. Data

The data file holds the collated transcription, `key.json` (order, length, fill, sources), `decryption.txt`, the word list, and `check.py` with its output. `check.py` recounts every number above from a clone of CypherSolver. The SWET table itself is not copied.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 5, PDF pp. 67–68. Scan: <https://web.archive.org/web/20200703135346/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=67>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver> (MIT licence), commit bee4d18c4, 27 December 2026: catalogue entry 6672; `targets/swet1921` (SWET table recovered by Craig Vander Galien, `key.tsv`; indicator rows `decimal.txt`; texts used for the score).
- D. Oranchak, "CypherSolver 6254 radiogram", §12 "The other open SWET entries", updated 21 December 2026: <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen>; data in <https://github.com/doranchak/misc-crypto-mysteries> (commit dbacf13), `cyphersolver-6254-radiogram/swet_open/new_orders.tsv` and `transcripts/6672.txt`.
