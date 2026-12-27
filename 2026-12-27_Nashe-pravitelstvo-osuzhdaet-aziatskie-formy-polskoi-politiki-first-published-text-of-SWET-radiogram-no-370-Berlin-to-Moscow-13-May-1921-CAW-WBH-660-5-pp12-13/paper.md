---
title: "\"Наше правительство осуждает азиатские формы польской политики\": the first published text of the Soviet SWET cipher radiogram no. 370, Berlin to Moscow, 13 May 1921 (CAW-WBH I.301.8.660/5, pp. 12–13; CypherSolver catalogue 6539)"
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

On 13 May 1921 the Soviet mission in Berlin sent Moscow a SWET cipher radiogram numbered 370. Polish radio intelligence took it down. The copy is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 5, PDF pp. 12–13).

**Priority.** David Oranchak identified this message, gave its column order and summarised part of it on 21 December 2026 (see section 2). **This paper is not a first decipherment.** It gives what has not been published before:

- the Russian text, read from a transcription checked against the scan;
- two repairs that the sheet itself supports: three groups lost at a page turn, and one stray digit;
- a word count, the controls, and a script that recounts every number.

The message continues no. 369. It reports British anger at Poland during the Upper Silesian rising of May 1921:

- **Max Muller's statement.** The British minister in Warsaw, Max Muller ("Макс Милер"), told Piltz, named as Polish deputy foreign minister, that London condemns the "Asiatic forms of Polish policy". London regrets that "such a nation" should have re-entered "the family of free and independent peoples", but expects more sensible elements in Poland to see how repulsive such diplomacy is.
- **France.** London is pressing France to drop its support for Polish claims.
- **The press.** The English press condemns the rising. It sees the rising as aimed not so much at Germany as at the Allies, undermining the authority of the Supreme Council. The end of that sentence is partly unread.

**70 of the 103 words are exact (68.0%).** 30 more are clear but restored, and three short stretches are unread. Under the order, the text scores 0.772 on a Russian letter model. None of 999 shuffled versions of the message reaches it (best 0.017).

# 1. The copy

A Polish reception form, two sheets.

- **Heading:** relay 195, "Berlin w 214/213", "funkspruch nummer 1370" (the 1 is a slip for no. 370), 13 May 1921, "swet".
- **Closing:** Lutovinov.
- **Contents:** the opener 24068, 182 body groups, and the service counters 00025–00175.

The transcription (`transcription.txt`) was made from the clean page images inside the archive's PDF, below its watermark layer. Two groups were settled on the scan:

- **Body group 110.** The sheet writes four digits, "1992". It is read **10992**: a 0 was dropped in second place. Three independent pairs of the decoded text need that 0 (Милер, прав., азиатские).
- **Body group 128 (12391).** The second digit is overwritten in heavier ink; its final stroke is a clear 2.

Following the published SWET routine, the third digit of body groups 1–10 and the two groups before the last carry the indicators:

- early indicators **015** and **901**;
- late indicators **901** and **015**.

The order is 015 and the length is **901 digits**, the same at both ends.

No image is reproduced here.

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table. CypherSolver (Dan Bourdeau and contributors) edits it with its dispatches and a bank of column orders (`targets/swet1921`). The table is used here unchanged.
- **The order.** The 23-column order 015 is not in the `swet1921` bank. I recovered it from this message alone, by simulated annealing over column orders under the frozen table (section 3).

  David Oranchak had already published the same order on 21 December 2026, in `swet_open/new_orders.tsv` of his report: "013 · new 013 (9074) · 23 · 4 20 22 13 16 18 10 8 15 12 14 17 11 21 9 2 7 19 5 1 6 0 3 · single fresh search, 9074". He found it from catalogue 9074 (no. 276, 20 April 1921). The two orders are identical, column for column. Priority for the order is his.
- **This message.** D. Oranchak, "cyphersolver 6254 radiogram", §12, "The other open SWET entries (update of 21 December 2026)", <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>, row 6539:
  - indicators "015/001 · 901/015";
  - status "read in part (bank order)";
  - a short gist: a continuation; the English representative in Warsaw at the Polish foreign ministry; London pressing France to drop its support; the rest partly garbled.
  - Russian text: none. His report says that its transcripts were made by AI sub-agents and not checked against the scans.
  - My transcription, order search and reading were made separately. I found his page only when checking prior art before the paper on no. 406.
- **Other searches,** 26–27 December 2026, the last at 01:30 UTC: no Russian text of this message in
  - CypherSolver's files (commit bee4d18c4; the catalogue still lists 6539 as open), issues and pull requests;
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab and JOPPA5/hcsolve;
  - GitHub code search, Zenodo and the web.
- **Print.** *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), does not print this message. Neither does A. Nowak's study of Kopp's reports (2025).
- **Second reception.** None was found in:
  - CAW I.301.8.660 parts 1, 3 and 4 (all pages);
  - NARA RG 59, M316, rolls 42 (frames 600–1300) and 43 (frames 1–900): 1,622 frames, searched by OCR and group matching.

  No. 369, which this message continues, was not found either.

# 3. Order, lost groups and the stray digit

**The order.** Simulated annealing over 23-column orders found order 015 from the ciphertext alone. The same search, run on 19 shuffled versions of the body, never came near: best 0.236 against 0.975 for the real text, on the letter model used in the search.

**Three lost groups.** The counters stand every 25 groups, but between 00075 and 00100 there are only 22. The loss falls at the top of the second sheet, before body group 87. Three masked groups (15 digits) are put there.

- With them the payload is 905 digits.
- The indicated length 901 leaves 4 digits of fill, as in other SWET messages.

**One stray digit.** 901 is odd, but every letter of the table takes two digits. The enciphered text therefore holds one digit too many.

- Read straight, the last tenth of the message falls out of step.
- Deleting one cell of the grid, anywhere between cells 788 and 803 (of 901), brings it back into step. "Направленным не [ст]олько [п]ротив Германии, [ско]лько п[р]отив" appears.
- Cell 802 gives the best words and is taken here. The exact cell cannot be fixed from this copy, and the words in that stretch are counted as restored.

`check.py` scores every possible cell. The letter-model score rises from 0.695 without a deletion to 0.772 with it.

**Control.** The 182 received body groups were shuffled 999 times. Each shuffle was read under the same order, length, gap and deletion. **None** reached the real score (best 0.017, mean −0.141). 901 = 23 × 39 + 4, so four columns are 40 digits long and nineteen are 39.

# 4. The text

As decoded (`reading_literal.txt`; ? marks a pair with a masked digit):

```
проднртри?естьдевять.отнош?ниеанглииопреде?нноотрицательное?варшавскиищг
л?солмаксмилерзаяви?товминоделпильцу?"нашеправ.осуж?етазиатскиеф?рмыполь
скоиполитики?сожалеетчтоимен?такоинациисужденобыловновьвоитивсемьюсвобод
ныхинерависимыхнародов.нашеправ.полагаетодвикочтовпольшенаидутсяболешабл
агоразумныефакторыкоторыепоимутвооремявсюотвратительностьпримегониятакои
аз?атскоидипломатиивцентреевропы".лондонскоеправенергичновоздеистветнафр
анциюсцельюслолонитьеекотказуотподдершкипритязаниипольши.такжеивсябечтим
оглиискаяпфссаосуждаетвовостакаеисчитасоегонаправленнымнеиятолькорротивг
еркониис?лькопсотивмузнт?иподрывающеима?торителаверхльми?прслед.
```

(Line breaks fall every 72 letters and are not in the text.)

Read (word division, capitals and punctuation are editorial; [ ] marks a restored word or letters, […] an unread stretch):

> Прод. нр три [ш]есть девять. [Отношение] Англии [определенно] отрицательное. Варшавский [англ.] [по]сол Макс Милер [заявил] тов. минодел Пильцу: «Наше прав. [осуждает] азиатские [формы] польской политики, сожалеет, что [именно] такой нации суждено было вновь войти в семью свободных и [независимых] народов. Наше прав. полагает [однако], что в Польше найдутся [более] благоразумные факторы, которые поймут [вовремя] всю отвратительность [применения] такой [азиатской] дипломатии в центре Европы». Лондонское прав. энергично [воздействует] на Францию с целью [склонить] ее к отказу от [поддержки] притязаний Польши. Также и вся […] [англ]ийская [пресса] осуждает [восстание] и [считает] его направленным не [ст]олько [п]ротив [Германии], [ско]лько [против] […] и [подрывающим] [авторитет] [Верх]овного […].

> "Continuation of no. 369. England's attitude is definitely negative. The British minister in Warsaw, Max Muller, told Deputy Foreign Minister Piltz: 'Our government condemns the Asiatic forms of Polish policy and regrets that precisely such a nation was destined to re-enter the family of free and independent peoples. Our government believes, however, that there will be found in Poland more sensible factors who will understand in time how repulsive is the use of such Asiatic diplomacy in the centre of Europe.' The London government is pressing France hard to persuade her to give up her support for Poland's claims. Likewise the whole […] English press condemns the rising and considers it directed not so much against Germany as against […], and undermining the authority of the Supreme [Council …]."

**Count** (`words.tsv`): **103 words**, of which:

- **70 literal (68.0%)**;
- **30 restored**;
- **3 unread**:
  - *бечтимогли* after "вся";
  - *музнт?* after "против", perhaps the Allies or the Entente;
  - the last pairs, *льми?прслед.*

The restorations fall into two kinds:

- **Masked digits.** Twelve words fall on pairs with a masked digit: шесть, отношение, определенно, посол, заявил, осуждает, формы, именно, азиатской, считает, сколько, авторитет.
- **Wrong legible digits.** Eighteen need one or more legible digits to be wrong: англ., независимых, однако, более, вовремя, применения, воздействует, склонить, поддержки, английская, пресса, восстание, столько, против (twice), Германии, подрывающим, Верх[овного].
  - [Ст]олько and the first [п]ротив lie beside the stray digit (section 3).
  - These faults crowd into the last fifth of the message. The error rate there is higher than in the rest of the message, perhaps from haste at the end of a long encipherment.

# 5. Notes

- **The people.** Sir William Grenfell Max Muller was British minister in Warsaw from 1920 to 1928. The cipher spells him "Макс Милер". Erazm Piltz was a Polish diplomat; the message calls him "тов. минодел", i.e. deputy minister of foreign affairs. I have not checked his office in May 1921 in another source.
- **The occasion.** The Third Silesian Uprising began on the night of 2/3 May 1921. On 13 May, the day of this radiogram, Lloyd George told the House of Commons that Korfanty's action defied the Treaty of Versailles. The British press of those days likewise accused the rising of making the Supreme Council's decisions worthless. The radiogram reports this British line to Moscow.
- **The words.** The British statement is given in Russian. The quoted words are the Soviet mission's rendering, not Max Muller's own wording.
- **A single copy.** No second reception was found (section 2). The three unread stretches and the restored words cannot be checked against another copy.

# 6. Limits

- One reader made the transcription and the reading. My transcription and Oranchak's were made separately, but nobody has compared them figure by figure.
- The order was recovered here, but Oranchak published it first (section 2).
- The cell of the stray digit is a choice within a range of 16 cells.
- The control tests the order and the repairs as a whole; it does not prove each word.
- No. 369, the Moscow originals and *Sovetsko-germanskie otnosheniia* were not consulted.

# 7. Data

The data file holds:

- the transcription and the key (order, length, fill, lost groups, stray digit, framing);
- the decoded text and the word list;
- a script that recounts every number above from a clone of CypherSolver (`check.py`, with its output).

The SWET table itself is not copied. It is CypherSolver's `targets/swet1921/key.tsv`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 5, PDF pp. 12–13. Scan: <https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=12>.
- D. Oranchak, "cyphersolver 6254 radiogram" (report of 19 December 2026, updated 21 December 2026), §12 and `swet_open/new_orders.tsv`, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; CypherSolver issue #3005 (21 December 2026).
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entries 6539 and 9074; `targets/swet1921` (SWET table recovered by Craig Vander Galien); commit bee4d18c4, 27 December 2026. MIT licence.
- M. V. Prizmic, "'Просит принять на службу Внешторг Берлин инженер Гинис': the first published text of the Soviet SWET cipher radiogram no. 406" (2026), doi:10.5281/zenodo.25672395.
- *Dokumenty vneshnei politiki SSSR*, vol. IV (Moscow, 1960), <https://dvp.sssr.su/IV.pdf>.
- A. Nowak, "The Road to Rapallo: Germany in the Soviet Russia's Policy in the Light of Viktor L. Kopp's Reports for Georgy V. Chicherin from 1920–1921", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60/3 (2025), 99–132.
- Institute of National Remembrance (IPN), "Global Press about Upper Silesia" (7 May 2021), <https://eng.ipn.gov.pl/en/digital-resources/articles/8099,Global-Press-about-Upper-Silesia.html>.
- Lloyd George in the House of Commons, 13 May 1921, as cabled: *Hokitika Guardian*, 16 May 1921, p. 2 (Papers Past).
- National Archives (NARA), RG 59, Central Decimal File 861.00, microfilm M316, rolls 42–43.
