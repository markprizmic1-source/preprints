---
title: "\"Eine schamlose Lüge\": Viktor Kopp's SWET cipher radiogram no. 271 to Radek, 19 April 1921, on a rumour of Moscow money for Brandler, read from three receptions (CAW-WBH I.301.8.660/4, pp. 16–17 and 74–75; NARA M316-041-1064)"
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

On 19 April 1921 Viktor Kopp, the Soviet representative in Berlin, sent a cipher radiogram numbered 271, addressed "Tschitscherin Moskau", whose text is for Karl Radek. It survives in three receptions:

- an American one (US High Commission, Constantinople; NARA RG 59, M316, frame 041-1064);
- two Polish ones (Central Military Archive, Warsaw, CAW-WBH I.301.8.660, part 4, PDF pp. 16–17, and a repeat received on 4 May, PDF pp. 74–75).

It is a SWET radiogram in German. SWET uses a fixed two-digit substitution table, then a columnar transposition whose order is named by indicator digits hidden in the text. The German table and the column order are both known from others' work: the table is CypherSolver's `swet1921_latin`, and Order 077 was recovered from Lutovinov's no. 349. The indicators of no. 271 name Order 077 at both ends, with 662 digits.

The first two copies each lack part of the text, and with them only 46 of 78 words could be read. The repeat on pp. 74–75 is complete. Taking the majority where three copies exist, and the complete copy where only two do, **73 of 80 words are exact (91.2%)**. Five more need a one-pair repair, and two short stretches are unread. None of 999 shuffled versions of the message, and none of 999 random column orders, comes near the real score.

The text is marked "very secret, confidential". Kopp tells Radek that Geier (probably Curt Geyer) is spreading a rumour, citing Radek, that Brandler receives 5,000 marks from Radek. Geier is also building political charges against Brandler, and "these schemers" claim proof that the action was organized with Moscow money. Kopp declares the appeal to Radek a shameless lie. If no telegram with a denial comes by the next day, he will hand Brandler a telegram in Radek's name. The text ends "to be continued".

To my knowledge this message has not been read or printed before. The limits of that check are given in section 2.

# 1. The copies

**A, American** (NARA RG 59, Central Decimal File 861.00, microfilm M316, frame 041-1064). Headed "Funkspruch Nummer 271 vom 19 April 1921 — S W E T" and ending "… 26768 53952 15817 66000 KOPP". A blotted typescript. It is complete at the start but has a gap of about 45 groups after group 34540.

**P1, Polish** (CAW-WBH I.301.8.660, part 4, PDF pp. 16–17). Toruń file 3171. Handwritten. It lacks most of the first 32 body groups.

**P2, Polish repeat** (same file, PDF pp. 74–75). A reception form, "odebrano 4/5 1921, 20 godz. 51 min.", headed "nr 36 berlin 154 – tschitscherin moskau – funkspruch nr 271 vom 19 april 1921 swet" and closed "kopp ar". Handwritten and complete. It writes one group twice ("22181 25181", where the other copies have 22181 25796) and leaves out 81270, which A has. The two slips cancel, so its counter 00025 stands where A's does.

**Framing.** The opener (15793) is set aside, and it counts in the first block of 25, as in the other SWET copies. The counters 00025–00125 are removed. That leaves **137 body groups**. By the published SWET routine, the third digits of body groups 1–10 and of the two groups before the last give the indicators. They read **077 / 662** at the start and **662 / 077** at the end. So the plaintext has 662 digits, the last three of the 665 are fill, and the order is 077 (width 23).

No image is reproduced here.

# 2. Earlier work

- **The table.** CypherSolver's `targets/swet1921_latin` holds the frozen 80-cell German/French SWET table. It shares indicators and transposition with the Russian SWET table recovered by Craig Vander Galien (`targets/swet1921`), and it reads 15 German and French dispatches. No. 271 is not among them.
- **The order.** Order 077 (width 23) is in CypherSolver's `targets/lutovinov1921no349` (Lutovinov's no. 349 of 7 May 1921). There it is said to match an order published by David Oranchak on 21 December 2026. I took it from there unchanged.
- **This message.** The CypherSolver catalogue lists it as no. 9070, "open". Oranchak's survey of the open SWET entries lists 9070 as "not read", with a trial of another order (087).
  - On 27 December 2026, 00:40–00:55 UTC, I found no reading of it in CypherSolver (commit bd9239e28), its issues and pull requests, the five other repositories working on this material, Zenodo, or Oranchak's page.
  - Two earlier dispatches in the same series bear on its subject. No. 202 (9 April 1921, read in part in `swet1921_latin`) reports a two-day debate on "the last action": Brandler gave the report, and a minority alleged that the orders came from Moscow. Nos. 289–290 concern Levi's pamphlet on the March Action.
- **Print and archives.** The German party histories and the Comintern files were **not searched** for a clear copy. The Comintern files are in RGASPI, Moscow.

# 3. Decoding and collation

**Decoding** needs no search. With the table and Order 077 fixed, the 662 digits are written into 23 columns in the order the indicator names, read row by row in pairs, and looked up. That is CypherSolver's procedure, with `order[k]` the grid column (from 0) that the k-th transmitted block fills.

**The two-copy text.** Before P2 was found, A and P1 were merged: A for the opening, P1 where A has its gap. That text scores 0.670 on the German four-letter measure of `check.py`. About 46 of 78 words read as written.

**Collation with P2** (`collation.tsv`). The rule is mechanical:

1. Where three copies have the group, take the majority. That decides 5 points.
2. Where only two copies have it and they differ, take P2, the only complete and clearly written copy. That decides 20 points: 17 against the blotted A in the opening block, and 3 against P1 where A has a gap or a blot.
3. Where P2's group is defective or missing, keep the other copy. That decides 3 points.

Applied to the two-copy text, the rule gives the collated text exactly (`check.py` rebuilds it). It departs from P2 at five places only: 10, 36, 41, 60 and 109.

**Score.** The collated text scores **1.134**, against 0.670 for the two-copy text.

# 4. The text

As decoded (`reading_literal.txt`), with the stops of the cipher shown as full stops:

| `ganzgeheim.?rtraulich.anradek.unterberufungaufdichverbreitetgeie`
| `rgeruechtedassbrandlervonradekfuenftausendmarkerhaltenundkonstru`
| `iertpolitischeauklagengegenbrandlerthdieseintriganten?nde?chtbew`
| `eisedassaktionmitmoskauergeldernorganisiertwurde.indieserzeitwos`
| `ieausserdiesemnichtsproduzierenmussicherklaerendassdieberufungge`
| `iersaufradeaeeineschamloseluegeisng.wennbismorgenkeintelegrammer`
| `haltenmitdementierungvongeiersgeruechtenwerdeichindeinemnamenein`
| `telegrammbrandleruebergeben.fortfoigt`

Read. Word division, capitals and punctuation are editorial; [word] is a one-pair repair and […] an unread stretch:

> Ganz geheim. [Vertraulich]. An Radek. Unter Berufung auf dich verbreitet Geier Gerüchte, dass Brandler von Radek fünftausend Mark erhalten, und konstruiert politische [Anklagen] gegen Brandler […] diese Intriganten […] Beweise, dass Aktion mit Moskauer Geldern organisiert wurde. In dieser Zeit, wo sie außer diesem nichts produzieren, muss ich erklären, dass die Berufung Geiers auf [Radek] eine schamlose Lüge [ist]. Wenn bis morgen kein Telegramm erhalten mit Dementierung von Geiers Gerüchten, werde ich in deinem Namen ein Telegramm Brandler übergeben. [Fortfolgt].

> "Very secret. Confidential. To Radek. Citing you, Geier is spreading rumours that Brandler receives five thousand marks from Radek, and is constructing political charges against Brandler […] these schemers […] proof that [the] action was organized with Moscow money. At this time, when they produce nothing but this, I must declare that Geier's appeal to Radek is a shameless lie. If [I] receive no telegram by tomorrow with a denial of Geier's rumours, I will hand Brandler a telegram in your name. To be continued."

**Count** (`words.tsv`): 80 words, including the closing "fortfolgt".

- **73 are literal (91.2%).**
- 5 need a repair of one cipher pair: Vertraulich, Anklagen, Radek, ist, Fortfolgt. With them the share is 97.5%.
- 2 stretches are unread: "th" before "diese", and "?nde?cht" before "Beweise".

**Notes.**

- The heading of P2 reads "tschitscherin moskau", the usual address of this traffic. The text itself begins "An Radek", so it was meant for Radek, through Chicherin's office.
- **Geier** is spelled so in the cipher. It is probably Curt Geyer, a member of the KPD Zentrale who represented it on the Comintern executive in Moscow early in 1921. He left the party later that year in sympathy with Paul Levi. The identification is mine; the cipher gives only the name.
- **"Aktion"** without a qualifier, in April 1921, most likely means the March Action in central Germany. The message does not name it.
- The message reports Kopp's denial and his plan. It is not evidence about whether any payment was made.
- "Fortfolgt" means another part follows. The continuation has not been identified.

# 5. Controls

All are recounted by `check.py`, with fixed random seeds.

- **Shuffled bodies.** With Order 077 fixed, none of 999 shuffled versions of the collated body reaches 1.134. The best is −0.419.
- **Random orders.** On the collated text, none of 999 random 23-column orders reaches 1.134. The best is −0.361.
- **Freedom of the collation.** Most collation points were settled by taking P2. So the test is repeated on 199 shuffled bodies in which each two-copy point may take whichever reading scores better. The best is −0.252. Choosing between readings cannot produce a score like the real one.

# 6. Limits

- One reader transcribed A and P1. P2 was transcribed by a second pass that I checked on the scan for the heading and the opening rows. There is no fully blind second transcription of every copy.
- At 20 of the 28 collation points the reading rests on P2 alone against one other copy. The rule is fixed and stated, but P2 is a single hand.
- The table and the column order are other people's work. What is new here is the reading of this message, from the third reception.
- German party archives and the Comintern files were not searched for a clear copy.

# 7. Data

The data file holds:

- the three transcriptions (A's opening block, P1, P2), the earlier two-copy text and the collated text;
- the collation table and the key (order, length, fill, sources);
- the decoded text and the word list;
- `check.py`, which recounts every number above from a clone of CypherSolver, with its output.

The table itself is not copied. It is CypherSolver's `targets/swet1921_latin/key.tsv`, used unchanged.

# References

- Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 4, PDF pp. 16–17 and 74–75. Scan: <https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=74>.
- National Archives and Records Administration, RG 59, Central Decimal File 861.00, microfilm M316, frame 041-1064 (digitized under RG 64): <https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-1064.jpg>.
- CypherSolver, <https://github.com/dbourdeau/cyphersolver> (MIT licence), commit bd9239e28, 26 December 2026:
  - catalogue entry 9070;
  - `targets/swet1921_latin`: the German/French SWET table (`key.tsv`) and German letter counts (`de.u32.gz`);
  - `targets/swet1921`: the Russian SWET table recovered by Craig Vander Galien, and the indicator rows (`decimal.txt`);
  - `targets/lutovinov1921no349`: Order 077.
- D. Oranchak, "CypherSolver 6254 radiogram", section "The other open SWET entries", 21 December 2026: <https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen>.
