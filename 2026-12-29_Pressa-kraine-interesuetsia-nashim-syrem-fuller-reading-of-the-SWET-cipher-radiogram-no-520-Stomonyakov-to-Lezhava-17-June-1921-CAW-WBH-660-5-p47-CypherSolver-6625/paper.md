---
title: "\"Пресса, правительственные и торговые круги крайне интересуются нашим сырьем\": a fuller reading of the Soviet SWET cipher radiogram no. 520, Berlin to Moscow, 17 June 1921, Stomonyakov to Lezhava on a wagon of furs (CAW-WBH I.301.8.660/5, p. 47; CypherSolver catalogue 6625)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 29 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

Soviet radiogram no. 520, sent from Berlin to Moscow on 17 June 1921 in the SWET cipher, survives in one typed Polish reception in the Central Military Archive, Warsaw (CAW-WBH I.301.8.660, part 5, PDF p. 47).

**This is not a first decipherment.** On 21 December 2026 D. Oranchak applied the known column order 065 to it, published the machine text and summarised it in one sentence: fur goods to be sent at once on Zarkh's instructions, interest in Soviet raw materials, no. 151, Stomonyakov. New here are the corrected text word by word, the wagon of furs in the second sentence, the dispatch number 151-A, and an account of the garbles.

Of 35 words, 21 come out of the table letter for letter (60.0%), 13 are restored, and one is unread; 34 of 35 are read (97.1%). In the restored words, 14 of the 15 wrong pairs that can be tested stand exactly one step from the right pair in the 10 by 10 code table.

# 1. The copy

The message is the lowest of three on a typed sheet (folio 606, docket L. 277), received on 19 June at 10.45. The heading reads "Moskau funkspruch Nummer 520 […] 17 juni 1921 swet". There are an opener (70624), two counters (00025, 00050) and 72 body groups.

The transcription is Oranchak's, compared group by group with the scan. His doubtful group 7975? ends in an overtyped 1. Two figures are lost: the first of ".7400", typed as a dot, and the last of "3582P", typed as a letter.

After the cipher comes a service note in clear: "stop nasgh nomer 271/255 neassghifrowywaetsja powtorite Lutowinow", that is, "our [or your] number 271/255 cannot be deciphered, repeat. Lutovinov."

No image is reproduced here.

# 2. Key

- **Indicators.** 065 and 336 stand at both ends: order 065, length 336. The body gives 340 figures, so the last four are filler and 168 pairs remain.
- **Order 065**, width 21, columns numbered from 0: 6 0 10 15 18 17 19 5 9 2 7 12 16 4 14 20 3 8 13 1 11. Source: CypherSolver `targets/swet1921/pool.tsv`, from dispatch 209.
- **Table.** CypherSolver `targets/swet1921/key.tsv`, recovered by Craig Vander Galien. Both are used unchanged.

# 3. Text

As sent (· marks a pair with a lost figure; the table writes й as и and э as е; spaces every ten signs are mine):

> лежаве"шак спортноеуч равлени·.п риде·могон мепивогото вара.немед левоновышл илостаянои меховоитов арпоспеуиф итоциивыет останныипо указанию"з арха.пресс аправитель ственныеит орговыекру гиклаинеин тересуются нашимсыныь ем.срочите .нр.стопят ьдесятодин тиааскамон яков

Reading (square brackets mark restored words, […] the unread part):

> Лежаве. [Экспортное] [управление]. При[…] [вагон] [мехового] товара. [Немедленно] [вышлите] [остальной] меховой товар по [спецификации], [выработанный] по указанию Зарха. Пресса, правительственные и торговые круги [крайне] интересуются нашим [сырьем]. Срочите. Нр. сто пятьдесят один [тире] А. [Стомоняков].

> "To Lezhava. Export Administration. A wagon of fur goods [has arrived / will arrive]. Send at once the rest of the fur goods according to the specification drawn up on Zarkh's instructions. The press, government and trade circles are extremely interested in our raw materials. Hurry. No. 151-A. Stomonyakov."

**The garbles**, pair sent for pair meant:

| Word | Sent for meant |
|---|---|
| Экспортное | 41 for 40 |
| управление | 92 for 93; one pair lacks a figure |
| вагон | 57 for 58 |
| мехового | 79 for 89 |
| Немедленно | 22 for 23 |
| вышлите | 07 for 06 |
| остальной | 82 for 72 |
| спецификации | 11 for 21, 97 for 98 |
| выработанный | 30 for 16, 27 for 28 |
| крайне | 17 for 16 |
| сырьем | 02 for 03 |
| тире | 51 for 50 |
| Стомоняков | 98 for 97 |

All but 30 for 16 are neighbouring cells. That suggests, but does not prove, that they were made by a clerk looking up the table in Berlin and not in the radio reception.

**Notes.**

- **При[…]** is sent 93 03 01 77 ?7. "Прибыл" (93 03 01 88 07) and "придет" (93 03 01 77 14) each need one more change. The choice is left open; the word is counted as unread.
- **выработанный** is the least certain restored word: two of its seven pairs are wrong.
- **151-A.** The same form occurs in no. 544 of June 1921 ("сто семнадцать тире а"), and João Costa reads the numbers 157a and 156a in Stomonyakov's no. 547 of 20 June, three days later.
- **Context.** No. 362 of 10 May 1921, also from Stomonyakov to the Export Administration, concerns the Leipzig fur traders; no. 544 returns to the fur trade (both CypherSolver).

# 4. Control

Scored with letter pairs counted in the published SWET texts, the real order gives -2.65 per letter. Two thousand shuffled orders give -3.06 on average and -2.85 at best (z = 5.2).

# 5. Earlier work and limits

- **Order 065 and SWET table:** Craig Vander Galien, CypherSolver `targets/swet1921`, <https://github.com/dbourdeau/cyphersolver>.
- **First application to no. 520, transcription and summary:** D. Oranchak, <https://github.com/doranchak/misc-crypto-mysteries>, folder `cyphersolver-6254-radiogram/swet_open`, 21 December 2026.
- **No. 547:** J. Costa, <https://doi.org/10.5281/zenodo.25698055>. **No. 544:** J. Costa and V. Johansson, CypherSolver `targets/swet1921no544`.
- On 29 December 2026 no other reading of no. 520 was found in CypherSolver, on Zenodo, in the AI Decipherment Register, by GitHub code search or on the web. *Dokumenty vneshnei politiki SSSR*, vol. IV, was not searched for it.
- No second reception is known. The reading has not been checked by a native speaker of Russian.

**Source.** Centralne Archiwum Wojskowe, Wojskowe Biuro Historyczne, Warsaw, I.301.8.660, part 5, PDF p. 47: <https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf>.
