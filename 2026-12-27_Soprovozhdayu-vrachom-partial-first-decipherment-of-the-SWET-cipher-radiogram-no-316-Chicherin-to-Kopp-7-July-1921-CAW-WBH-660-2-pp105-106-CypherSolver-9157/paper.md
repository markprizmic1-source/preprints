---
title: "\"Сопровождаю[щ…] врачом\": a partial first decipherment of the Soviet SWET cipher radiogram no. 316, Moscow to Berlin, 7 July 1921 (CAW-WBH I.301.8.660/2, pp. 105–106; CypherSolver catalogue 9157)"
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

On 7 July 1921 Moscow sent Viktor Kopp, head of the Soviet mission in Berlin, a SWET cipher radiogram numbered 316 and signed by Chicherin. Polish radio intelligence took it down once. The copy is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 2, PDF pp. 105–106).

**Priority.** CypherSolver lists the message as open. David Oranchak's survey of 21 December 2026 lists it as "not read". I found no reading or print of it (section 2). **This is a first decipherment, but a partial one.**

**What was done.** The message reads under a column order already in CypherSolver's bank, order **071** (20 columns). That order was not tried on it before, because the two indicators disagree (early 041, late 071). The text is fragmentary because the Polish operator lost **28 of its 146 body groups**: 15 in one block and 13 in another. Those losses blank two or three letters in every row of the grid.

**How much is read.** 245 of the 355 letter pairs are fully known (**69.0%**). With 17 restored pairs the figure is 73.8%; the restored pairs are not counted. Under the order the text scores 0.603 on a Russian letter model. None of 200 shuffled versions of the message, with the lost groups placed afresh each time, comes near it (best −0.025). Nor do 500 random orders (best 0.248).

**Content.** What can be read concerns people being sent abroad:

- a representative (*представителю*) and people being sent on assignment (*командируе[мых]*);
- a woman (or family) named Nikolaev, "with a child", for whom something "was promised";
- speeding up a decision on "the question of setting up" something;
- people "accompanied" (*сопровождаю[щ…]*) "by a doctor";
- a newspaper's board (*[п]равление газеты*) and something that "is published in" a place.

The sender's purpose cannot be stated with confidence.

# 1. The copy

A Polish reception, in pencil, received 8/9 July by corporal Kozimiński (?).

- **Heading:** "de moscou nr 102 w 164 – polpred Kopp berlin nr 316 swet".
- **Closing:** "7 juli 1921 nr 4092 – tchitcherin ar". The same reference 4092 closes no. 327 directly above it on the sheet, so one of the two may be a copying slip.
- **Transcription:** D. Oranchak's (`swet_open/transcripts/9157.txt`). I checked it group by group against the scan and found no disagreement. It is used unchanged and not copied here.

**Counters and lost groups.** After the opener 84204 the service counters divide the groups into blocks of 24, **10**, 25, 25 and **34**. Every block should hold 25 groups. The indicators call for 710 digits with no fill, which means 146 body groups. So:

- **15 groups are lost** in the block between 00025 and 00050;
- **13 groups are lost** in the last block, together with the counter 00125.

The losses are in the Polish copy itself: the sheet shows no gap, so the operator lost them in reception.

**Where the lost groups go.** The placement was searched over every position.

- *The 13 groups* go after group 65608 on the sheet. That stretch covers body position 125, where the lost counter 00125 would have stood.
- *The 15 groups* go near the start of their block. Placing them after the second group (10290 50448) gives the best total score and 245 known pairs. Placing them at the start of the block gives a nearly equal score but only 235 known pairs. The sheet cannot settle the choice. The figures in this paper use the first placement and the control repeats the search for both.

**Indicators.** Following the published SWET routine, the third digit of body groups 1–10 and the two groups before the last carry the indicators:

- early indicators **041** and **710**;
- late indicators **710** and **071**.

The length, 710, agrees at both ends. The order codes do not: 041 and 071. Order 041 (24 columns) does not read the message. Order **071** does. The encipherer probably wrote 041 for 071 at the start.

No image is reproduced here.

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table. CypherSolver (Dan Bourdeau and contributors) edits it with its dispatches and a bank of column orders (`targets/swet1921`). The table is used here unchanged.
- **The order.** Order 071 is in CypherSolver's `targets/krestinsky1921no499/key.json`. D. Oranchak published the same order as "new 071 (9193+9081)" in `swet_open/new_orders.tsv` (21 December 2026). It is used here unchanged; nothing new is claimed for it.
- **This message.**
  - CypherSolver catalogue 9157: "open" (commit 9f16294, 27 December 2026, 02:34 UTC); a 12 December sweep of the four Moscow-to-Kopp messages of 7 July (`research/sweep_2026-12-12_moscowseventh`) lists it with no reading.
  - D. Oranchak, "cyphersolver 6254 radiogram", §12 (update of 21 December 2026), row 9157: indicators "041/710 · 710/071", **"not read"**. His trial used another order ("new w34").
- **Other searches,** 27 December 2026, 03:20–05:11 UTC: no reading of this message in
  - CypherSolver's files and its issues and pull requests (9157, "radiogram 316", "Kopp 316", "4092");
  - prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab, JOPPA5/hcsolve, OrjanLax345/computational-philology-cryptanalysis and y22t19053/verified-archival-ciphers-oeis-2026;
  - the AI Decipherment Register (HCPortal), Zenodo and the web.
- **Print.** Neither *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), nor *Москва–Берлин*, vol. 1 (2011), prints this message. DVP's only Moscow-to-Kopp text of 7 July 1921 is an instruction on Afghan transit (annex to doc. 261), which does not match.
- **A neighbour.** No. 310 of the same day, also to Kopp, carries a message from Pyatnitsky of the Comintern. I published it separately (doi:10.5281/zenodo.25676223).

# 3. Search for a second copy

A second reception would fill the 28 lost groups. None was found.

- **CAW-WBH I.301.8.660, parts 1–3 and 8.** Every page was searched by digit OCR for the message's groups; that finds typed copies only. The handwritten pages of early July were looked at by eye: part 1 pp. 84–119, which include the Grudziądz station log of 8–10 July (it jumps from Moscow no. 97 to no. 107), and part 2 pp. 86–123. Part 8 was OCR'd in full; its headers were sampled throughout and pp. 98–115 (its June 1921 Moscow traffic) were looked at whole.
- **NARA, RG 59, M316.** Roll 43, frames 1086–1235, and roll 44, frames 1–205 and 490–520: about 220 frames, OCR'd and searched for runs of the message's groups. They hold typed American copies of Moscow–Berlin SWET wires of 2–5 and 12–19 July, but not this one.
- **CypherSolver's indexes** of the Warsaw files and of the M316 intercepts: no other copy listed.

# 4. The text

As decoded (`reading_literal.txt`; · marks a letter pair with a lost digit):

```
боб·щеиву··рить·лаучени··знав·здв"··рмани·"идоб··сянеме·лензу··хчи·споря··ишац·м
антаз··немуп·дстави··юдни·команд··уемы·"мека··варны·и·ря··ва"ия·нои"ан··львов·у"
исе··таря·неиман··"де··еши"··нс··колаев··бово··сребен··.ви·илякото··была·бещана"
··севи·вуховно··ус·ритьраз··ени·вопросао··зд·е"бымене··"со·ровождаю··не·врачем.·
·зац·рочносооб··теся·ющимся··ным·арактер··тихо·ребдура··нти·быифи"··кто·газвиты·
·сид·ком"сво··вос·то"также··рав·ниегазе··ке·издаетсяф··нси·урося```

(Line breaks fall every 80 characters and are not in the text. The SWET table writes й as и.)

**Readable stretches.** Word division and brackets are editorial; [ ] marks letters restored at a lost pair and not counted.

| Stretch | Reading | Gloss |
|---|---|---|
| …ла учени… | [по]лучени[и] | on receipt (?) |
| …здв" ·· рмани… | [в] [Ге]рмани[ю/и] | to/in Germany |
| …идоб ·· ся неме·лен… | [и] доб[ить]ся неме[д]лен[но] | and obtain at once |
| …нему п·дстави ·· ю… | нему п[ре]дстави[тел]ю | to the representative |
| …команд ·· уемы… | команд[ир]уемы[х] | of those being sent |
| …колаев ·· бово ·· с ребен… | [Ни]колаев[а] … с ребен[ком] | Nikolaev(a) … with a child |
| …ля кото ·· была ·бещана… | [д]ля кото[рой] была [о]бещана | for whom … was promised |
| …ус·рить раз ·· ени · вопроса о ·· зд… | ус[ко]рить раз[реш]ени[е] вопроса о [со]зд[ании] | speed up the decision on the question of setting up |
| …со·ровождаю ·· не · врачем. ·· зац… | со[п]ровождаю[тся]… врачом. [Аб]зац | accompanied … by a doctor. Paragraph |
| …ющимся ·· ным · арактер… | …ющимся … ным [х]арактер[ом] | … of a … character |
| …также ·· рав·ние газе ·· ке · издается… | также [п]рав[ле]ние газе[ты] … издается | also the board of the newspaper … is published |

These stretches are not a translation: between them lie the holes and a few runs that do not resolve (*мантаз*, *мека … вар*, *нои"ан … львов*, *тихо ребдура*, *быифи"*, *газвиты*, *сид ком"сво*).

**Count.** 245 of 355 letter pairs are fully known (69.0%). A second, independent reader proposed 17 restorations, each forced by a Russian word that runs on into known letters on both sides and checked against a dictionary (`reading_restored.txt`). With them, 262 of 355 (73.8%); they are not counted. No word count is given: with holes in every row, word boundaries cannot be fixed reliably.

**Transcription doubts.** The transcription marks five groups as overstruck (14499, 50448, 52808, 99868, 82227) plus a four-digit field (3534). Each alternative reading was scored against a control of random clear digits on the same sheet. None beats the control. The transcription stands.

# 5. Notes

- **The people.** Nikolaev(a) is not identified. Who is to be accompanied by a doctor, and why, cannot be read.
- **The newspaper.** A newspaper's board and a place of publication appear near the end. In July 1921 the Soviet mission in Berlin was concerned with Russian-language papers abroad, but the name of the paper is in a hole.
- **The day's traffic.** Moscow sent Kopp at least four SWET radiograms on 7 July (nos. 310, 316, 318 and 327, CypherSolver 9159, 9157, 9158 and 9156). No. 310 carried Comintern business; no. 316 may also be passing on requests from other bodies.

# 6. Limits

- **A single, damaged copy.** 28 of 146 groups are lost. The share read cannot pass about 70% without another copy.
- **The placement of the 15 lost groups** is a choice between two nearly equal positions (section 1). The other position gives 66.2% known pairs.
- **The readable stretches** in section 4 are restorations in part; only the known pairs are counted.
- **Readers.** The transcription is Oranchak's; the reading is mine; the restorations were checked by a second reader. No one has checked the reading against the scan a second time.
- **Not consulted:** the Moscow originals (AVPRF), *Sovetsko-germanskie otnosheniia* vol. II, and V. L. Chernoperov's later articles on Kopp.

# 7. Data

The data file holds:

- the key (order, length, framing, placement of the lost groups);
- the decoded text, plain and with restorations;
- a script that recounts every number above from clones of CypherSolver and of Oranchak's repository (`check.py`, with its output).

The SWET table and the transcription are not copied. They are CypherSolver's `targets/swet1921/key.tsv` (MIT licence) and Oranchak's `swet_open/transcripts/9157.txt`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 2, PDF pp. 105–106, <https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=105>; part 1, part 3 and part 8 (searched).
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entry 9157; `targets/swet1921` (SWET table recovered by Craig Vander Galien); `targets/krestinsky1921no499` (order 071); `research/sweep_2026-12-12_moscowseventh`; commit 9f16294, 27 December 2026. MIT licence.
- D. Oranchak, "cyphersolver 6254 radiogram" (report of 19 December 2026, updated 21 December 2026), §12, `swet_open/transcripts/9157.txt` and `swet_open/new_orders.tsv`, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; repository doranchak/misc-crypto-mysteries, commit dbacf13.
- M. V. Prizmic, "'Так работать дальше невозможно': the first decipherment of the Soviet SWET cipher radiogram no. 310, Moscow to Berlin, 7 July 1921" (2026), doi:10.5281/zenodo.25676223.
- *Dokumenty vneshnei politiki SSSR*, vol. IV (Moscow, 1960), <https://dvp.sssr.su/IV.pdf>.
- *Москва–Берлин: политика и дипломатия Кремля, 1920–1941*, vol. 1 (Moscow, 2011).
- National Archives (NARA), RG 59, Central Decimal File 861.00, microfilm M316, rolls 43–44.
