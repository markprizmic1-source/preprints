---
title: "«Для Томаса от Кобецкого»: a fuller reading of Chicherin's SWET cipher radiogram no. 309 to Kopp, 4 July 1921, on Lyuba Dimitrova's journey to Moscow (CAW-WBH I.301.8.660/2, p. 26; CypherSolver catalogue 9181), first read in part by D. Oranchak"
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

On 4 July 1921 Chicherin's commissariat sent the Soviet representative in Berlin, Viktor Kopp, a short SWET cipher radiogram: no. 309, Moscow registry 4012/s. The Polish radio service took it down, and its copy is in the Central Military Archive in Warsaw (CAW-WBH I.301.8.660, part 2, PDF p. 26). **D. Oranchak transcribed it, found that CypherSolver's SWET column order 095 applies, and published a partial decode** in which the middle of the message reads: *спросите Алкалая, выехала ли [в] Москву Люба Митрова и когда* ("ask Alkalai whether Lyuba Mitrova has left for Moscow, and when"). The opening and the last third stayed garbled.

This paper gives a fuller reading of the same message with the same table and order. The received digits contain reception errors; eleven digit changes, ten of them one Morse element from the received figure, turn the garbled stretches into Russian:

> Для Томаса от Кобецкого. Спросите Алкалая, выехала ли [в] Москву Люба Дмитрова, и когда. Нр два семь шесть. Абзац. Ваш пять [...] три не расшифровывается.
>
> "For Thomas from Kobetsky. Ask Alkalai whether Lyuba Dmitrova has left for Moscow, and when. No. 276. Paragraph. Your no. 5[.]3 cannot be deciphered."

**Of 24 words, 16 are read as received (66.7%) and 7 need an emendation; one number word is unread (23 of 24 read, 95.8%).** The emendations are supported by phrase controls on 100 shuffled versions of the message, and by three messages of the same series already read in the CypherSolver repository, above all Litvinov's no. 273 of 17 June 1921: *Для Томаса от Коларова и Кобецкого. Сообщите Алкалаю, чтобы передал Любе Димитровой пять тысяч марок…*. The message is thus a Comintern instruction from Mikhail Kobetsky to "Thomas" (Jakob Reich, the Comintern's West European Secretariat in Berlin), sent through Chicherin's diplomatic channel, and a complaint about an undecipherable Berlin dispatch.

# 1. The copy

CAW-WBH I.301.8.660/2, PDF p. 26, upper message, written in purple pencil, six groups to a row:

- Heading: *rpt de moscou nr 56 w 54 le 6/7 3/55 polpred kopp berlin – no 309 swet* ("rpt de moscou" is the relay prefix of this station; it does not mean a repeat).
- 41 five-figure groups after the opener 20864, with the counter 00025 in its place after the 24th body group.
- Closing: *nr 4012 4 juli 1921 – tschitscherin ar*; received by Sgt. Wierzcholski.

`transcription.txt` is D. Oranchak's transcription (from `doranchak/misc-crypto-mysteries`, `swet_open/transcripts/9181.txt`), checked here against the scan. Three readings are fixed (`key.json`): group 2 *?4583* = 44583; group 19 *6?355* = 69355 (the second digit is written over; 9 scores best of 8, 9 and 3); group 28 is written with four digits, *9449*, and the lost fifth digit is supplied as 1. With these, the payload is exactly 176 digits plus four zeros of fill, which is the length the indicators give (095/176). No group is lost. No image is reproduced here.

# 2. Earlier work

- **The message.** D. Oranchak transcribed it and decoded it with order 095 (his `summary.tsv`: "read in part (bank order)"), with the middle passage readable. CypherSolver catalogue 9181 has no reading. This paper does not claim a first decipherment of the message, the cipher or the key.
- **Table and order.** The SWET table (`targets/swet1921/key.tsv`) was recovered by Craig Vander Galien (CypherSolver `swet1921`); order 095 (`targets/swet1921/pool.tsv`, width 14) is from the same CypherSolver target. Both are used unchanged.
- **Parallel texts** (all in the CypherSolver repository, read by others):
  - **No. 273, Litvinov to Lutovinov, 17 June 1921** (`targets/litvinov1921no273`, catalogue 9031, contributed by agp1p7, PR #3092): *Для Томаса от Коларова и Кобецкого. [Сообщите] Алкалаю чтобы передал Любе Димитровой пять тысяч марок … Нр два пять два абзац.*
  - **3200/S, 2 June 1921** (`targets/swet1921/texts/3200S`): *Передаем две телеграммы от Кобецкого. Передайте жене Дмитриева, что он просит ее приехать Москву. Нр два один восемь. Абзац … Для «Томаса».*
  - **No. 369** (`targets/swet1921/texts/369`): *От Кобецкого для Томаса нр один один.*
  - **No. 387** (`targets/swet1921/texts/387`): *Ваш шесть семь один от два один июля не расшифровывается, срочно повторите.*
  - **No. 112, Moscow to Berlin, 13 April 1921** (CypherSolver catalogue 12672 = 9195; read in this project, GitHub preprints, 28 December 2026): another Kobetsky telegram to "Thomas", on the all-Balkan conference and the Bulgarian party congress.
- **Searches for prior readings** (28 December 2026, 05:49–05:55 UTC): CypherSolver (fresh clone at commit 1ff23cf; catalogue, results, all targets; issues and pull requests for 9181, 4012, Kobetsky, Кобецкого, Alkalai, Dimitrova; PR #3146, which covers catalogue 9150–9199, does not include 9181); Oranchak's repository (commit dbacf13); Zenodo; the HCPortal AI Decipherment Register; the web. No reading beyond Oranchak's partial decode was found.
- **Print.** *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), has no copy. Its only Chicherin–Kopp document of early July 1921 is no. 135 (2 July, no. 35), which tells Kopp to keep out of German internal politics.

# 3. The cipher

SWET (*Свет*) is the Soviet diplomatic cipher of April–August 1921 between Moscow and Berlin: a table of 100 two-digit values (letters and syllables), then a columnar transposition of the digit stream. The third digit of each of the first ten body groups and the two groups before the last carry the indicators; here they give order family 095 and length 176 (095/176 at both ends).

Order 095 has 14 columns. The 176 digits fill 12 rows and a 13th of 8 digits. The wire blocks go to the grid columns `5 9 7 8 6 4 10 11 2 1 3 12 0 13`. Reading the grid row by row gives 88 two-digit pairs, which the table turns into text. `check.py` rebuilds all of this from the transcription.

# 4. The reading

With the order and the three fixed readings, the received digits give (`check.py`; *"* is the table's separator sign):

```
длхотомысаоткобевозата.спросите"алкалая"выех
алалимоскву"лиюбадмитрова"икогда.нрдвасебьше
утьамосцвашпятьвотовонитринезаушифровывается
```

The middle is Oranchak's reading. The garble at the start and end is of the kind left by reception: each stretch turns into Russian with one or two digit changes per word.

| Groups (digit) | Received → read | Effect |
|---|---|---|
| 1 (1) | 9 → 2 | хо → я: *для*. Not a Morse neighbour; the weakest change |
| 4 (2) | 2 → 3 | мы → ма: *Томаса* |
| 1 (2), 13 (2), 10 (5) | 2 → 1, 2 → 3, 6 → 5 | во за та → ц ко го: *Кобецкого* |
| 35 (5), 36 (1) | 3 2 → 2 3 (adjacent swap) | *семь* and *абзац* |
| 6 (2) | 1 → 2 | у → с: *шесть* |
| 31 (1) | 7 → 6 | ос → за: *абзац* |
| 17 (5), 10 (1) | 2 → 1, 1 → 2 | за у → ра с: *расшифровывается* |

That is 11 digits (11 of the 176 cells); 10 of them are one Morse element from the received digit. The pencil copy itself shows the received figures clearly, so these are corrections of the reception, not of the transcription.

**The unread number.** Between *пять* and *три* stand four pairs that read *во то во ни*. No number word fits them with fewer than three changes. The nearest, *восемь* (three changes, two of them not Morse neighbours), would make the undecipherable dispatch Berlin's no. 583 of 29 June 1921 (catalogue 9049). That message is still listed "not read" by Oranchak, while Berlin's nos. 573 and 593 of the same days are read. This is a conjecture and is not counted.

# 5. Controls

All numbers are recounted by `check.py`, which uses CypherSolver's frozen SWET scorer (`targets/swet1921/indicators.py`, table `key.tsv`, contact and Russian letter statistics) unchanged.

**The order.** On the received text, order 095 scores −0.086. None of 999 random width-14 orders reaches it (best −1.195, mean −1.843, sd 0.221; z 7.9). This only confirms Oranchak's order. With the eleven changes the score rises to 0.385.

**The emendations.** A score rise does not prove a correction. The test is whether the same search would find such phrases anywhere in a message that holds none. For three phrase families (*для X от Y* with 28 names of the period; *нр* + a two- or three-digit number spelled out + *абзац*; *не расшифровывается* and its variants), `check.py` finds the fewest digit changes that make a phrase of the family appear anywhere in the pair sequence. It does this for the received message and for 100 controls: 50 digit-shuffled copies of the stream under order 095, and 50 random width-14 orders on the true stream.

| Phrase family | Real message | 100 controls: best | median | controls as close as the real message |
|---|---|---|---|---|
| *для X от Y* (1,512 phrases) | **5** changes | 9 | 11 | 0 |
| *нр* + number + *абзац* (1,100 phrases) | **4** | 10 | 13 | 0 |
| *не расшифровывается* (4 phrases) | **2** | 6 | 8 | 0 |

The families were chosen after the reading was seen; the controls use exactly the same families and search, so the comparison is fair. A generic search for "any Russian words" with up to six changes does not separate the real message from the controls, and is not used.

# 6. The text

> Для Томаса от Кобецкого. Спросите Алкалая, выехала ли [в] Москву Люба Дмитрова, и когда. Нр два семь шесть. Абзац. Ваш пять [...] три не расшифровывается.

> "For Thomas from Kobetsky. Ask Alkalai whether Lyuba Dmitrova has left for Moscow, and when. No. 276. Paragraph. Your no. 5[.]3 cannot be deciphered."

**Count** (`words.tsv`): 24 word slots; **16 as received** (66.7%), **7 emended** (*для, Томаса, Кобецкого, семь, шесть, абзац, расшифровывается*), **1 unread** (the middle digit of the number). *Люба* is spelled *ли-ю-ба* as received; *три* needs the lost digit of group 28; *[в]* is left out in the text, as in 3200/S.

**The people.**

- *Томас* is the cover name of Jakob Reich, who headed the Comintern's West European Secretariat in Berlin; *Кобецкий* is Mikhail Kobetsky, secretary of the Comintern executive. The pairing "для Томаса … от Кобецкого" recurs in no. 273, no. 369 and 3200/S.
- *Алкалай* is unidentified. In no. 273 Thomas is to tell Alkalai to hand Lyuba Dimitrova 5,000 marks, so he was evidently a Comintern contact in Berlin, very probably from the Balkans.
- *Люба Дмитрова* is the *Люба Димитрова* of no. 273. She is very probably Ljubica (Lyuba) Ivošević-Dimitrova (1884–1933), wife of the Bulgarian Communist leader Georgi Dimitrov, who was then in Moscow for the Third Congress of the Comintern (22 June–12 July 1921). 3200/S (2 June) passes on a request that "Dmitriev's wife" come to Moscow. This identification is not confirmed from an independent source.

Read together, the three telegrams follow one errand. On 2 June Kobetsky asks that Dimitrov's wife be told to come to Moscow. On 17 June Kolarov and Kobetsky ask Thomas to have Alkalai give her 5,000 marks. On 4 July Kobetsky asks, under his no. 276, whether she has left, and when. Kobetsky's own numbers (215 and 218 on 2 June, 252 on 17 June, 276 on 4 July) are consistent. The last sentence belongs to Chicherin's commissariat: Moscow could not decipher one of Berlin's dispatches.

# 7. Limits

- **One copy.** Only the Polish reception survives. The eleven corrections cannot be confirmed against another reception; none was found on the neighbouring pages of CAW-WBH I.301.8.660/2 (pp. 17–30, viewed or already transcribed) or in the American intercepts of 21 June–10 July 1921 (NARA RG 59, M316, roll 43).
- **The opening** needs five changes, one of them (group 1, 9 → 2) not a Morse neighbour. If it is rejected, 20 of 24 words remain read.
- **The number** of the undecipherable dispatch is unread; 583 is a conjecture.
- **Identifications** of Alkalai and Lyuba Dimitrova are not confirmed beyond the parallel telegrams.

# Data and acknowledgements

Data (`Prizmic_2026_SWET_radiogram_309_Kobetsky_Thomas_4_July_1921_9181_data_v1.zip`): `transcription.txt` (D. Oranchak's transcription), `key.json` (order, fixed readings, emendations), `words.tsv`, `check.py`, `check_output.txt`, `paper.md`. `python3 check.py CS`, with CS a clone of https://github.com/dbourdeau/cyphersolver, recounts every number in this paper.

The SWET table is Craig Vander Galien's; the column order and the parallel texts are from the CypherSolver repository (Dan Bourdeau and contributors; no. 273 by agp1p7). The transcription and the first, partial decode of this message are D. Oranchak's.
