---
title: "\"Оборонительный англо-французский союз, направленный против Соединенных Штатов\": Viktor Kopp's SWET cipher radiogram no. 183 to Chicherin, 5 April 1921, read with a column order recovered from the text alone (CAW-WBH I.301.8.660/4, p. 65, and /1, pp. 66–67)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v2, 27 December 2026 (corrects the statement on Order 014 in v1)
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 5 April 1921 Viktor Kopp, the Soviet representative in Berlin, sent Georgy Chicherin a cipher radiogram numbered 183. Polish radio intelligence took it down twice. Both copies are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 4, PDF p. 65, typed; part 1, PDF pp. 66–67, handwritten). It is a SWET radiogram: a fixed Russian two-digit substitution table, followed by a columnar transposition whose order changes from message to message and is named by indicator digits hidden in the text.

The table is known (recovered by Craig Vander Galien; CypherSolver target `swet1921`). The column order this message names, **Order 014**, was known only in part: David Oranchak published a version of it, marked partial, on 21 December 2026, recovered from another radiogram (no. 614 of 7 July 1921). It was missed in the check for version 1 and was not used here. **I recovered the order from the ciphertext alone: 29 columns, 668 digits.** The two versions agree in 15 of 29 positions. The indicator's length, 668, was used; its order number was not. The recovery method was first tested blind on three messages whose orders are known, and found each order exactly.

With the two copies collated, **66 of the 72 words are exact (91.7%)**; five more are clear but need a one-letter repair, and one short stretch at the start is unread. None of 999 shuffled versions of the message scores as high under the order, and the whole search, run again on 20 shuffled versions, never comes close.

The radiogram reports information "from circles" that during Briand's stay in London before the conference he concluded a **defensive Anglo-French alliance directed against the United States**, "which is overtaking England in naval armaments". Under it France gets a free hand in Germany, and England in Russia and the Near East. Lloyd George's concession to Briand on reparations, France's consent to the Russian–English trade agreement, and France's policy towards Wrangel are said to confirm the report. It ends "to be continued".

To my knowledge this message has not been read or printed before. The limits of that check are given in section 2.

**Version note.** Version 1 (10.5281/zenodo.25671514) said that Order 014 was not known from any other message and that no order 014 existed to try. That was wrong: Oranchak's partial version was missed. Version 2 corrects this. The transcriptions, the order given here, the reading, the count and the controls are unchanged.

# 1. The copies

**A, typed** (part 4, PDF p. 65). A typed sheet; the radiogram stands below the end of a list of exchange rates. It is headed "Moskwa dnia 8/IV godz. 09.55 … Berlin w. 155 … Tchitscherin Moskau … Funkspruch Nr. 183 vom 5 april 1921 swet" and closed "Kopp". It holds 163 groups, which comprise:

- the opener 80462;
- service counters typed 00250, 0050, 00075, 00100 and 00125, for 00025 to 00125;
- an 18-group run, 31521 … 50706, sent twice: once before the first 0050 and again after it, before a second 0050.

The resend differs from the first sending in three groups (71231, 41571, 66401 against 71131, 41771, 63401).

**B, handwritten** (part 1, PDF pp. 66–67). A Polish reception form: "nr 74 berlin w 155 … tshitscherin msk – funkspruch nr 183 vom 5 april 1921 swet", closed "kopp ar". It carries the same resend after 00050, so the repeat was in the transmission, not a typing slip. It lacks ten groups (07024 … 45822, around the counter 00075). A folded slip covers the left edge of p. 67, where the first figure of each line is taken from the line spacing.

**Framing.** The opener is set aside and counts in the first block of 25, as in the other SWET copies. The counters and the resend are removed. That leaves **138 body groups and 670 digits**.

Following the published SWET routine, the third digit of body groups 1–10 and the two groups before the last carry the indicators. They read: early **314** and **668**, late **668** and **014**. So the plaintext length is 668 digits and the last two digits are fill. 314 is not an order number in this system; 014 is.

No image is reproduced here.

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table. CypherSolver (Dan Bourdeau and contributors) edits it with 116 dispatches and a bank of about 75 column orders (`targets/swet1921`, `wires.json`, single-dispatch `key.json` files).
- **Order 014.** David Oranchak published a 29-column order 014 on 21 December 2026 (`swet_open/new_orders.tsv`, "new 014 (9176) partial"), found by a search on no. 614 of 7 July 1921 (CypherSolver catalogue 9176), which he lists as read in part. He lists no. 183 (6455) as not read. His version and the one given here put 15 of the 29 transmitted blocks in the same column, and 18 of the 28 pairs of neighbouring columns are the same. The first published version of the order is his; the version here is the one that reads no. 183. There is no order 014 in CypherSolver's bank, in the other repositories that work on this traffic, or in the SOLNZE material of `prinz-ai/historical-ciphers` (which uses four-digit groups).
- **This message.** The CypherSolver catalogue lists it as no. 6455, "open", with no plaintext located. On 26 December 2026, 21:54–23:17 UTC, I found no reading of it in:
  - CypherSolver's files (commit 75003efb1), issues and pull requests;
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab and JOPPA5/hcsolve;
  - Zenodo and the web.
- **Print.** A. Nowak's study of Kopp's reports to Chicherin, 1920–1921 (*Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60/3, 2025) does not contain this report. *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), and *Sovetsko-germanskie otnosheniia*, vol. II, **were not searched**. Kopp's original reports are in Moscow archives (Nowak cites RGASPI f. 17 for April 1921), so a clear copy may exist there.

# 3. Recovering Order 014

**What is known and what is not.** With the table fixed and the length known (668), the unknown is the column order. With 29 columns, 668 = 29 × 23 + 1: one column has 24 digits and 28 have 23. Which transmitted block is the long one is also unknown, because it shifts where every later block starts.

**Method.** The search uses no letters at first. Each plaintext pair of digits stands in one of 100 cells of the table, and the cells are used very unevenly: in the 116 edited SWET dispatches, 34,000 pairs. Two columns that stand side by side in the grid form pairs on alternate rows (for an odd width, a column pairs with its right neighbour on rows of one parity and with its left neighbour on the other). The steps:

1. List every pattern of long and short blocks (for 29 columns, 29 patterns; for even widths up to 6 million).
2. For each, score how well every block pairs with every other, on the cell frequencies.
3. Find the best chain of columns: an exact pairing for even widths; a beam search over 300,000 partial chains for odd widths.
4. Polish the best chains with a four-letter Russian model (the counts CypherSolver publishes from *Dokumenty vneshnei politiki SSSR*, `dvp.u32.gz`). The polish swaps columns and moves runs of columns.

**Test before use.** Run blind on three edited messages, the method returned each column order exactly:

- no. 360 (26 columns);
- no. 329 (28 columns; 13 million patterns, true order 1.32 against 0.70 for the next);
- no. 680 (23 columns).

**Result.** On no. 183, widths 24, 26, 28 and 30 give nothing (best four-letter score −0.20; a true order scores about 1.1–1.3). At width 29 the pairing score per pair is about twice that of any other width. After polishing, the typed copy scores **1.151** and reads as Russian. The order, as the transmitted blocks are written into the columns (column numbers from 0):

> 10 22 14 1 7 18 26 2 19 27 21 0 16 8 13 17 28 5 24 9 11 12 20 3 23 4 6 25 15

**Controls.**

- The whole search (patterns, beam and polish at width 29) was run on 20 copies of the message with the body groups shuffled. The best of them scores 0.031.
- With the order fixed, none of 999 shuffled bodies reaches the score of the real one on the trigram measure of the recount script (best 0.086 against 1.081).

The search on the real message also scanned widths 19 to 30, which the shuffled runs did not repeat. The gap, 1.151 against 0.031, makes that difference immaterial.

# 4. Collating the two copies

A and B differ in 18 groups (`collation.tsv`). Where the resend in A agrees with B against A's first sending (three groups), that reading is taken. One difference falls on an indicator digit only. For the other 14, the variant that gives the better trigram score under the fixed order is taken: B in 8 cases, A in 6. One of these is a whole-group difference (A 34124, B 50175; B taken). The order was polished again on the collated text and did not change.

# 5. The text

As decoded (`reading_literal.txt`), with the stops of the cipher shown as full stops:

> изкруговаусамтаимеюследующиесведения?вбытнобаьбрианаврондонепередконференциеиимбылзаключеноборонительныианглофранцузсыисоюзнаправленныилиротивсоединенныхштатовобгоняющиханглиювморскихвооружениях.подоговоруфранцияполучаетсвободныерукивгерманииаанглиявроссииипереднеиазии.уступкаллоидджвирджабриануповопросуоконтрибуциизапятаясогласиефранциинаподписаниерусскоанглиискоготорговогодоговораиееполитикапоотношениюкврангелюсчитаютсяфактамиподтверждающимисообщение.прод.след.

Read (word division and capitals are editorial; [word] is a one-letter repair, […] an unread stretch):

> Из кругов […] имею следующие сведения: в [бытность] Бриана в [Лондоне] перед конференцией им был заключен оборонительный [англо-французский] союз, направленный [против] Соединенных Штатов, обгоняющих Англию в морских вооружениях. По договору Франция получает свободные руки в Германии, а Англия в России и Передней Азии. Уступка Ллойд-[Джорджа] Бриану по вопросу о контрибуции, запятая, согласие Франции на подписание русско-английского торгового договора и ее политика по отношению к Врангелю считаются фактами, подтверждающими сообщение. Прод. след.

> "From circles […] I have the following information: during Briand's stay in London before the conference he concluded a defensive Anglo-French alliance directed against the United States, which is overtaking England in naval armaments. Under the treaty France gets a free hand in Germany, and England in Russia and the Near East. Lloyd George's concession to Briand on reparations, France's consent to the signing of the Russian–English trade agreement, and her policy towards Wrangel are regarded as facts confirming the report. To be continued."

**Count** (`words.tsv`): 72 words, telegram words (запятая, прод, след) counted as words as in the CypherSolver edition. **66 literal (91.7%)**; 5 with a one-letter repair (бытность, Лондоне, англо-французский, против, Джорджа; 98.6% with them); 1 unread stretch ("аусамтаи", after "из кругов", which probably names the source).

**Notes.**

- The repairs are of the kind a single wrong digit makes in one copy: *бытнобаь*, *рондоне*, *англофранцузсыи*, *лиротив*, *джвирджа*. The opening stretch may hold more than one word.
- "The conference" is not named. Briand was in London for the Allied conference of February–March 1921 that set the sanctions against Germany, and the Anglo-Soviet trade agreement was signed in London on 16 March 1921. Both fit the message, but neither is stated in it.
- The message is Kopp's report of what he was told. It is not evidence that such an alliance was concluded, and no such treaty is known to me.
- "Прод. след." means another part follows. The next Berlin numbers of early April in the CypherSolver edition (176, 181, 184) are other messages; the continuation has not been identified.

# 6. Limits

- One reader made both transcriptions and the reading. There is no blind second transcription.
- In 14 of the 18 collation points the choice was made by the language score, under an order that had already been found on the typed copy alone.
- The order was found by search, not taken from a key of the time. The controls above test the search; they do not prove each word.
- The printed collections named in section 2 were not searched.

# 7. Data

The data file holds:

- the two transcriptions and the collated text;
- the collation table, the key (the order, length and fill);
- the decoded text and the word list;
- a script that recounts every number above from a clone of CypherSolver (`check.py`, with its output);
- the search programs (`solver/`) and the 20 shuffled-control results.

The SWET table itself is not copied: it is CypherSolver's `targets/swet1921/key.tsv`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 4, PDF p. 65; part 1, PDF pp. 66–67. Scans: <https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=65>; <https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=66>.
- D. Oranchak, "CypherSolver 6254 radiogram", section "The other open SWET entries", 21 December 2026: <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; repository doranchak/misc-crypto-mysteries, commit dbacf13.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entry 6455; `targets/swet1921` (SWET table recovered by Craig Vander Galien; `key.tsv`, `decimal.txt`, `dvp.u32.gz`, `wires.json`); commit 75003efb1, 26 December 2026. MIT licence.
- A. Nowak, "The Road to Rapallo: Germany in the Soviet Russia's Policy in the Light of Viktor L. Kopp's Reports for Georgy V. Chicherin from 1920–1921", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60/3 (2025), 99–132, doi:10.12775/SDR.2025.EN9.04.
