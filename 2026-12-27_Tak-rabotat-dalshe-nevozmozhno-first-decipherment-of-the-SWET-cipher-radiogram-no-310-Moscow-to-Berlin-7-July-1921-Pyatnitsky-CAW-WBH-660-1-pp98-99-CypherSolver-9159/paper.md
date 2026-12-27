---
title: "\"Так работать дальше невозможно\": the first decipherment of the Soviet SWET cipher radiogram no. 310, Moscow to Berlin, 7 July 1921, carrying a message from Pyatnitsky (CAW-WBH I.301.8.660/1, pp. 98–99, and 660/2, pp. 110–111; CypherSolver catalogue 9159)"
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

On 7 July 1921 Moscow sent the Soviet mission in Berlin an urgent SWET cipher radiogram, no. 310, addressed to the mission's head, Viktor Kopp. Polish radio intelligence took it down twice. The two receptions are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 1, PDF pp. 98–99, and part 2, PDF pp. 110–111).

The message is not Kopp's business. It carries a complaint from **Osip Pyatnitsky** of the Communist International, written in the last days of the Third Comintern Congress, to "Mirov" and "Thomas" in Berlin:

- **Delegates.** The sessions will close soon, and something (probably mandates) has still not come for "those who were with you". Pyatnitsky asks that they be sent at once with Skurko, with Sokolsky, or by courier. "The delay upsets all plans. I get no answer to my letters and telegrams. It is impossible to work like this any longer."
- **Visas.** Hilger, the German representative in Moscow, is refusing return visas to non-Germans; in future people should be sent with return visas.

**Priority.** CypherSolver lists the message as open. David Oranchak's survey of 21 December 2026 lists it as "not read". I found no reading, print or translation of it (section 2). **This is a first decipherment.**

The message was read with a column order already in CypherSolver's bank (order 079). It had resisted earlier attempts because the reception in part 2, the one catalogued, lost fourteen groups and garbled its indicators. A second reception, in part 1, was found here; its indicators name order 079 at both ends.

**67 of the 74 words are read exactly (90.5%).** Four more are restored by changing one letter pair; three short stretches are unread. Under the order, the text scores 0.796 on a Russian letter model. None of 500 shuffled versions of the message (best −0.886), and none of 500 random orders (best −0.877), comes near it.

# 1. The copies

**Witness B: part 1, PDF pp. 98–99 (Grudziądz station log).** This copy, not listed in the catalogue, was found here.

- **Heading:** "De moscou nr 107 w 136 7/7 18.5 Polpred Kopp Berlin nr 320 dringend swet". The number 320 is a slip for 310, as witness A and the groups show.
- **Closing:** "6 juli 1921 nr 4123/s Tschitscherin"; received by Kowalski, *starszy szeregowiec*. The "6 juli" is the drafting date; both copies were transmitted on 7 July.
- **Contents:** the opener 28046, then 122 groups and the counters 00025, 00050, 00075 and "00010". The last stands where 00100 belongs; witness A writes it the same way.

**Witness A: part 2, PDF pp. 110–111.** This is the copy in the CypherSolver catalogue (entry 9159), transcribed by D. Oranchak. Heading: "de moscou nr 107 w 136 – polpred Kopp berlin nr 310 dringend swet"; closing "7 juli 1921 nr 4123 – tchitcherin ar", received by Magdziarz.

**What went wrong in A.** Collated against B, witness A lost fourteen groups around the counter 00075 (from 82186 to 89091). Part of the stretch before the loss was then resent, so A reads as a muddle of repeated groups. That damage also changed the indicator groups as A records them (early 070/550, late 558/770), so no order in the bank seemed to fit.

**Framing from B.** Between 00075 and 00100 witness B has 31 groups. The six groups 09832 00926 31710 62562 79651 11282 are written twice running. Kept once, the block has its regular 25. The body is then 116 groups, or 560 digits after the indicator digits are taken out.

Following the published SWET routine, the third digit of body groups 1–10 and the two groups before the last carry the indicators:

- early indicators **079** and **558**;
- late indicators **558** and **079**.

The order is 079 and the length is **558 digits**, with two digits of fill. Both ends agree.

The transcription of B (`transcription_B.txt`) was made from the full-resolution page images inside the archive's PDF. No image is reproduced here.

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table. CypherSolver (Dan Bourdeau and contributors) edits it with its dispatches and a bank of column orders (`targets/swet1921`). The table is used here unchanged.
- **The order.** Order 079 (20 columns) is in CypherSolver's `swet1921/pool.tsv`, where it reads wire 225. It is used here unchanged; nothing new is claimed for it.
- **This message.**
  - CypherSolver catalogue 9159: "open" (commit 9f16294, 27 December 2026); no target folder; no issue or pull request names it.
  - D. Oranchak, "cyphersolver 6254 radiogram", §12 (update of 21 December 2026), row 9159: indicators "070/550 · 558/770", **"not read"**. His trial used another order ("new 028 (9173)").
  - His transcription of witness A (`swet_open/transcripts/9159.txt`) is the only earlier transcription. It is used here for the collation and credited.
- **Other searches,** 27 December 2026, 03:20–04:31 UTC: no text or reading of this message in
  - CypherSolver's files and its issues and pull requests (searched for 9159, Pyatnitsky, Skurko, Hilger, "radiogram 310", "SWET 079" and Mirov);
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab, JOPPA5/hcsolve, OrjanLax345/computational-philology-cryptanalysis and y22t19053/verified-archival-ciphers-oeis-2026;
  - the AI Decipherment Register (HCPortal), Zenodo and the web.
- **Print.** *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), does not print it. Its only Moscow-to-Kopp text of 7 July 1921 is an instruction on Afghan transit, printed as the annex to doc. 261. V. L. Chernoperov's study of the Narkomindel and the Comintern on the German line stops in May 1921.
- **A related message.** CypherSolver's `anchar1921` reads another telegram from Pyatnitsky to Thomas, about delegates' mandates (no. 253, in the ANCHAR system). It is a different message. It supports the reading "[мандатов?]" in section 4, which is not counted.

# 3. Collation and controls

**Collation.** B is the base text. Witness A agrees with B in most of the groups that both contain. At 38 group positions the two differ. Each of A's variants was tried in B's place. Four were taken, each because it turns a broken word into a real one:

| Body group | B | A taken | Effect |
|---|---|---|---|
| 22 | 03358 | 63358 | "вык работать" → "так работать" |
| 24 | 42434 | 42424 | "двансемь" → "два восемь" |
| 31 | 64183 | 04183 | "занныо" → "занные" |
| 35 | 03222 | 63222 | "обметно" → "обратно" |

No other variant was taken. The others either change nothing, or break a word that B reads well.

**Controls.**

- *Shuffled bodies.* The 116 collated body groups were shuffled 500 times and each was read under order 079. **None** reached the real score (best −0.886 against 0.796).
- *Random orders.* 500 random 20-column orders were applied to the real text. **None** came near (best −0.877).

`check.py` recounts every number in this paper from clones of CypherSolver and of Oranchak's repository.

# 4. The text

As decoded (`reading_literal.txt`):

```
от"пятницкого"нрдвавосемьсемнадля"мирова"копище"томасу".скоротоныжестзанные
заседаниязакроютсяасангещенетдлятехкоторыебылиувас.немедленновышлитеихсо"ск
урко"зптс"сокольским"иликурьером.задержлпутаетвсекартве.намоиписьмаителегра
ммыяответанеполучаютакработатьдальшеневозможно.ждзнемедленногоответаабзацнр
двадевятьнольсегодняузналичто"хильгер"отказываетнегерманцамвизыобратно.впре
дьнаправляитекнамсобратнымивизами```

(Line breaks fall every 75 letters and are not in the text. The SWET table writes й as и.)

Read (word division, capitals and punctuation are editorial; [ ] marks a restored word or letters, […] an unread stretch):

> От «Пятницкого». Нр два восемь […]. Для «Мирова», копи[ю] «Томасу». Скоро […] заседания закроются, а […] ещё нет для тех, которые были у вас. Немедленно вышлите их со «Скурко», зпт, с «Сокольским» или курьером. Задерж[ка] путает все карт[ы]. На мои письма и телеграммы я ответа не получаю. Так работать дальше невозможно. Жд[у] немедленного ответа. Абзац. Нр два девять ноль. Сегодня узнали, что «Хильгер» отказывает негерманцам визы обратно. Впредь направляйте к нам с обратными визами.

> "From Pyatnitsky. No. two eight […]. For Mirov, copy to Thomas. Soon […] the sessions will close, and there are still no […] for those who were with you. Send them at once with Skurko, comma, with Sokolsky, or by courier. The delay upsets all plans. I get no answer to my letters and telegrams. It is impossible to work like this any longer. I await an immediate answer. Paragraph. No. two nine zero. Today we learnt that Hilger is refusing return visas to non-Germans. In future send [people] to us with return visas."

**Count** (`words.tsv`): **74 words**, of which:

- **67 literal (90.5%)**;
- **4 restored**, each by one letter pair: копию (copy "копище"), задержка ("задержл"), карты ("картве"), жду ("ждз");
- **3 unread**:
  - *семна*, after "два восемь": probably the end of the number;
  - *тоныжестзанные*, after "скоро": perhaps "[кон]гресса" and an adjective;
  - *сан*, before "ещё нет": perhaps "мандатов", as in the related telegram no. 253 (section 2).

Telegraphic words (зпт, абзац, нр) count as words, as in CypherSolver's SWET texts. Names in quotation marks are written that way in the cipher.

# 5. Notes

- **The writer.** Osip Pyatnitsky ran the Comintern's international liaison work. The Third Congress of the Comintern met in Moscow from 22 June to 12 July 1921. "Скоро … заседания закроются" fits a message written in its last week.
- **The addressees.** "Thomas" is the cover name of the head of the Comintern's West European Secretariat in Berlin. "Mirov" is probably the Comintern liaison man Mirov-Abramov; I have not confirmed that he was in Berlin in July 1921. The message travels on the Narkomindel's cipher channel to Kopp's mission, as other Comintern traffic did that year.
- **The people sent.** Skurko and Sokolsky are not identified.
- **Hilger.** Gustav Hilger headed the German office for prisoners of war in Moscow, which then served as Germany's representation there. The last paragraph says that people sent from Berlin were reaching Moscow without a way back.
- **The numbers.** "Нр 28[…]" and "нр 290" are serial numbers of the Comintern's own telegrams, not of the radiogram.

# 6. Limits

- One reader made the transcription of witness B and the reading. Witness A's transcription is Oranchak's; no one else has checked B's.
- The four collated groups are chosen because they make words. Each has the authority of the second copy, but the choice between the two copies is mine.
- The control tests the order, the framing and the collation as a whole; it does not prove each word.
- The identifications in section 5 come from general knowledge of the period. They are not drawn from this message or from archival research.
- The Comintern's own files (RGASPI, fond 495) and published Comintern document collections were not consulted.

# 7. Data

The data file holds:

- the transcription of witness B and the key (order, length, fill, framing, collation);
- the decoded text and the word list;
- a script that recounts every number above (`check.py`, with its output).

The SWET table is not copied. It is CypherSolver's `targets/swet1921/key.tsv`, used unchanged (MIT licence). Witness A's transcription is not copied either; `check.py` reads it from Oranchak's repository.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 1, PDF pp. 98–99, <https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=98>; part 2, PDF pp. 110–111, <https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=110>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entry 9159; `targets/swet1921` (SWET table recovered by Craig Vander Galien; order bank `pool.tsv`); `targets/anchar1921`; commit 9f16294, 27 December 2026. MIT licence.
- D. Oranchak, "cyphersolver 6254 radiogram" (report of 19 December 2026, updated 21 December 2026), §12 and `swet_open/transcripts/9159.txt`, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; repository doranchak/misc-crypto-mysteries, commit dbacf13.
- *Dokumenty vneshnei politiki SSSR*, vol. IV (Moscow, 1960), doc. 261 and annex, <https://dvp.sssr.su/IV.pdf>.
- V. L. Chernoperov, "Дуализм отношений НКИД РСФСР и Коминтерна на германском направлении в 1920–1921 годах", <https://elib.bsu.by/bitstream/123456789/322611/1/chernoperov.pdf>.
- J. Riddell, ed., *To the Masses: Proceedings of the Third Congress of the Communist International, 1921* (Leiden: Brill, 2015).
