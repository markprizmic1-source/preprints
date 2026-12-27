---
title: "\"Раевский весьма хорошо сориентирован во всей европейской политике\": the Berlin SWET cipher radiogram no. 263 of 19 April 1921, recommending Raevsky and signed Mikhalsky, read from a complete second reception with Order 015 (CAW-WBH I.301.8.660/4, pp. 8–9 and 93–95)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v2, 27 December 2026 (corrects the statement on Order 015 in v1)
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

The Berlin SWET radiogram no. 263 of 19 April 1921, addressed "Tschitscherin Moskau", survives in two Polish receptions in the Central Military Archive, Warsaw (CAW-WBH I.301.8.660, part 4).

- The first (PDF pp. 8–9) breaks off after 133 of 195 body groups. The indicators that name the column order and length are carried partly in the closing groups, so they could not be read from it.
- The second, a repeat received on 4 May (PDF pp. 93–95), is complete.

From the complete copy, the indicators name **Order 015** (23 columns) and **954 digits** at both ends. **The order is not new: David Oranchak published it on 21 December 2026**, recovered from another radiogram (no. 276 of 20 April 1921). It was found again in the author's project from no. 370 of 13 May 1921. Priority for the order is his. On no. 263 it gives clear Russian with the SWET table recovered by Craig Vander Galien. A local search started from the order leaves it unchanged.

**110 of 122 words are exact (90.2%).** The other 12 each need a repair of one cipher pair, and none is unread. None of 999 shuffled versions of the message, and none of 999 random column orders, comes near the real score.

The message continues no. 262. The writer recommends one Raevsky: well versed in European politics, an excellent judge of Polish politics, with wide connections in Poland. Raevsky could come via Danzig and live legally in Poland, keeping regular open contact "with you", perhaps as a Siberian, a personal friend or an organizer of firms trading with Russia. The writer can spare him for at most two months. He asks for leave to communicate by radio and courier with Berlin and Vienna, and refers to Walecki for details. A note for Chicherin follows: the writer is leaving for two weeks' medical treatment, and Raevsky will stand in for him. It is signed **Михальский** (Mikhalsky).

To my knowledge the message itself has not been read before: Oranchak lists it as not read. The limits of that check are in section 6.

**Version note.** Version 1 (10.5281/zenodo.25672357) said that Order 015 had not been published before. That was wrong. Version 2 corrects it. The transcriptions, the order itself, the reading, the count and the controls are unchanged.

# 1. The copies

**P1** (CAW-WBH I.301.8.660, part 4, PDF pp. 8–9). A Polish reception of "funkspruch nr 263 vom 19 april 1921 swet", opener 60428. It holds 133 body groups and breaks off at "… 91581 57390 42624". Read from P1 alone, the closing indicators (a nonsensical 261/280) come from groups that are not the true last ones.

**P2** (same file, PDF pp. 93–95; pencil folios 512–514). A reception form "odebrano 4. V. 1921, 10 godz. 20 min.", headed "nr 292 berlin w 213 – tschitscherin moskau – funkspruch nr 263 vom 19 april 1921 swet 60428 …". It ends "… 92485 30210 kopp ar". Page 95 is in a second clerk's hand.

- All seven counters stand where they should: after every 25 groups, the opener counting in the first block. The second counter is written "00950".
- That leaves **195 body groups, 955 digits**.
- In the 133 groups the two copies share, they differ in 3.

No image is reproduced here.

# 2. Indicators and key

By the published SWET routine, the third digits of body groups 1–10 and of the two groups before the last give the indicators. In P2 they read **015 / 954** at the start and **957 / 015** at the end.

- The order is **015**.
- The length is 954. The late copy's 957 exceeds the 955 digits present, so it is a one-digit slip. With 954, the fill is 1.

**Order 015** (width 23), as the transmitted blocks are written into the grid (column numbers from 0):

> 4 20 22 13 16 18 10 8 15 12 14 17 11 21 9 2 7 19 5 1 6 0 3

- **Source.** David Oranchak published this order on 21 December 2026, as "new 013 (9074)" in his table `new_orders.tsv`. He recovered it from no. 276 of 20 April 1921 (CypherSolver catalogue 9074), whose indicators read 013 at the start and 015 at the end; he files it as 013. The author's project found it again, by search, from Berlin no. 370 of 13 May 1921 (catalogue 6539). The two are identical in all 23 positions. He published it first.
- **CypherSolver.** The order is not in CypherSolver's SWET bank (commit bee4d18c4): `pool.tsv`, `wires.json`, the `swet1921_latin` orders and the single-dispatch keys.
- **Check on no. 263.** A four-letter polish started from Order 015 on no. 263 (swaps and moves of columns) does not change it.

**Table.** CypherSolver `targets/swet1921/key.tsv`, recovered by Craig Vander Galien, used unchanged.

# 3. Collation

The text is P2's, with six readings settled as follows (`collation.tsv`):

- **Two copies differ (3 points).** At body groups 10 and 75, P1's reading is taken, because it gives "шесть" (in "нр два шесть два", no. 262) and "недели", where P2 gives "мест" and "нельли". At 100, P2's reading is kept; P1's would turn "недели" into "недеши".
- **P2 only (3 points),** on p. 95, where the second clerk's figures allow two readings:
  - the third figure of 03?91 is written over, 4 on 7;
  - the fourth figure of 74?41 has the shape of this clerk's 4;
  - the last figures of 355?1 are two plain strokes, his 1.
  The readings 03491, 74241 and 35571 give "Польше", "приехал" and "Раевский".
- **Not adopted.** One group (62527) would give "связь" as 62521, but the scan shows the clerk's 7. It is kept as written.

**Score** on the Russian trigram measure of `check.py`: P2 as transcribed 0.940; collated 0.974.

**Effect on the count.** Without the three P2-only readings the count is 107 of 122 (87.7%).

# 4. The text

As decoded (`reading_literal.txt`), with stops shown as full stops:

| `рородследнрдвашестьдва.раевскиивесмахорошосориентированвовсеиевр`
| `опеискоиполитикепревосходныизнатокпольскоиполитикиимеетшеткиераз`
| `нообразныесвязивпольшевесмаопытныиисамостоятельныиполитикприехал`
| `бычерезданцигимеетвозможностьлегавоноижизнивпольшемогбыподдержив`
| `атьнывамисистематическуюявнуюсвябаьевентуальноиякачестесибирякал`
| `ичногодругаилиорганизажерапредприятиидляторговлисроссиеи.могубез`
| `растроистваработыотпуститьегомаксимумнадвамесяца.ноетодостмоточн`
| `окрометогораевскиимогбыотвременидоияременизаезжатьквамвсевремяпо`
| `ддерживатьконтактсомною.установитеправосообщатсяпорадиоикурерами`
| `сберлиномивеною.вседеталиораевскомможетеполучитьотвалецкого.чиче`
| `рину.уезжанадвенеделилечитсязамещатьбудетменяраевскии.михальскии`
| `.`

Read. Word division, capitals and punctuation are editorial; [word] is a one-pair repair:

> [Прод.] след. Нр два шесть два. Раевский весьма хорошо сориентирован во всей европейской политике, превосходный знаток польской политики, имеет [широкие] разнообразные связи в Польше, весьма опытный и самостоятельный политик. Приехал бы через Данциг, имеет возможность [легально] и [жить] в Польше, мог бы поддерживать [с вами] систематическую явную [связь], эвентуально и [в] [качестве] сибиряка, личного друга или [организатора] предприятий для торговли с Россией. Могу без расстройства работы отпустить его максимум на два месяца, но это [достаточно]. Кроме того, Раевский мог бы от времени до [времени] заезжать к вам, все время поддерживать контакт со мною. Установите право сообщаться по радио и курьерами с Берлином и Веною. Все детали о Раевском можете получить от Валецкого. Чичерину. [Уезжаю] на две недели лечиться, замещать будет меня Раевский. Михальский.

> "Continued. No. 262. Raevsky is very well oriented in all European politics, an excellent judge of Polish politics, has wide and varied connections in Poland, a very experienced and independent politician. He would come via Danzig, is able to live legally in Poland, and could keep up systematic open contact with you, possibly also as a Siberian, a personal friend or an organizer of enterprises for trade with Russia. I can release him without upsetting the work for two months at most, but that is enough. Besides, Raevsky could visit you from time to time and keep in contact with me all the time. Establish the right to communicate by radio and couriers with Berlin and Vienna. All details about Raevsky you can get from Walecki. To Chicherin: I am leaving for two weeks for treatment; Raevsky will stand in for me. Mikhalsky."

**Count** (`words.tsv`): 122 words, the telegram words "прод", "след" and "нр" counted as words.

- **110 are literal (90.2%).**
- 12 need a repair of one cipher pair. They are listed in brackets above.
- None is unread.

Most of the repaired words fall in groups where P1 and P2 agree, so those errors were in the text as sent.

**Notes.**

- The spellings "весма", "сообщатся" and "курерами", without the soft sign, are counted as literal. They recur and look like the sender's habit.
- **Context.** Two dispatches read in CypherSolver's SWET edition mention the same people. No. 308 (28 April 1921) and no. 354 (7 May 1921) are reports on Polish politics, each closed by the name Раевский. No. 354 also refers to a no. 103 "from Mikhalsky". So Raevsky signs such reports in late April and May, as this message says he will while Mikhalsky is away.
- **Names.** Walecki is probably Henryk Walecki of the Polish Communist Party, but the message gives only the surname. Who "Mikhalsky" and "Raevsky" were is not established here; both may be cover names.
- The heading is Polish and reads "tschitscherin moskau". The text is a recommendation and a request; it does not report whether either was acted on.
- No. 262, which this continues, has not been identified.

# 5. Controls

All are recounted by `check.py`, with fixed random seeds.

- **Shuffled bodies.** With Order 015 fixed, none of 999 shuffled versions of the collated body reaches 0.974. The best is 0.104.
- **Random orders.** On the collated text, none of 999 random 23-column orders reaches 0.974. The best is 0.108.

# 6. Limits

- One reader made both transcriptions and the reading. There is no blind second transcription.
- From group 133 to the end the text rests on P2 alone. Three of its groups were read as one of two visible alternatives, chosen by the word that results (section 3).
- Order 015 was recovered by search from other messages, by Oranchak and again in the author's project, and is confirmed here. It is not taken from a key of the time.
- Print sources and the Polish and Russian party archives were not searched for a clear copy.

# 7. Data

The data file holds:

- the two transcriptions and the collated text;
- the collation table and the key (order, length, fill, source);
- the decoded text and the word list;
- `check.py`, which recounts every number above from a clone of CypherSolver, with its output.

The table itself is not copied. It is CypherSolver's `targets/swet1921/key.tsv`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 4, PDF pp. 8–9 and 93–95. Scan: <https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=93>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver> (MIT licence), commit bee4d18c4, 27 December 2026:
  - catalogue entries 6459 and 6539;
  - `targets/swet1921`: the SWET table recovered by Craig Vander Galien (`key.tsv`), the indicator rows (`decimal.txt`), and the texts of nos. 308 and 354 (`texts/308`, `texts/354`).
- D. Oranchak, "CypherSolver 6254 radiogram", section "The other open SWET entries", 21 December 2026, where 6459 is listed as not read: <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen>; column order in `cyphersolver-6254-radiogram/swet_open/new_orders.tsv`, repository doranchak/misc-crypto-mysteries, commit dbacf13.
