---
title: "“Moe kategoricheskoe trebovanie ob otmene prikaza ostaetsia v polnoi sile”: Viktor Kopp’s VIOLET radiogram no. 928 of 4 January 1921 on an order about the use of weapons in the camps, read from the cipher alone"
subtitle: "Central Military Archive, Warsaw (CAW-WBH), I.301.8.660, part 7, PDF p. 11; CypherSolver catalogue 6715"
author: "Mark Vladimir Prizmic (Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029)"
date: "Working paper, version 1, 27 December 2026"
---

# Abstract

A Polish intercept of a Soviet radiogram from Berlin, dispatch no. 928 of 4 January 1921, signed by Viktor Kopp, is read here for the first time as far as I could check. The cipher is a single columnar transposition of Russian written in Latin letters (the VIOLET system). The indicator, spoken as *piat nul tri tri tchetyre* and closed with 50334, gives key number 50 and a length of 334 letters, all of which were received.

The order held by the CypherSolver project for SALAMBO key 50 (width 26) does not fit (z = 0.9). A new 21-column order was recovered from the ciphertext alone. Six of six independent annealing runs returned the identical order. It scores 0.064 on a four-letter model of this traffic, against a best of −0.757 for 1,000 shuffled orders (z = 13.4).

The text supplements Kopp’s radios 9..13 and 915. It reports that “yesterday” a German official — read here, with four corrected letters, as Mal’tsan (Ago von Maltzan of the Auswärtiges Amt) — spoke of an instruction to the camps on “more careful use of weapons”. Kopp states that his “categorical demand that the order be cancelled remains in full force” and that “my note” (two corrected letters) will be discussed at the next cabinet meeting.

Of 54 words, 21 come out whole from the key (38.9%) and 28 need corrected or filled letters. In all, 49 are identified (90.7%) and 5 are not read.

# 1. The document

Polish radio intelligence at Toruń took down the transmission on 6 January 1921 at 10.45, on form 157 (CAW-WBH folio 851; PDF p. 11 of the online file I.301.8.660, part 7). The heading reads *berlin 38 w 85 – tchitcherin moskau funkspruch nummer 928 vom 4 januar 1921 violet piat nul tri tri tchetyre*. The body has 67 groups and closes *pmat 50334 – kopp ar – 1135*.

Following the indicator rule of this traffic, 334 is the number of letters and 50 the key number. 334 letters were received, so the grid of 21 columns is complete: 334 = 15 × 21 + 19.

The catalogue entry of the CypherSolver project (D. Bourdeau and contributors; catalogue 6715) identifies the intercept and gives its folio data.

# 2. Method

The transcription (file `transcription.txt`) was made from the scan in one pass. The scoring model is a four-letter model with back-off, trained on the decryptions of SALAMBO, ROSSIA and related 1920 Soviet traffic published by the CypherSolver project. Those decryptions supply only letter statistics.

**Held orders.** I tested every column order held in that project’s key files (283 distinct orders, each one direct and inverted). The best scored −0.757 and gave no text. That includes the SALAMBO key-50 order of *kopp1920no627*, *kopp1920ind50437* and *karakhan1920no3810*, which scores −0.940 here (z = 0.9 against shuffles). VIOLET key 50 is therefore not SALAMBO key 50.

**Search.** Simulated annealing over orders of widths 13–34 found width 21 at 0.064. The next best width was 34, at −0.094. Six further random restarts at width 21 all returned the same order. The search on a letter-shuffled tape reached only −0.306.

**Key.** The key is in `key.json`: width 21, 334 cells, and the sending order of the plain-text columns. The plain text is written across rows of 21 and the columns are sent whole, top to bottom. The first 19 columns are one letter longer.

**Control.** The key scores 0.0638. 1,000 random column orders of width 21 give mean −1.004, sd 0.080 and best −0.757, so z = 13.4, with none at or above. The same order on the letter-shuffled tape scores −0.892. `check.py` recomputes all of these.

# 3. The reading

`reading.txt` gives the decryption cell by cell, using three marks:

- a lower-case letter is exactly what the key gives (check.py refuses the file otherwise);
- a capital is a letter corrected or filled;
- a dot is a cell not read.

`words.tsv` lists each word with its class. The name marker *x* is not counted. A run of unread cells counts as its length divided by 6.5 words.

The corrections are mainly pairs this copyist forms alike: *c/e*, *o/v*, *i/c*, *h/b/k* and *n/u*. Single copies, like this one, can also carry operator errors. Two readings are conjectures and are marked as such in the counts:

- **The name.** The six received letters *mel|giau* (rows 5–6) are read *mAl’QCaN*, Мальцан. This needs four corrections (e/a, g/q, i/c, u/n). Ago von Maltzan was the official of the German Foreign Office with whom Kopp dealt on Russian affairs.
- **The note.** *woia iota* is read *Moia Nota* (“my note”), which needs w/m and i/n.

Transliterated as received, with corrected letters in capitals and unread stretches shown as “…”:

> dopolneniE k moiM rAdio deviatqsot … tRInadCatq i deviatqSot piatnadCatq a Takje odnogo … soobSCaw Chto vChera x mAlQCaN x Zaiavil on … sostoiaVshemsia raSpOriajenii po lageriam o Bolee ostoroJNom primenEnii orujiiA stop moe katEgoriCheskoe trebovanie ob otMEne prikaza ostaeTsiA v poLnoi sile stop Moia Nota poslujit pRedmetom oBsujdeNiia V blijaishem zasedanii Kabineta … kopp

In Russian:

> Дополнение к моим радио девятьсот … тринадцать и девятьсот пятнадцать, а также одного … Сообщаю, что вчера Мальцан заявил … о состоявшемся распоряжении по лагерям о более осторожном применении оружия. Стоп. Моё категорическое требование об отмене приказа остаётся в полной силе. Стоп. Моя нота послужит предметом обсуждения в ближайшем заседании кабинета. Копп.

In English:

> Supplement to my radios nine hundred … thirteen and nine hundred fifteen, and also of one … I report that yesterday Maltzan stated … about the instruction issued to the camps on more careful use of weapons. Stop. My categorical demand that the order be cancelled remains in full force. Stop. My note will be discussed at the next meeting of the cabinet. Kopp.

The unread stretches are:

- three letters inside the first number;
- six letters after *odnogo*;
- two letters before *sostoiavshemsia*;
- the cell before *kopp* and the two after it, probably fill.

# 4. Counts

From `check.py`:

- **Words:** 54 in all. 21 come out whole from the key (38.9%), 28 need corrected or filled letters, 49 are identified (90.7%) and 5 are not read.
- **Cells:** of 334, 280 are as the key gives them, 40 are corrected or filled, and 14 are not read.

If the two conjectures in §3 are struck, 47 of 54 words (87.0%) are identified.

# 5. Context

The message most probably concerns the Red Army soldiers interned in Germany after crossing into East Prussia in August 1920. It also concerns an order on the guards’ use of weapons, which Kopp had demanded be withdrawn. The plain text does not name the camps or the internees, and the identification is offered as context only.

# 6. Priority and limits

The catalogue (CypherSolver at commit 9f1629461) lists the message as open, with no reading.

Searches between 02:51 and 04:07 UTC on 27 December 2026 found no reading and no reservation of this message:

- the CypherSolver issues and pull requests;
- D. Oranchak’s tables;
- the repositories of other active solvers;
- the AI Decipherment Register;
- Zenodo, by topic and by solver;
- web searches in English and Russian.

A. Nowak’s study of Kopp’s reports to Chicherin (2025) does not cite it.

I have **not** searched *Dokumenty vneshnei politiki SSSR*, vol. III, *Sovetsko-germanskie otnosheniia*, vol. II, *Akten zur deutschen auswärtigen Politik*, or V. L. Chernoperov’s monographs on Kopp. A printed text may exist.

The transcription is a single pass of a single copy, and a reader of Russian should check the reading.

# Data

The files are `transcription.txt`, `key.json`, `decryption.txt`, `reading.txt`, `words.tsv`, `check.py` and `check_output.txt`. Run `python3 -I check.py <path to a clone of github.com/dbourdeau/cyphersolver>`.

# Acknowledgements

The intercept was identified and described in the CypherSolver catalogue (D. Bourdeau and contributors). The letter model is trained on decryptions published there by its contributors. The scans are those published by the Wojskowe Biuro Historyczne.
