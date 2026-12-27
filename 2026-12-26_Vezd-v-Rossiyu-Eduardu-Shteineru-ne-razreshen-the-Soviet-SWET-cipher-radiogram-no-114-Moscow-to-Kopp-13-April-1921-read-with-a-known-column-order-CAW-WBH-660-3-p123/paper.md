---
title: "\"Въезд в Россию Эдварду Штейнеру не разрешен\": the first published full text of the Soviet SWET cipher radiogram no. 114 from Moscow to Viktor Kopp in Berlin, 13 April 1921 (CAW-WBH I.301.8.660/3, p. 123); identified, decoded in part and summarised first by D. Oranchak"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v2, 27 December 2026 (corrects the statement of priority in v1)
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

The Polish radio station at Toruń intercepted a Soviet cipher radiogram from Moscow to Viktor Kopp in Berlin on 13 April 1921. Its copy, headed "nr 114 swet" and closed "13 april 1921 nr 1209/s karachan", is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 3, PDF p. 123). It is a SWET radiogram: a fixed two-digit Russian substitution table, then a columnar transposition whose order changes from message to message and is named by indicator digits hidden in the text.

**Priority.** David Oranchak identified this message, applied the column order it names (**Order 071, 20 columns**, which he recovered from other traffic) and published a partly read decode with a summary of its four notices on 21 December 2026, in section 12 of his report on CypherSolver catalogue 6254 (see section 2). The table and the indicator rule were recovered by Craig Vander Galien. **This paper is not a first decipherment of the message, the cipher or the key.** What it adds is a fresh transcription, the corrected and complete Russian text with a translation, and notes on the names. The indicator gives order 071 and a length of 438 digits; the transcribed message holds 440 digits, 438 plus two digits of fill, so the order and the length were both predicted before any text was scored. With them, **49 of the 53 words are exact (92.5%)** and the other four need a one-pair repair. None of 999 shuffled column orders scores as high as the true one.

The message bundles four short Moscow notices for the Berlin mission: the visa department refuses entry into Russia to an Eduard Steiner; Lezhava asks a second time how much telegraph and how much telephone cable has been bought; Davydov tells Reich to pass Stepanov's order on to Pernov; and, for Thomas, from Kobetsky, Alexandra asks for an urgent telegram reply to her letter. The radiogram is signed Karakhan.

**Version note.** Version 1 (26 December 2026, 10.5281/zenodo.25672344) said that, to my knowledge, the message had not been read before. That was wrong: Oranchak's reading of 21 December was missed in the prior-art check. Version 2 corrects the priority statement; the transcription, reading, count and controls are unchanged.

# 1. The copy

Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne, Warsaw, Oddział II Naczelnego Dowództwa WP, I.301.8.660, part 3, PDF page 123 (scan of 2020 on the archive's site, kept by the Internet Archive). No image is reproduced here.

The sheet is the third of a batch stamped "Dowództwo stałej stacji radiotelegraficznej Toruń" and numbered 3057; the first sheet of the batch (p. 124) gives the reception as 13 April 1921, 19.25, copied out by Zymański. Our sheet is written in a clear hand on a printed form:

- heading: "nr 186 w 106 – kopp berlin lützowufer eins – nr 114", then "swet" and the groups;
- 93 five-digit groups in twelve lines, the last two groups (92681 25200) on the closing line;
- closing: "13 april 1921 nr 1209/s karachan ar".

"186" is the relay number and "w 106" the word count given by the station. "Lützowufer eins" (Lützowufer 1) is the Berlin address in the heading. The catalogue of CypherSolver lists the message as entry 9197, "open" (vetted 12 December 2026).

A second Polish heading reading "114" on p. 127 (relay 190, count 124) has different groups and is not this message. No American copy is among the M316 intercepts of the US High Commission at Constantinople, whose list for Moscow to Berlin, 12-16 April 1921, has only 1223/S (no. 115). The reading therefore rests on one witness.

# 2. What was known, and what is owed

- **The SWET table and the indicator rule** were recovered by Craig Vander Galien (CypherSolver pull request #2420, 14 December 2026; files `targets/swet1921/key.tsv` and `decimal.txt`, MIT licence). The table is used here unchanged (SHA-256 7d0a1868…0423).
- **Order 071**, `[18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0]`, was published by David Oranchak on 21 December 2026 (page linked from CypherSolver issue #3005) and recovered again from Krestinsky's radiogram no. 499 of 9 June 1921 in CypherSolver target `krestinsky1921no499` (contributor agp1p7). It is used here unchanged.
- **This message, read in part by Oranchak.** His table row for 9197 ("The other open SWET entries", update of 21 December 2026; data in the repository doranchak/misc-crypto-mysteries, file `cyphersolver-6254-radiogram/swet_open/results/summary.tsv`, first committed 21 December 2026) marks it "read in part (bank order)" with order "new 071 (9193+9081)" and gives this summary: "... visa for entry to Russia for [name] Einstein(?) not permitted. Para: from Lezhava: please telegraph how much telegraph and how much telephone cable has been bought ... Para: pass to Davydov ... Stepanov's order; no. 535 ... Para: ... answer my letter no. 93 (partly read)." His decode, made with two groups removed, runs to the end of the message with many single-pair errors. The present reading differs from his in the name (Эдварду Штейнеру, not Einstein), in the number (5354), in the Davydov–Reich–Pernov notice and in the Thomas–Kobetsky–Alexandra notice, and gives the whole text word by word.
- **CypherSolver** (D. Bourdeau and contributors) catalogues the message as open; its catalogue does not take in Oranchak's results. At commit 75003efb (26 December 2026, 22:45 UTC) it holds no transcription or reading of it, and no issue or pull request names it.
- **The same-day sibling**, no. 115 (1223/s, Karakhan to Łapiński), is read in CypherSolver target `chicherin1921no115` with a different order (039). The two messages of the same afternoon were enciphered with different orders.

What is new here: the transcription and the complete, corrected reading with its translation. The identification of the message and the use of Order 071 on it are Oranchak's.

# 3. The cipher

SWET (a name the radiograms carry in clear) works in three steps (Vander Galien's description, `targets/swet1921/NOTES.md`):

1. Each letter, digraph, numeral word or stop of the Russian text becomes a pair of digits from a fixed table of 96 values.
2. The digits are written in rows under a numbered key of 20 to 30 columns and read off column by column in the order of the key.
3. Ten indicator digits are hidden as the third digit of each of the first ten groups after the opener, and ten more fill the two groups before the last. Read with the ten-row table of `decimal.txt`, each set gives an order number and the number of digits.

For no. 114:

| | digits | order | length |
|---|---|---|---|
| early (third digit of body groups 1-10) | 8335129048 | 071 | 438 |
| late (groups 91 and 92) | 3682892681 | 071 | 438 |

Both fields give order 071 and 438 digits. After the indicator digits are removed, the text holds 440 digits; two are fill. Order 071 is in the held bank, so it was applied first, and nothing was searched.

# 4. Reading

`check.py` decodes the transcription with Order 071 and fill 2. The decode, unchanged (quotation mark and stop as the table gives them), broken into lines of 60 letters:

```
ототделавиз.в"езцвроссиюедвардуштеинерунеразрешенабзацотлежа
вы.вторичнопросимтелеграфироватьсколькотелеграфногосколькоте
лефонногокабелязакуплено.абзацотдавыдовареиху.перновупередаи
тераспоряжениестепанова.нрпятьтрлпятьчетыре.абзацтомасудляко
срыоткобецкогоачександрапроситвассрочноответитьтелеграммоина
ееписьмо.нрдевятьтри
```

Divided into words, with modern spelling of й and the four repairs in brackets:

> От отдела виз. В[ъ]ез[д] в Россию Эдварду Штейнеру не разрешен. Абзац. От Лежавы. Вторично просим телеграфировать, сколько телеграфного, сколько телефонного кабеля закуплено. Абзац. От Давыдова Рейху. Пернову передайте распоряжение Степанова. Нр пять т[р]и пять четыре. Абзац. Томасу для Косры[?] от Кобецкого. А[л]ександра просит вас срочно ответить телеграммой на ее письмо. Нр девять три. [Karakhan]

Translation:

> From the visa department. Entry into Russia is not permitted to Eduard Steiner. New paragraph. From Lezhava. We ask a second time that you wire how much telegraph cable and how much telephone cable has been bought. New paragraph. From Davydov to Reich. Pass Stepanov's order on to Pernov. No. 5354. New paragraph. To Thomas, for Kosra[?], from Kobetsky. Alexandra asks you to answer her letter urgently by telegram. No. 93. [Karakhan]

The four repairs:

| word | decode | repair |
|---|---|---|
| въезд | в"езц | the table's quotation mark for ъ, as in other SWET texts; ц for д is one pair |
| три | трл | one pair |
| Косры | косры | a name, not identified; it may be damaged |
| Александра | ачександра | one pair |

**Count** (`words.tsv`, `check.py`): 53 words, 49 exact as decoded (92.5%), 4 marked. Э is written е, as the table has no э.

**Control.** The decode scores 0.653 per letter under a Russian trigram model trained on the other SWET texts. Under 999 random orders of the same 20 columns and the same fill, the best score is −0.249 and the mean −0.573; none reaches 0.653. The other fills (0 and 4) give −0.793 and −0.327.

# 5. Notes on the content

The names are given as they stand; identifications are cautious.

- **Karakhan.** Lev Karakhan, deputy people's commissar for foreign affairs, signs the radiogram, as he signs no. 115 of the same day.
- **Kopp.** Viktor Kopp headed the Soviet mission in Berlin until his recall in early May 1921.
- **Lezhava.** Andrei Lezhava was then deputy people's commissar for foreign trade; the question about cable bought in Germany fits that office.
- **Thomas and Kobetsky.** "Thomas" is the cover name of Jakob Reich of the Comintern's bureau in Berlin, and Mikhail Kobetsky was a secretary of the Comintern; both appear in the same roles in no. 181 of 7 May 1921 (CypherSolver `chicherin1921no181`). Whether the "Reich" of the Davydov notice is the same man is not settled here.
- **Pernov** may be a person or the Estonian port of Pernau (Russian Пернов); the dative fits both.
- **Steiner, Davydov, Stepanov, Kosra, Alexandra** are not identified.
- "Нр 5354" and "Нр 93" are reference numbers of the separate notices.

# 6. Limits

- One witness, one reader. The transcription was made from the archive scan in one careful pass with magnified crops; the hand is clear, and the indicator and the length check out, which they would not if a group had been lost or added.
- Prior-art checks for v1: CypherSolver (catalogue, targets, issues and pull requests), five other public cipher repositories, Zenodo, and a web search, on 26 December 2026 (21:54 to 23:18 UTC). These missed Oranchak's table, which is outside those sources; it was found on 27 December 2026 (about 01:35 UTC) and is acknowledged in this version. Not checked: the printed *Dokumenty vneshnei politiki SSSR*, vol. IV, and other print. A notice of this kind is unlikely to be printed, but the check has not been made.
- The identifications in section 5 are not researched beyond the sources named.

# Data

`transcription.txt` (the 93 groups), `key.json` (order, fill and their sources), `words.tsv` (word ledger), `check.py` (recounts the indicator, length, decode, control and word share from the transcription and the CypherSolver files), `check_output.txt`. Run `python3 -I check.py <path to a clone of dbourdeau/cyphersolver>`.

# References

- Bourdeau, D., and contributors. *CypherSolver*, GitHub repository dbourdeau/cyphersolver, commit 75003efb, 26 December 2026; catalogue entry 9197; targets `swet1921`, `krestinsky1921no499`, `chicherin1921no115`, `chicherin1921no181`.
- Vander Galien, C. SWET table and indicator rule, CypherSolver pull request #2420, 14 December 2026.
- Oranchak, D. "CypherSolver 6254 radiogram", section 12, "The other open SWET entries" (update of 21 December 2026), table row 9197, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen>; data in <https://github.com/doranchak/misc-crypto-mysteries> (`cyphersolver-6254-radiogram/swet_open/`, commit d97178d of 21 December 2026).
- Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne, I.301.8.660, part 3, <https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=123>.
