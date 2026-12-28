---
title: "«На запросы Аксельрода вы не отвечаете»: Chicherin's SALAMBO cipher radiogram 97251 to Kopp of 24 November 1920 on German firms and the Soviet envoy in Kaunas, read in part with the key-97 order (CAW-WBH I.301.8.660, part 7, p. 71; CypherSolver catalogue 9211)"
author: "Mark Vladimir Prizmic"
date: "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029 · 28 December 2026 · Working paper, version 1"
---

## Abstract

A SALAMBO letter radiogram from Chicherin in Moscow to Viktor Kopp in Berlin, dated 24 November 1920, survives as a single handwritten copy taken at the Polish station in Toruń (Central Military Archive, Warsaw, CAW-WBH I.301.8.660, part 7, PDF p. 71; CypherSolver catalogue 9211). Its indicator 97251 gives key number 97 and 251 letters. The 18-column order for key 97, which I recovered from Kopp's radiogram no. 645 (catalogue 6646; Zenodo 10.5281/zenodo.25676071), opens it. **This is therefore not a first break of the key.** Against shuffled orders the key scores z = 12.3 (z = 11.0 when the lost letters are re-fitted for every shuffled order). The copy is poor: about a third of the letters were received wrongly. Of 41 counted words, 12 come letter-perfect from the key (29.3%). With the copyist's look-alike letters corrected and one shifted column repaired, 35 are read (85.4%), and 6 stretches remain unread. The message relays a report of Aleksandr Aksel'rod, the Soviet envoy in Kaunas: representatives of German firms come to him and say they cannot get a hearing at "your" (or "our") office; and it reproaches Kopp, "you do not answer Aksel'rod's inquiries". To my knowledge this is the first reading of this message.

## 1. Source

- **Archive.** Centralne Archiwum Wojskowe, Wojskowe Biuro Historyczne, Warsaw: I.301.8.660, part 7, PDF p. 71 (Toruń form 2896).
- **Form.** A Toruń "Radjotelegram" form, received 25 November 1920 at 04:43 and written out by hand. The clear heading reads, as far as I can read it: "de moscou nr 407 w 86 le 25/11 … berlin … kopp numer 378 vashi 527 ot 20 noiabria i esce drugaia ot 20 noiabria nomer propuscen ne raschifrovyvaietsia stop" ("378: your 527 of 20 November and another of 20 November, number omitted, cannot be deciphered. Stop"). Then comes the boxed word *salambo* and the spoken indicator "deviat sem dva piat odin". The close reads "… 97251 24 november 1920 nummer 9416 – tchitcherin ar".
- **Transcription.** 49 groups and 244 letters, with three dots written on the form for lost letters (two in *xei . . zx*, one in *it . vr*). I read the form twice; a second, independent reading was made from the image alone. The two disagree at 21 letters. Each disagreement was scored separately under the key against 20 shuffled orders, and the independent reading was adopted in the 5 places where it scored better (`transcription.txt` marks them). The page image is not reproduced here.

## 2. Key and length

SALAMBO indicators give the key number in their first two figures and the length in the rest (CypherSolver pull request #3206, "KKLLL key-book rule").

- **Key.** Key 97 is the 18-column order I recovered from catalogue 6646 (`key.json`). It is applied here unchanged. Every one of the 153 orders that differ from it by one swap of two columns scores lower.
- **Length.** After the column-9 repair below, the copy has 243 letters, 8 short of 251. The lost letters (`stream.txt`) are: one at the dot in *it . vr*; five in or just before the damaged group *xei . . zx*, where the form shows two dots; one from the column-9 repair; and one near the end. Six of the positions were chosen by a search that scores every placement under the key.
- **One shifted column.** In plain column 9, rows 2 to 4 each need the letter from the row below (*germauslih*, *?vliaiutsia*, *?hto*). One extra letter (an *l*) and one lost letter in that wire block account for all three; the score rises from −3.178 to −3.142 per letter.
- **Control.** The key scores −3.142 per letter with a Russian four-letter model (see Data). 200 random orders of the same 18 columns give −5.795 on average (sd 0.216, best −5.280): z = 12.3. If the lost letters are re-placed by the same search for each of 30 random orders, they give −4.840 on average (sd 0.154, best −4.518): z = 11.0.

## 3. Text

The letter scheme of SALAMBO in this traffic: ж = *j*, х = *h*, ц = *c*, ч = *ch*, щ = *sc*, ь = *q*; *x* stands for a stop. Brackets mark letters or words supplied; [?] marks a stretch not read.

> [?] Аксельрод сообщает, [что?] представители германских фирм являются к нему, заявляют, что добиться приема [в] вашей конторе не могут тчк. На запросы Аксельрода [?] вы не отвечаете. Тек[с]т изложен мое[м] сообщен[ии] для сведения точка. [?] [?] восемь тире шесть четыре семь [?].

*English.* Aksel'rod reports [that] representatives of German firms come to him and declare that they cannot obtain a hearing at your office. Stop. To Aksel'rod's inquiries [?] you do not answer. The text is set out [in] my message, for information. Stop. [?] eight – six four seven [?].

**Who is meant.** Aleksandr Efremovich Aksel'rod was the first Soviet envoy in independent Lithuania: he arrived in Kaunas on 31 August 1920 and was recalled on 8 March 1921 (Z. Butkus, "Pirmasis sovietų pasiuntinys Lietuvoje A. Akselrodas: diplomatinės veiklos pusmetis (1920 m. rugsėjis – 1921 m. kovas)", *Lietuvos istorijos metraštis 1996*, Vilnius 1997, pp. 120–136). His own cipher traffic with Chicherin and Karakhan from Kaunas in January to March 1921 is listed in the CypherSolver survey of the same Warsaw file (catalogue 6932–6940). Butkus does not mention German firms or this message.

**Doubtful points.** *вашей* rests on two r/v slips (*rashei*); *нашей* ("our office") fits the letters equally well. *фирм* needs n→r, not a usual slip in this hand. The opening *сообщает* is supported by 9 of 14 letters in place (6 at best anywhere else in the text); *вы не отвечаете* by 10 of 14 (3 at best elsewhere). The numbers at the end are read word by word but their sense is not established. The last letters (*gilejovee*) may be "… и Лежаве", "and to Lezhava", the deputy commissar for foreign trade (6 of 8 letters; 3 at best elsewhere); this is not counted.

## 4. Count

The count is made by `check.py` from `words.tsv`, whose received stretches rebuild the 251-letter decryption exactly. The stop tokens *x* are not counted.

| | words | share |
|---|---|---|
| letter-perfect from the key | 12 | 29.3% |
| read with letters corrected, gaps filled or the column-9 shift repaired | 23 | |
| **read in all** | **35** | **85.4%** |
| not read | 6 | 14.6% |
| **total** | **41** | |

Most corrections are this hand's look-alikes: u/n, a/d/o, q/g, r/v, e/c, i/e, t/l. The full list is in `words.tsv`.

## 5. Prior work and limits

**Prior work.** On 28 December 2026 (04:24–05:27 UTC) I checked the following:

- the CypherSolver repository at commit 62bc470cf (05:11 UTC), its catalogue, notes, issues and pull requests (9211 is listed as open; no target holds it; issue #3665 reserves catalogue 12101–12145, which does not include it);
- D. Oranchak's repository and the repositories of prinz-ai, aaymeloglu, NoAutopilot and OrjanLax345;
- the AI Decipherment Register;
- Zenodo, and a web search in Russian and English;
- in print, Butkus 1996 (above).

None holds a reading of this message. *Dokumenty vneshnei politiki SSSR*, vol. III, was not searched.

**Limits.** The reading rests on one handwritten copy with many reception errors and eight lost letters, six of them placed by fit. It should be checked by a reader of Russian.

## Acknowledgements and data

- The key-97 order is from my paper on catalogue 6646 (Zenodo 10.5281/zenodo.25676071); the indicator rule is from CypherSolver pull request #3206.
- The archival page was catalogued by Daniel Bourdeau's CypherSolver survey, whose Warsaw index also identified Aksel'rod's Kaunas traffic.
- The letter model is built from Russian texts and decryptions published in the CypherSolver repository (`build_corpus.py`).
- Data files: transcription.txt, stream.txt, key.json, decryption.txt, words.tsv, col.py, lm.py, build_corpus.py, check.py, gap_control.py and check_output.txt.
