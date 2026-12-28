---
title: "\"Во избежание недоразумений\": a fuller reading of the Soviet SWET cipher radiogram no. 187, Karakhan to Lutovinov, Moscow to Berlin, 7 May 1921, from two Polish receptions (CAW-WBH I.301.8.660/5, pp. 36–37, and 660/4, pp. 134–136; CypherSolver catalogue 6624)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 28 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 7 May 1921, the day after the Soviet–German provisional agreement was signed in Berlin, Moscow sent Yuri Lutovinov at the Soviet mission in Berlin a SWET cipher radiogram numbered 187 (Moscow reference 2194/s), signed by Lev Karakhan. CypherSolver lists it as catalogue 6624, under the number "182".

**Priority.** This is **not a first decipherment.** David Oranchak found the column order (073) and gave an English summary in December 2026 (section 2). This paper gives a fuller text, with a word-by-word count, and uses a **second reception that was not known before**.

**What is new.**

- A second Polish reception of the same message, in another part of the same file (I.301.8.660/4, pp. 134–136). It breaks off after 99 of the 124 body groups.
- Five places where the two copies or the handwriting settle a doubtful group, without changing Oranchak's order.

**How much is read.** 62 of 70 words exact (**88.6%**), 6 more with a single wrong or lost letter pair, 2 unread. None of 999 random column orders of the same width comes near the reading's score.

**Content.** The message continues an earlier one. It concerns the former German steamers detained in Petrograd when war broke out in 1914, which Germany did not take back in 1918 because they were out of repair. Since the annulment of the Brest treaty they are not to be handed back; even so, Moscow wants an assurance that, when they are sent abroad, they will not be sequestered. Only then will repairs begin.

# 1. The two copies

Both copies were taken down at the Polish station in Toruń ("z msp do poz"). No image is reproduced here.

**Copy A: I.301.8.660, part 5, PDF pp. 36–37** (Toruń file 3402, received 12 May 1921, 22:30).

- Heading: "nr 113 w 144 – berlin maassenstrasse neun lutovinov nr 187 swet".
- Closing: "karachan 7 mai 1921 nr 2194/s ar".
- The catalogue reads the dispatch number as 182; the sheet has 187, whose last figure carries this hand's crossbar for 7. CypherSolver's no. 182 of the same day (catalogue 9095, Moscow 2159/s, to Litvinov) is a different message.
- Transcription: D. Oranchak's (`swet_open/transcripts/6624.txt`), checked against the scan and used without copying it here.

**Copy B: I.301.8.660, part 4, PDF pp. 134–136** (Toruń file 3404, sheets 553–555, received 12 May 1921, 19:05).

- Heading: "de moskau nr 113 w 144 – berlin maassenstr. neun nr 187 swet 24680 91909 …".
- Page 136 holds only one row. The copy stops after the group corresponding to A's body group 99; the last 25 groups and the closing were not taken down on this copy.
- Not in the CypherSolver catalogue, its indexes, or Oranchak's transcripts. Transcribed here (`transcription_copyB.txt`).

The two copies differ in 22 group positions within B's extent, mostly single digits. B also marks one group as lost (".....") and writes out in full, as 11119, a group that A gives with four figures (1119).

**Indicators.** By the published SWET routine (third digit of body groups 1–10; the two groups before the last), copy A gives **073 / 598** at the start and **073 / 598** at the end. Length 598 with order 073 (width 20).

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table; CypherSolver (Dan Bourdeau and contributors) keeps it with its dispatches and a bank of column orders (`targets/swet1921`). The table is used unchanged.
- **This message.** D. Oranchak, "cyphersolver 6254 radiogram", §12 (21–23 December 2026), row 6624: indicators "073/598 · 073/598", **"read in part (bank order)"**, order 073 found by a joint fit on catalogues 9012 and 9150 (`swet_open/results/joint_073.json`), with this English gist: "German steamers detained in Petrograd …; after the annulment of the Brest treaty they are not subject …; assurance that our goods sent abroad will not be sequestered (partly garbled)". His order is used here unchanged; nothing new is claimed for it.
- **Other searches,** 28 December 2026, 04:26–06:10 UTC: no other reading of this message in CypherSolver (commit 526a3b1, 28 December 2026: catalogue, `targets/`, `RESULTS.md`, issues and pull requests for 6624, 2194/s and "radiogram 187"); in prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab, JOPPA5/hcsolve, OrjanLax345/computational-philology-cryptanalysis and y22t19053/verified-archival-ciphers-oeis-2026; in the AI Decipherment Register (HCPortal), Zenodo, or the web.
- **Print.** *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), prints Soviet documents of 3–7 May 1921 (including the agreement of 6 May) but not this message; its text was searched for "пароход", "секвестр" and "Лутовинов".

# 3. Readings that differ from the transcription

The order and the table are never refitted. Five kinds of change are made, each for a stated reason.

1. **The writer's 5 and 1.** In copy A the cap of a 5 runs on into a following 1, which then looks like an uncrossed 7; this writer crosses his 7s. Oranchak notes the same habit in this hand for catalogue 9096. Read accordingly: 57430 → **51430**, 57215 → **51215**, 70574 → **70514**; and the uncrossed first figure of 79234 → **19234**. Each change turns a garbled word into an exact one (имеются, один twice, случ…).
2. **From copy B.** 21219 for A's 21319 (gives "этом" and "случае"); 46430 for A's 46480 ("избежание"); 11119 for A's four-figure 1119.
3. **A blend.** A reads 34219, B 32349. The reading 34249 takes A's second and third figures and B's fourth; every figure is attested in one copy. It gives "четыре" and leaves the neighbouring words intact. B's own group breaks two of them.
4. **A surplus digit in the transmission.** The 11th body group is 85991 in A and 85891 in B. Dropping its third figure gives the same group, 8591·, in both, and the message length then matches the indicator with one digit of fill. Both copies carry the surplus figure, so it was in the signal, not in either reception.
5. Where B differs from A in any other place, A's group gives the better word and is kept. These choices are listed in `check.py`.

# 4. The text

As decoded (`check_output.txt`; _ marks a pair with a lost digit). The SWET table writes й as и and ъ as ".

```
прод.кромеимеютсябывшиегерманскиепароходызадержанныевпетроградеприоб"явлениивои
ныодиндевятьодинчетырегощеуинепрингатыегерманиеиводиндевятьодинвосемьгодуввидун
еисправностизптпеслеаннулированиябрестскогодоговораонивыдаченеподлежатоднаковоиз
бежаниенедоразумениижелательноиотносительноихполуч_тьуверенностьч_вслучмоепосылк
изаграницунебудутподвергнутысеквеструзптлишьветомслучаеприступимкремонуу.прошуск
орогоответа
```

**Reading.** Word division is editorial; [ ] marks letters restored at a marked word, or (in "Кроме [того]") a word the telegram leaves out.

> Прод[олжение]. Кроме [того] имеются бывшие германские пароходы, задержанные в Петрограде при объявлении войны 1914 [гощеу: года?] и не прин[я]тые Германией в 1918 году ввиду неисправности. П[о]сле аннулирования Брестского договора они выдаче не подлежат, однако во избежание недоразумений желательно и относительно их получ[и]ть уверенность, ч[то] в случ[ае] … посылки за границу не будут подвергнуты секвестру; лишь в этом случае приступим к ремон[т]у. Прошу скорого ответа. [Карахан]

**Translation.** Continuation. There are also former German steamers that were detained in Petrograd when war was declared in 1914 and were not accepted by Germany in 1918 because they were out of repair. Since the annulment of the Brest treaty they are not subject to handing over; but to avoid misunderstanding it is desirable to obtain an assurance regarding them too, that in case of [their being] sent abroad they will not be subjected to sequestration. Only in that case shall we begin repairs. I ask for a quick answer. [Karakhan]

**Count** (`words.tsv`). 70 words; "зпт" (comma) is counted as a word, as in the SWET editions.

- **62 exact (88.6%).**
- **6 marked**, each with one wrong or lost pair: прин[я]тые, п[о]сле, получ[и]ть, ч[то], случ[ае], ремон[т]у. The groups behind принятые, после and ремонту are clear on both copies or on the one copy that has them, so these slips were in the transmission. Получить and что fall on a group with two figures lost ("6··61"), beyond the end of copy B.
- **2 unread**: "гощеу" after "четыре" (probably "года" with a further slip) and "мое" after "случ…".

Under order 073 the reading scores −2.33 on a Russian letter-trigram model trained on the published SWET decryptions (copy A as transcribed: −2.95). None of 999 random width-20 orders reaches −3.29.

# 5. Notes

- **The steamers.** German merchant ships caught in Russian ports in August 1914 were held for the duration of the war. After Brest-Litovsk (March 1918) they were due to be returned; the Brest treaty was annulled by Soviet Russia in November 1918. This message takes the line that the annulment ended any duty to hand them over, while asking Berlin for an assurance against seizure if they were sent abroad, presumably for repair or trade.
- **The date.** 7 May 1921 is the day after the Soviet–German provisional agreement of 6 May on trade and the exchange of representatives, which is printed in DVP vol. IV. The message reads as one of the practical questions that followed it.
- **The first half.** The message opens "прод." (continuation), so a no. 186 should precede it. It was not found: not in I.301.8.660/4 pp. 90–140 or 660/5 pp. 30–40, in CypherSolver's indexes, in Oranchak's transcripts, or among the American M316 copies of Moscow–Berlin traffic of 6–9 May.

# 6. Limits

- **Two copies, one incomplete.** Copy B stops at A's group 99. The last 25 groups rest on copy A alone.
- **The blend 34249** (section 3) is a choice between the two copies' figures, made by the resulting word.
- **Three marked words** (принятые, после, ремонту) can only be corrected by sense: both copies, or the only copy, show the figures as transcribed.
- **Readers.** Copy A's transcription is Oranchak's; copy B's and the reading are mine. No one else has checked copy B against the scan.
- **Not consulted:** the Moscow originals (AVPRF); *Москва–Берлин*, vol. 1 (2011); *Sovetsko-germanskie otnosheniia*, vol. II.

# 7. Data

The data file holds:

- the transcription of copy B;
- the word list with the status and reason for each word;
- a script that recounts every number above from clones of CypherSolver and of Oranchak's repository (`check.py`, with its output).

The SWET table and copy A's transcription are not copied. They are CypherSolver's `targets/swet1921/key.tsv` (MIT licence) and Oranchak's `swet_open/transcripts/6624.txt`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 5, PDF pp. 36–37, <https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=36>; part 4, PDF pp. 134–136, <https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=134>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entry 6624; `targets/swet1921` (SWET table recovered by Craig Vander Galien); commit 526a3b1, 28 December 2026. MIT licence.
- D. Oranchak, "cyphersolver 6254 radiogram" (updated 21–23 December 2026), §12, `swet_open/transcripts/6624.txt`, `swet_open/results/joint_073.json` and `notes.json`, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; repository doranchak/misc-crypto-mysteries, commit dbacf13.
- *Dokumenty vneshnei politiki SSSR*, vol. IV (Moscow, 1960), <https://dvp.sssr.su/IV.pdf>.
