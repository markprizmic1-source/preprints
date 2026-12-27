---
title: "\"Vaschi 737 i 738 ne rasschifrovyvaiutsia\": Moscow's SWET cipher radiogram no. 422 to the Soviet mission in Berlin, 8 August 1921, read with the German/French SWET table and a known column order (CAW-WBH I.301.8.660/3, pp. 33–34; CypherSolver catalogue 9042)"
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

On 8 August 1921 Moscow sent the Soviet representative (*polpred*) in Berlin a cipher radiogram numbered 422. A Polish station took it down, and the copy is in the Central Military Archive in Warsaw (CAW-WBH I.301.8.660, part 3, PDF p. 34 and the first line of p. 33).

The message is in the SWET system: a fixed two-digit substitution table, followed by a columnar transposition whose order is named by indicator digits hidden in the text. Its opening group is odd, which marks the German/French table, not the Russian one. Both indicators name Order 082 and a length of 226 digits. The table (CypherSolver `swet1921_latin`) and the order (CypherSolver `swet1921`, width 19) are both other people's work. With them, no search is needed.

The text is a service message, partly in German and partly in Russian written in Latin letters:

> Telegramm 696 betreffs spanischen Delegirten unleserlich. Bitte wiederholen. Nr. 349. Abzac. Vaschi 737 i 738 ne rasschifrovyvaiutsia.
>
> "Telegram 696 concerning the Spanish delegates illegible. Please repeat. No. 349. Paragraph. Your 737 and 738 cannot be deciphered."

**21 of 25 words are exact (84%)**; 19 of 25 on the frozen table alone. The other four words each need one figure of the only copy changed. All four figures were checked on the scan and are written as transcribed. With them, all 25 words read. The real reading scores 0.822 on a German–Russian four-letter measure; none of 999 shuffled versions of the message (best −0.608) and none of 999 random column orders (best −0.658) comes near it.

To my knowledge this message has not been read before. The limits of that check are in section 2.

# 1. The copy

**CAW-WBH I.301.8.660, part 3, PDF p. 34**, pencil, five lines. Heading: "Moscou nr. 132 w 65 le 8/8 15/20 polpred Berlin = nr. 422 swet". The first line of p. 33, seven groups ending 70000 and dated "8 august 1921" (Moscow serial 4988/s), completes it: with that line the indicators and the length agree exactly.

- The first two lines carry a run of six groups twice (40257 37126 26522 72708 13619 57565). The repeat is the operator's and is dropped once; the CypherSolver catalogue notes it too.
- One counter (00025) is removed. That leaves the opener 71357 and **50 body groups**.
- Three figures were corrected at full resolution on later passes: the first group of p. 33 is 90851 (the first figure is this writer's 9); the group read earlier as 24?75 is 24475 (the 4 is written above a struck figure); and the first group of the last line of p. 34 is 09581 (its fourth figure is an 8, shaped like the 8 of 84509 beside it).

**Indicators** (CypherSolver's rule, `swet1921/indicators.py`): third digits of body groups 1–10 give **082 / 226**; the two groups before the last give 226 / 082, with the halves switched, as in the German no. 347. So the order is 082, the text has 226 digits, and the last four of the 230 are fill (0000).

No image is reproduced here.

**A second copy was looked for and not found.** I screened NARA M316 roll 44, frames 0205–1064, and roll 45, frames 0001–0700, frame by frame (text recognition, 2 s between fetches). The cipher pages there are the batches of 11–16 August (including SWET no. 419, which stands just below no. 422 on the Warsaw sheet) and of 23 August to 25 September. No. 422 is not among them. In Warsaw, CypherSolver's page index lists Moscow–Berlin traffic of August 1921 only in 660/3 (nos. 419–422). I read every uncatalogued page of 660/3 and the uncatalogued pages beside the July–August material in 660/1 and 660/2: no other copy of no. 422.

# 2. Earlier work

- **The table.** CypherSolver's `targets/swet1921_latin` holds the frozen German/French SWET table, with credit to Craig Vander Galien. Its `extended_key.tsv` proposes ten more cells; this reading uses two of them, 35 = c and 98 = y. The words that need them (*abzac*, *rasschifrovyvaiutsia*) are counted separately.
- **The order.** Order 082 (width 19) is in CypherSolver's `targets/swet1921/pool.tsv` (source M42-0954), where it reads Russian nos. 147, 204, 327 and 427 of April–May 1921. It is used here unchanged.
- **This message.** The CypherSolver catalogue lists it as 9042, "open". D. Oranchak's survey of the open SWET entries (updated 21 December 2026) records its indicators as 082/226 and the verdict "not read"; that trial used the Russian table with another order (080).
  - On 27 December 2026, 01:02–01:10 UTC, I found no reading of it in CypherSolver (commit bee4d18c4), its issues and pull requests (including every pull request that names `swet1921_latin`; the nearest, #3102 and #3143, cover catalogue 9010–9041 and 9043–9067), five other repositories working on this material, Zenodo, or Oranchak's files.
- **Print.** The full text of *Dokumenty vneshnei politiki SSSR*, vol. IV (1960), has no mention of the Spanish delegates or of this exchange. *Sovetsko-germanskie otnosheniia*, vol. II, was **not** checked.

# 3. Decoding

With the table and Order 082 fixed, the 226 digits are written into 19 columns in the order the indicator names, read row by row in pairs, and looked up. That is CypherSolver's procedure, with `order[k]` the grid column (from 0) that the k-th block of the transmitted stream fills.

As decoded, with the cell number in brackets where the table has no value or the reading needs a repair:

| `te le g ra m m sch e st de v i a t sch e [17] be [09] re f f s s p a ni sch ru de le g i r te n`
| `un le se r li ch . bi t te w ie de r h o le n . n r t r i ch le t i re de v i a t`
| `a b z a c v a sch i se m t r i se m i se m t r i v o se m ne ra s sch i f r o v y v a i u t si a`

# 4. The text

Read. Word division and punctuation are editorial; ⟨word⟩ needs one figure of the copy changed:

> Telegramm schest deviat ⟨schest⟩ ⟨betreffs⟩ ⟨spanischen⟩ Delegirten unleserlich. Bitte wiederholen. Nr. tri ⟨chetire⟩ deviat. Abzac. Vaschi sem tri sem i sem tri vosem ne rasschifrovyvaiutsia.

> "Telegram six nine six concerning the Spanish delegates illegible. Please repeat. No. three four nine. Paragraph. Your seven three seven and seven three eight cannot be deciphered."

The numbers are spelled out in Russian, digit by digit, inside the German sentence. The second part (*abzac*) is Russian in Latin letters.

**Count** (`check.py`): 25 words.

- **21 literal (84.0%)**; 19 on the frozen table alone (*abzac* and *rasschifrovyvaiutsia* need cells 35 and 98 of `extended_key.tsv`).
- 4 need one figure of the copy changed. All four were checked on the scan: the figures are written as transcribed, so the slips are in the reception, not in the reading.

| Word | Pair as decoded → needed | Group (body no.) | Figure as written → needed |
|---|---|---|---|
| sche[17] → schest | 17 → 18 (st) | 03778 (24), 3rd | 7 → 8 |
| be[09]reffs → betreffs | 09 → 06 (t) | 92264 (15), 1st | 9 → 6 |
| spanisch·ru → spanischen | 22 → 92 (en) | 92264 (15), 2nd | 2 → 9 |
| chletire → chetire | 32 → 33 (e) | 92732 (27), 5th | 2 → 3 |

Two of the four fall in one group, 92264, whose third figure is overwritten on the sheet. With the four figures changed (4 of 230), all 25 words read (`check.py` prints the result).

**Notes.**

- Berlin's no. 689 is dated 21 July 1921 in CypherSolver's SWET readings, so no. 696 belongs to about 22–23 July, and nos. 737–738 to about 3 August, between the read nos. 728 (2 August) and 744 (4 August). None of 696, 737 or 738 has been identified among the intercepts.
- "Spanish delegates" in July 1921 most likely means delegates to the Third Congress of the Communist International or to the founding congress of the Red International of Labour Unions, both held in Moscow that summer. The message names no one, and the identification is mine.
- "Nr. 349" stands alone. It may be Moscow's own number for an earlier telegram, but the text does not say.

# 5. Controls

All are recounted by `check.py`, with fixed seeds. The measure is a four-letter model over Latin letters, built from CypherSolver's German counts (`swet1921_latin/de-trim.u32.gz`) and its Russian SWET readings transliterated.

- **Shuffled bodies.** With Order 082 fixed, none of 999 shuffles of body groups 11–47 reaches the reading's 0.822. The best is −0.608.
- **Random orders.** None of 999 random 19-column orders reaches it. The best is −0.658.
- **The pool.** Among the 44 orders in `swet1921/pool.tsv`, 082 ranks first. The next is 053 at −0.947.

# 6. Limits

- One reader transcribed the copy, with a second pass on the figures behind every damaged word. There is no blind second transcription.
- The copy is the only one known. Four words rest on one-figure repairs that no other copy can confirm.
- The table, its two extended cells and the column order are other people's work. What is new here is the reading of this message.
- *Sovetsko-germanskie otnosheniia* II and the Moscow archives were not searched.

# 7. Data

The data file holds the transcription, the word division, the key (order, length, fill, sources), the decoded text and `check.py` with its output. `check.py` recounts every number above from a clone of CypherSolver. The tables themselves are not copied.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 3, PDF pp. 33–34. Scan: <https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=34>.
- National Archives and Records Administration, RG 59, Central Decimal File 861.00, microfilm M316, rolls 44 and 45 (digitized under RG 64), searched for a second copy.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver> (MIT licence), commit bee4d18c4, 27 December 2026:
  - catalogue entry 9042;
  - `targets/swet1921_latin`: the German/French SWET table (`key.tsv`, credit Craig Vander Galien), `extended_key.tsv`, German letter counts (`de-trim.u32.gz`);
  - `targets/swet1921`: the Russian SWET readings, the indicator rows (`decimal.txt`) and Order 082 (`pool.tsv`).
- D. Oranchak, "CypherSolver 6254 radiogram", section "The other open SWET entries", updated 21 December 2026: <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen>.
- *Dokumenty vneshnei politiki SSSR*, vol. IV (Moscow, 1960), full text at <https://militera.lib.ru/docs/da/dvp/04/index.html>.
