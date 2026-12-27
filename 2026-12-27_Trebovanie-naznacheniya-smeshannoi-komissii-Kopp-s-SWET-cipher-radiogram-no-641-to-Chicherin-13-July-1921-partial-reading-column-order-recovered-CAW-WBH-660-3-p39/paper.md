---
title: "\"Требование назначения смешанной комиссии\": Viktor Kopp's SWET cipher radiogram no. 641 to Chicherin, 13 July 1921, on Warsaw's answer to the Soviet note. A partial reading with a column order first published by D. Oranchak (CAW-WBH I.301.8.660/3, p. 39)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v3, 27 December 2026 (corrects the statement on the column order in v1 and v2)
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 13 July 1921 Viktor Kopp in Berlin sent Georgy Chicherin in Moscow a cipher radiogram numbered 641. Polish radio intelligence took it down, and a typed copy is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 3, PDF p. 39). It is a SWET radiogram: a fixed two-digit Russian substitution table, then a columnar transposition whose order changes from message to message and is named by indicator digits hidden in the text.

The table and the indicator rule are known (Craig Vander Galien, CypherSolver). The order code in the indicator is damaged on the copy. I found the order, 24 columns, by a search on the ciphertext. **It is not new: David Oranchak published the same order on 21 December 2026**, as his order 041, recovered from another radiogram (no. 598 of 4 July 1921). Priority for the order is his. Two five-digit groups were lost in reception; the counter groups and the length in the indicator place one of them in each of two stretches, and the text then fills 24 columns by 37 rows exactly (888 digits).

With this order **56 of 99 word tokens are exact as decoded (57%), 30 more are clear with a one- or two-letter repair, and 13 are unread**: 87% of the text is read. None of 999 shuffled orders of the same columns scores as high. The unread and repaired stretches are slips in the 1921 copy itself: where repairs point to a group, the scan shows the digits as transcribed.

The radiogram reports, through Lapinski, how the Polish government received the Soviet note that demanded a mixed commission: Warsaw treats the matters listed in the note as the machinations of military cliques, isolated misdeeds, and says its own policy differs radically from them. Kopp judges that the note came at a critical moment for Polish policy, which had been turning towards rapprochement with Soviet Russia: relations with France had sharply worsened, Warsaw was seeking French consent to reduce the Polish army, and the foreign minister Skirmunt was in open conflict with both Piłsudski and the parties over internal policy. The message ends "to be continued"; it continues in nos. 643 and 644.

To my knowledge this message has not been read before; section 8 gives the limits of that check.

**Version note.** Versions 1 and 2 (10.5281/zenodo.25672994 and 10.5281/zenodo.25673084) said that the column order was new and not known from any other message. That was wrong: Oranchak's table of new orders was not compared with it. Version 3 corrects this. The transcription, the order itself, the reading, the count and the control are unchanged.

# 1. The copy

Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne, Warsaw, Oddział II Naczelnego Dowództwa WP, I.301.8.660, part 3, PDF page 39 (scan of 2020 on the archive's site, kept by the Internet Archive). No image is reproduced here.

The page is sheet "-5-" of a typed batch. It opens with the end of the previous message ("… 74100 Kopp") and then gives ours in full:

- heading: "nr 152 Berlin w 201 14 8 17 tschitscerin moskau funkspruch nummer 641 13 juli 1921 swet";
- 188 five-digit groups, including the counter groups 00025, 00050, 00075, 00100 (typed 00800), 00125, 00150 and 00175 that the operators set after every 25 groups;
- closing "Kopp".

"152" is the relay number and "w 201" the word count. CypherSolver lists the message as catalogue entry 9007 ("open"). It is part of a series: no. 643 of the same day (p. 38) and no. 644 continue it (no. 644 opens "continuation of no. 643").

The typing is a carbon of uneven strength. I transcribed it from the scan with magnified crops; `raw_with_counters.txt` keeps the counters, and `transcription.txt` omits them. Without counters there are 181 groups: the opener (02846) and 180 body groups.

# 2. What was known, and what is owed

- **The SWET table and the indicator rule** were recovered by Craig Vander Galien (CypherSolver pull request #2420, 14 December 2026; files `targets/swet1921/key.tsv` and `decimal.txt`, MIT licence). The table is used unchanged.
- **CypherSolver** (D. Bourdeau and contributors) catalogues the message as open; at commit bee4d18c4 (27 December 2026) it holds no transcription or reading of it.
- **David Oranchak's survey** of open SWET radiograms (21 December 2026; repository doranchak/misc-crypto-mysteries, commit dbacf13) lists 9007 as "not read". The best order in his test was his own 041, the right one, but on the copy as it stands, with two groups lost, it gave no text. The same survey lists no. 643 as "read in part" with a bank order.
- **The column order** is Oranchak's order 041 (`swet_open/new_orders.tsv` in the same repository: "new 041 (11237)", 24 columns, "single fresh search, 11237"). The search in section 5 reached it separately, and the two are identical in all 24 positions. He published it first.
- **What is new here** is the placing of the two lost groups, which lets the order work on this message, and the reading.

# 3. The cipher and the indicator

SWET works in three steps (Vander Galien, `targets/swet1921/NOTES.md`):

1. Each letter, digraph, numeral word or stop of the Russian text becomes a pair of digits from a fixed table.
2. The digits are written in rows under a numbered key of 14 to 30 columns and read off column by column in the order of the key.
3. Ten indicator digits are hidden as the third digit of each of the first ten body groups, and ten more fill the two groups before the last. Read with `decimal.txt`, each set gives an order number and the number of digits.

For no. 641 (`check.py`):

| field | digits | labels |
|---|---|---|
| early (third digit of body groups 1–10, as transcribed) | 8521997688 | 029 · 578 |
| late (the two groups before the last) | 8445880210 | 688 · 020 |

The late field gives order 020 and the length 688. The early field is disturbed because a group was lost among the first ten. The order number is therefore uncertain. Oranchak gives orders for both codes, 020 (29 columns) and 029 (31 columns), but neither is the 24-column order that reads this text, which he lists under 041. Why the indicator does not show 041 is not explained here.

# 4. Two lost groups

The counters stand 25 groups apart, except in the block that ends at counter 00125, which has only 24 groups (`check.py`). So one group was lost in that block. With it restored, the text is still one group short of a whole grid. A second loss falls among the first ten groups, where it also disturbs the early indicator. The positions that give the best text are body position 1 and body position 112 (before insertion), and both are restored as unknown groups `?????`. With them the text holds 890 digits: 888 digits of message, filling 24 columns by 37 rows exactly, and 2 digits of fill.

# 5. Finding the order

This section describes the search as it was made, before the order was compared with Oranchak's (section 2). The order was found by simulated annealing over column orders. The score combines how well adjacent digit pairs fit the SWET pair statistics with a Russian trigram model trained on the other SWET texts in CypherSolver.

A first order (26 December) read 35% of the words. Counting errors column by column showed that one pair of columns was almost entirely wrong (95% of its letters). The digits it needed stood two columns further along, so the whole order was off by a rotation of two columns. The corrected order:

`[1, 10, 17, 20, 3, 6, 2, 11, 18, 8, 15, 23, 13, 19, 5, 21, 0, 9, 16, 4, 7, 12, 14, 22]`, fill 2.

A fresh annealing run from random starts reaches the same order, with no help from the first one. Swapping any two columns of it, moving any column, or replacing any column with any other stretch of the text never improves the score.

**Control** (`check.py`): the decode scores 0.371 per letter under the trigram model. Under 999 random orders of the same 24 columns with the same fill, the best is −0.394 and the mean −0.617; none reaches 0.371. The same order with fill 0 or 4 gives −0.497 and −0.536. The earlier order scores 0.196.

# 6. Reading

The decode, unchanged (quotation mark and stop as the table gives them; `?` marks a pair from a lost group), in lines of 60 letters:

```
от"лапипоского"но?родинодпошесть?тлобованиеназначени?смешанн
оикомиссии?ч?таютактичесиню?ши?кои.всепере.ияле?ныевнотеваак
топ?дмахинацииво?нныхкликзпткотомаыеможносчитатьизолиромонны
милскоторотхпроделкамифакбообскаяполитикапольпратед?кальнора
сходится.вашанотапоявиласьвекразвтьментзпткогдаразвтиеподеск
оиполитикиви"оронусближенияс"сов?ссиеи"илегормаизвиивошловхр
итиченытауюстадиюзпткогдаотношенияу""ранциеи"резкоулу.шились
зпткогдапольпрадобиваетсяот"франции"согласимунасокращениесос
тавапольскоиармиизпткогда"скирмунт"ипоявовесрокабяетвявномко
нфликтекакс"пилсудским"такисфзннефильскимипартиямиввопросеов
бымоправлениипожинополитики.пкодолжениеслед.
```

Divided into words, with й restored. Repaired letters are in brackets and unread stretches are shown as […]:

> От «Лап[ин]ского». […] [т]р[е]бование назначени[я] смешанной комиссии [с]читают [ф]актическ[и] [о]ши[б]кой. Все перечи[сл]е[нн]ые в ноте [ф]акт[ы] […] махинации во[е]нных клик, кото[р]ые можно считать изоли[ров]анными […] проделками. [Фактическ]ая политика Польпра [ра]д[и]кально расходится. [Н]аша нота появилась в [...] момент, когда разв[и]тие по[ль]ской политики в [ст]орону [с]ближения с «Сов[ро]ссией» […] вошло в [к]ритич[ес]кую стадию, когда отношения у [Ф]ранции резко у[х]у[д]шились, когда Польпра добивается от «Франции» согласи[я] на сокращение состава польской армии, когда «Скирмунт» и […] в явном конфликте как с «Пилсудским», так и с […] партиями в вопросе о [са]мо[у]правлении […] политики. П[р]одолжение след[ует].

Translation:

> From "Lapinski". [...] [They] regard the demand for a mixed commission as in fact a mistake. All the facts listed in the note [...] are the machinations of military cliques, which can be considered isolated [...] misdeeds. The actual policy of the Polish government differs radically. Our note appeared at a [...] moment, when the development of Polish policy towards rapprochement with "Soviet Russia" [...] had entered a critical stage; when France's relations [with Poland] had sharply worsened; when the Polish government is seeking from "France" consent to a reduction of the strength of the Polish army; when "Skirmunt" and [...] in open conflict both with "Piłsudski" and with [...] parties over the question of self-government [and ...] policy. To be continued.

**Count** (`words.tsv`, `check.py`): 99 word tokens. 56 are exact as decoded (57%), 30 are marked (one or two letters repaired or restored, or the abbreviation "след."), and 13 are unread; 87% are exact or marked. Each token's decoded form is checked against the decode, in order. "Польпра" (Polish government) and "зпт" (comma) are the radiogram's own words. As in other SWET texts, й is written и and quotation marks stand around names.

**Where the errors are.** Sixteen single-digit changes would make about a dozen of the marked words exact. Tracing those digits back to the copy, several fall in one group: 48405 (line 3) accounts for three of them. Line 3 was re-read on the scan at full size, and every digit stands as transcribed. So the errors checked are in the 1921 copy (reception or typing), not in the transcription, and the share of exact words is unlikely to rise without a second copy.

**Changes in v2.** Two stretches that v1 left unread are now read:

- «[о]ши[б]кой» ("a mistake"). The decode has «?ши?кои», where both ? are pairs from the restored lost group, so the word is read on its three surviving pairs.
- «[ф]акт[ы]» ("facts"), from «ваакто», with two one-digit repairs (ва→ф, о→ы).

V1 also counted «фак» as an unread token, but it is the start of «[фактическ]ая», so it is now part of that word. The exact count is unchanged.

Some stretches remain uncertain. «и ле г о р ма из ви и», before «вошло», may hide «Германией» (three repairs), but it is not counted. Neither are the others (section 6, […]).

# 7. Notes on the content

- **Lapinski.** The report is attributed to "Lapinski" in quotation marks. This is probably Stanisław (Paweł) Łapiński of the Soviet foreign service; Karakhan's radiogram no. 115 of 13 April 1921 is addressed to "Łapiński" (CypherSolver `chicherin1921no115`). The identification is not settled here.
- **The note.** The Soviet note demanded a mixed commission. The radiogram reports that the Polish side calls everything listed in it the work of military cliques and isolated misdeeds. Which note this is, and its date, is not established here.
- **Skirmunt.** Konstanty Skirmunt became Polish foreign minister in June 1921, and the radiogram places him in conflict with Piłsudski and the parties.
- **Continuation.** The text continues in no. 643 (13 July, p. 38) and no. 644. Both are outside this paper.

# 8. Limits

- One witness, one reader. A second Polish copy was looked for in parts 1–5 of I.301.8.660: by digit OCR of every typed page, and by eye on the dated pages of 11 June – 6 August 1921. None was found, and the mid-July pages are scarce. NARA M316 has no American copy (for Berlin to Moscow, 13–15 July 1921, it holds only no. 652).
- The order was found by search here, and by Oranchak from no. 598; it is not from a key of the time. A wrong column would show as a whole column of wrong letters, and section 5 shows none.
- The order was compared with Oranchak's table only after versions 1 and 2 were published.
- Prior-art checks, 27 December 2026, about 01:35–01:50 UTC:
  - CypherSolver: catalogue, targets, RESULTS, issues and pull requests.
  - Oranchak's survey and repository.
  - GitHub-wide code search for the opening groups: only CypherSolver's catalogue files.
  - Zenodo, six queries: no record of this message.
  - Two web searches.
  - Not checked: *Dokumenty vneshnei politiki SSSR*, vol. IV, and other print.
- The identifications in section 7 are not researched beyond the sources named.

# Data

- `raw_with_counters.txt` (188 groups as typed) and `transcription.txt` (181 groups without counters).
- `key.json`: the order, the fill, the positions of the lost groups and their sources.
- `words.tsv`: the word ledger.
- `check.py`: recounts the counters, the indicator, the length, the decode, the control and the word shares from the transcription and the CypherSolver files.
- `check_output.txt`: its output.

Run `python3 -I check.py <path to a clone of dbourdeau/cyphersolver>`.

# References

- Bourdeau, D., and contributors. *CypherSolver*, GitHub repository dbourdeau/cyphersolver, commit bee4d18c4, 27 December 2026; catalogue entry 9007; targets `swet1921`, `chicherin1921no115`.
- Vander Galien, C. SWET table and indicator rule, CypherSolver pull request #2420, 14 December 2026.
- Oranchak, D. Survey of open SWET radiograms, 21 December 2026, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; repository doranchak/misc-crypto-mysteries, commit dbacf13.
- Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne, I.301.8.660, part 3, <https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=39>.
