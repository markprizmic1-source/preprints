---
title: "\"Сообщите срочно подробные сведения\": the first decipherment of the Soviet SWET cipher radiogram no. 112, Moscow to Berlin, 13 April 1921, Kobetsky to Thomas on the all-Balkan conference, with a new column order (NARA M316 roll 41, frame 0888, and CAW-WBH I.301.8.660/3, p. 125; CypherSolver catalogue 12672 = 9195)"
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

On 13 April 1921 Moscow sent the Soviet mission in Berlin a short SWET cipher radiogram, no. 112 (outgoing number 1179/s), addressed to Viktor Kopp and signed with Chicherin's name. Two receptions survive: a typed American copy in the U.S. National Archives (RG 59, microfilm M316, roll 41, frame 0888) and a Polish pencil copy in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 3, PDF p. 125). CypherSolver catalogues them as two entries, 12672 and 9195.

The message is a Comintern errand carried on the diplomatic channel. **Kobetsky**, secretary of the Comintern's Executive, asks **"Thomas"** (the head of its West European Secretariat in Berlin) to report urgently the time and place of the **all-Balkan conference** and of the **Bulgarian party congress**, adding that **Alkalai** can tell him.

**Priority.** Both catalogue entries are open. D. Oranchak's survey of 21 December 2026 lists 9195 as "not read". I found no reading, print or translation (section 2). **This is a first decipherment.**

The indicators name **order 074** and a length of 210 digits at both ends. Order 074 is not in any published order bank I could find; it was **recovered here from the ciphertext alone** (22 columns). With the two copies collated, **all 25 words read exactly**, and all 105 letter pairs are read. Under the order the text scores −2.294 per letter on a Russian letter model; none of 999 random 22-column orders (best −3.586) and none of 999 shuffled versions of the message (best −3.614) comes near it.

# 1. The copies

**Witness A: NARA, RG 59 (digitized in RG 64), M316 roll 41, frame 0888, lower message.** A typed copy made for the U.S. High Commission at Constantinople. Heading "KOPP BERLIN LUETZOWUFER 1 --- SWET --"; closing "13 APRIL 1921 ##1179/S -- TCHICHERIN". It holds the opener 42062, the counter 00025 and 46 body groups. The typing is clean, but four digits are blotted (`transcription_A.txt`).

**Witness P: CAW-WBH, NDWP Division II, I.301.8.660, part 3, PDF p. 125, lower block** (Polish relay 179, count 61). A pencil copy from the Toruń station; the groups are the same, but the hand confuses 1 and 7 (`transcription_P.txt`).

**Collation** (`collation.tsv`). The copies differ in 12 of the 47 groups. The rule is the same for every group: take the typed copy A, except where A's digit is blotted, and there take P. That gives ten readings from A (four of them correct a 1/7 confusion in P) and two from P. Alone, A leaves 2 of the 105 letter pairs unreadable and P misreads 9; collated, none.

**Framing.** Following the published SWET routine, the third digit of the first ten body groups and the two groups before the last carry the indicators:

- early: 2735407480 → order **074**, length **210**;
- late: 21770 19604 → length **210**, order **074**.

After the indicator digits are removed, 210 digits remain: the length, with no fill.

# 2. Earlier work

- **The cipher.** Craig Vander Galien recovered the SWET substitution table. CypherSolver (Dan Bourdeau and contributors) edits it with its dispatches, a bank of column orders and the routine for reading the indicators (`targets/swet1921`). The table is used here unchanged.
- **The order.** Code 074 is not in CypherSolver's `swet1921/pool.tsv`, in D. Oranchak's `new_orders.tsv` (21 December 2026), or in the orders João Costa published on Zenodo on 26–27 December 2026. It is new here (section 3).
- **This message.**
  - CypherSolver catalogue 12672 ("listed as undeciphered by the WWI Cipher Repository") and 9195 ("open"), commit 1ff23cf, 28 December 2026; no target folder; no issue or pull request names either.
  - D. Oranchak, "cyphersolver 6254 radiogram", §12, row 9195: indicators "074/510 · 210/074", **"not read"** (tried with the Latin table and order 009).
  - The Polish copy was transcribed in my earlier work on the 13 April messages (no. 114, published as 10.5281/zenodo.25672777); it could not be read then because order 074 was unknown and the pencil copy has several misread digits.
- **Other searches,** 28 December 2026, 04:23–05:50 UTC: no text or reading of this message in CypherSolver's files, issues and pull requests (searched for 12672, 9195, "1179/s", Kobetsky, Alkalai, "SWET 112", the frame number and the first and last groups); D. Oranchak's repository; prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab, KubaFracek/historical-cipher-decipherment-lab, JOPPA5/hcsolve, OrjanLax345/computational-philology-cryptanalysis and y22t19053/verified-archival-ciphers-oeis-2026; the AI Decipherment Register (HCPortal); Zenodo (including all of J. Costa's SWET records); and the web.
- **Related messages.** CypherSolver reads another telegram to Thomas from Kobetsky, with Kolarov: no. 252 inside Moscow's no. 273 of 17 June 1921 (`targets/litvinov1921no273`), which asks Thomas to have **Alkalai** pass 5,000 marks to Lyuba Dimitrova and report on events in Bulgaria. It is a different message; it confirms the names read here. (In CypherSolver's no. 369 a telegram "for Thomas" is also ascribed to Kobetsky, but there the name is restored.)

# 3. Recovering the order

The two copies were first merged with the four doubtful digits left open. A simulated-annealing search over column orders (`solver/sa.c`; score: frequency of digit pairs plus a Russian letter model built from CypherSolver's counts by `solver/mk.py`) was run at widths 20 to 23, the widths of the neighbouring codes 071–079, with 150 restarts of one million steps each (`search_log.txt`):

| Width | Best score |
|---|---|
| 20 | 36.0 |
| 21 | 43.0 |
| **22** | **124.3** |
| 23 | 51.2 |

The width-22 winner is order 074:

```
1 3 8 14 20 9 17 10 2 5 15 13 19 4 0 11 21 7 6 12 16 18   (fill 0)
```

(The list gives, for each column read in turn, the column it fills; the convention is that of CypherSolver's `swet1921` folder.) The same search on two copies of the message with its groups shuffled reached only 42.3 and 54.7. The order was found once in 150 restarts; a further 80 restarts did not find it again, so the search is not easy to repeat at this effort, but the result is checked directly by the controls below. The four open digits were then settled by the collation rule; under the order, each of them is the one that gives a word (`collation.tsv`).

**Controls** (`check.py`). With order 074 the collated text scores −2.294 per letter. Of 999 random 22-column orders, none reaches it (best −3.586). Of 999 copies of the message with the 33 middle groups shuffled and read under order 074, none reaches it (best −3.614).

# 4. The text

As decoded (`reading_literal.txt`; the SWET table writes й as и, and ъ as a quotation mark):

```
откобецкогодлятомаса.сообщитесрочноподробныесведенияовременииместеобщебалка
нскоиконференциииболгарскогопартииногос"езда.можетеузнатьуалкалая.нрдевяност
одва
```

Read (word division and capitals are editorial):

> От Кобецкого для Томаса. Сообщите срочно подробные сведения о времени и месте общебалканской конференции и болгарского партийного съезда. Можете узнать у Алкалая. Нр девяносто два.

> "From Kobetsky for Thomas. Report urgently detailed information on the time and place of the all-Balkan conference and of the Bulgarian party congress. You can find out from Alkalai. No. 92."

**Count** (`words.tsv`): **25 words, all literal (100%)**; 105 of 105 letter pairs read. Telegraphic words (нр) count as words, as in CypherSolver's SWET texts. The text needs no restoration.

# 5. Notes

- **The writer.** Mikhail Kobetsky was secretary of the Executive Committee of the Communist International in 1921. "No. 92" is the serial of his telegram, not of the radiogram.
- **The addressee.** "Thomas" is the cover name of the head of the Comintern's West European Secretariat in Berlin (Jakob Reich). The message goes to Kopp's mission on the Narkomindel's channel, as other Comintern traffic did that spring.
- **The meetings.** The "all-Balkan conference" must be a conference of the Balkan Communist Federation, and the "party congress" one of the Bulgarian Communist Party. I have not established which meetings of 1921 are meant or their dates.
- **Alkalai** is not identified beyond the June telegram cited in section 2, where he is a channel for money and news from Bulgaria.

# 6. Limits

- One reader transcribed both copies and made the reading. No one else has checked either transcription.
- The collation rule decides 12 groups. It is applied the same way to every group, but it is my rule; `collation.tsv` lists every case, so others can weigh them.
- The order search found order 074 once in 230 restarts at width 22. The order rests on the indicators (both ends name code 074 and length 210) and on the controls, not on the search's repeatability.
- The identifications in section 5 come from general knowledge and from CypherSolver's related readings, not from archival research. The Comintern's files (RGASPI, fond 495) and printed collections were not consulted. *Dokumenty vneshnei politiki SSSR*, vol. IV, was not checked for this message.

# 7. Data

The data file holds both transcriptions, the collation, the key (order, length, framing), the decoded text, the word list, the search log and the search program, and a script that recounts every number above (`check.py`, with its output). The SWET table is not copied: it is CypherSolver's `targets/swet1921/key.tsv`, used unchanged (MIT licence). No archive images are included.

# References

- National Archives and Records Administration, RG 59, Central Decimal File 861.00, microfilm M316, roll 41, frame 0888 (digitized in RG 64), <https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0888.jpg>.
- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 3, PDF p. 125, <https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=125>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver>: catalogue entries 12672 and 9195; `targets/swet1921` (SWET table recovered by Craig Vander Galien; order bank `pool.tsv`; indicator routine); `targets/litvinov1921no273`; commit 1ff23cf, 28 December 2026. MIT licence.
- D. Oranchak, "cyphersolver 6254 radiogram" (report of 19 December 2026, updated 21 December 2026), §12 and `swet_open/new_orders.tsv`, <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/>; repository doranchak/misc-crypto-mysteries, commit dbacf13.
- WWI Cipher Repository (G. Lasry), listing of M316 roll 41 frame 0888 as undeciphered.
- M. V. Prizmic, "\"Въезд в Россию Эдварду Штейнеру не разрешен\": the first published full text of the Soviet SWET cipher radiogram no. 114 ...", working paper v2, 2026, 10.5281/zenodo.25672777.
