---
title: "“Zakaz raspredelen mezhdu krupneishimi zavodami”: Viktor Kopp's SALAMBO cipher radiogram no. 744 of 15 December 1920 on an order placed FOB Stettin, read from the ciphertext alone"
author:
  - "Mark Vladimir Prizmic, Independent Researcher, Anaheim, CA"
  - "ORCID 0009-0005-7729-3029 · markvprizmic@alumni.ucla.edu"
date: "Working paper, version 1, 27 December 2026"
---

## Abstract

A Polish intercept in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.660, part 6, PDF pp. 83–84) preserves the SALAMBO cipher radiogram no. 744 that Viktor Kopp sent from Berlin to Georgy Chicherin, People's Commissar for Foreign Affairs, on 15 December 1920. SALAMBO is a single columnar transposition of Russian written in Latin letters. The closing indicator 76425 gives key number 76 and 425 letters. No column order for key 76 was known, so I recovered it (width 19) from the ciphertext alone. Kopp reports a large order: twice 7,500 pieces, read as "saws", plus further figures, delivered FOB Stettin. Delivery is to begin before Christmas, and the order is divided among the largest factories. Placing it was delayed for lack of money. It has now been placed in the hope that Moscow will soon send the proper sum. Of 65 words, 57 are read (87.7%): 26 as received and 31 corrected. Eight are unread, most of them in a run of spelled-out figures at the start. With 1,000 random column orders, the decryption never comes near the reading.

## 1. The document

The intercept is a Toruń station form (packet 5248). Its heading reads *berlin nr 213 w 95 16/12 – tschitscherin moskau – funkspruch 744 vom fünfzehnten dezember 1920*. Cipher groups follow on the lower half of p. 83 and on p. 84, which is headed *ciąg dalszy* ("continuation"). The close is *76425 – Kopp*. The upper dispatch on p. 83 (Berlin 212, Kopp no. 738) is not part of this paper.

The sheet holds 84 groups in a clear running hand: 83 of five letters and one of four (*emne*). Where the operator left three dashes on p. 83, line 7, one group is lost. Counting the lost group as five letters and the short group as five, the length is 425, exactly that of the indicator. The lost group and the missing letter are kept as unknowns (`?`) in their places.

The operator marks *u* with a breve and leaves *n* without one. Reading the marked letters as *u* changed six groups between my first and second transcription passes (*juaon, tdomu, aumze, tuokt, oaggu, uedgs*).

## 2. The key

In SALAMBO the clear text is written in rows of fixed width and the columns are sent whole in key order. The first two figures of the five-figure indicator give the key number; the last three give the number of letters. No order for key 76 is held in the CypherSolver repository. None of the column orders stored in its `key*.json` files equals the one found here.

I searched for the order by simulated annealing over column orders at widths 10 to 45. I used the annealer of the CypherSolver project unchanged (`targets/kopp1920no409/recovery/fit.cpp`) with its Russian four-letter model. **Width 19** stood out: 0.477 per letter against at most 0.38 at any other width. Four searches on the same letters shuffled gave at most −0.094. With the second-pass transcription, the same order scores 0.573.

Sending order of the 19 columns (numbered from 1): 1, 5, 8, 11, 14, 19, 3, 17, 9, 7, 13, 16, 4, 18, 15, 6, 10, 12, 2. With 425 letters the grid has 22 full rows and a last row of 7, so the first 7 columns hold 23 letters and the other 12 hold 22.

## 3. Decipherment and counts

The decryption runs in Russian from the first stop to the last cell, with the separator *x*. The score per letter is lower than for ordinary prose because figures are spelled out. Most of the remaining differences come from letters that look alike in the operator's hand or in reception. In the hand, *e* and *c* look alike, so *dcoiatg* stands for *deviat'* and *trideatg* for *tridtsat'*. *G* stands for the soft sign *q* in several words. There are also single Morse slips (*n/u*, *m/n*, *o/v*).

**Counts** (`check.py`). There are 65 words, with 4 separators left out. Of these, 26 stand as received and 31 are corrected; 8 are unread, giving 57 of 65 words read (87.7%). Of the 351 letters in read words, 298 (84.9%) equal the decryption as received.

**Control.** With the same letters and 1,000 random column orders, the agreement with the reading is 26.8 letters on average and at most 82. No random order reaches 298.

## 4. The text

The separators are left out. Corrected words are given in their corrected form; the received forms are listed word by word in `reading.tsv`. [?] marks an unread word.

**As read (Russian in the Latin letters of the cipher):**

> [?] tri deviat' chetyre [?] odin odin nul' chetyre deviat'. Stop. Zakazal sem' tysiach piat'sot krupnykh pil tridtsat' vosem' [?] sem' tysiach piat'sot pil sorok [?] sem'sot sem'desiat i [?] [?] FOB Shtetin. Stop. Postavka nachnetsia do Rozhdestva, zakonchitsia [?]. Stop. Zakaz raspredelen mezhdu krupneishimi zavodami. [?] Vydacha zakaza zaderzhalos' vsledstvie otsutstviia deneg. Stop. Zakaz vydan v nadezhde na skoroe poluchenie ot vas nadlezhashchei summy.

**In Cyrillic:**

> [?] три девять четыре [?] один один нуль четыре девять. Стоп. Заказал семь тысяч пятьсот крупных пил тридцать восемь [?] семь тысяч пятьсот пил сорок [?] семьсот семьдесят и [?] [?] FOB Штеттин. Стоп. Поставка начнётся до Рождества, закончится [?]. Стоп. Заказ распределён между крупнейшими заводами. [?] Выдача заказа задержалось вследствие отсутствия денег. Стоп. Заказ выдан в надежде на скорое получение от вас надлежащей суммы.

**In English:**

> [?] three nine four [?] one one zero four nine. Ordered 7,500 large saws, thirty-eight [?]; 7,500 saws, forty [?]; seven hundred and seventy and [?] FOB Stettin. Delivery will begin before Christmas and end [?]. The order is divided among the largest factories. [?] Placing the order was delayed for lack of money. The order has been placed in the hope of receiving the proper sum from you soon.

## 5. Notes

1. *The opening.* The first 13 letters (XL?JEVEXVAOHA) are not read. The column holding the lost group runs through them. The spelled figures that follow (394 … 11049) may be the number of a Moscow dispatch being answered, or an account or order number. They are given as read.
2. *pil.* The letters PIL stand twice after the figure 7,500, once after *krupnykh* ("large"). The reading *pil* ("saws") is the simplest one, but it is not certain. The figures 38 and 40 after the two items may be sizes or prices; the words after them are unread.
3. *FOB Shtetin.* Stettin (Szczecin) was the Baltic port for German exports to Soviet Russia in 1920–21.
4. *zaderzhalos'.* The cipher has neuter ZADERJALOSQ after *vydacha*, as written.
5. Kopp's other reports of these days on industrial orders (CypherSolver reads several of his December dispatches) may name the goods. I have not compared them.

## 6. Prior art and limits

On 27 December 2026 (03:35–04:07 UTC) I checked the following for dispatch 744, indicator 76425, its opening groups (*xensa imget*, *odmop otxez*), catalogue 11235 and Kopp's dispatches of 15 December 1920:

- the CypherSolver repository (fresh clone, commit 9f1629461), its catalogue entry 11235 ("Open as far as checked. No matching reading identified"), its target notes, and its issues and pull requests;
- D. Oranchak's repository doranchak/misc-crypto-mysteries, prinz-ai/historical-ciphers, aaymeloglu/unsolved-ciphers, NoAutopilot/cipher-lab and OrjanLax345/computational-philology-cryptanalysis;
- the AI Decipherment Register (ai.hcportal.eu), Zenodo and a web search.

No reading of no. 744 was found.

**Not checked.** I could not consult A. Nowak, "The Road to Rapallo: Germany in the Soviet Russia's Policy in the Light of Viktor L. Kopp's Reports for Georgy V. Chicherin from 1920–1921", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60:3 (2025), 99–132. Neither the journal's site nor the repository copy could be reached on 27 December 2026. Nor did I check *Dokumenty vneshnei politiki SSSR* III, *Sovetsko-germanskie otnosheniia* II or V. L. Chernoperov's articles. A clear copy of the report may be printed or quoted there. Until that is checked, this paper claims a reading of the intercept, not a first publication of the text. The transcription is that of one reader in two passes.

## Acknowledgements and credits

The annealer and the Russian four-letter model are those of the CypherSolver project (github.com/dbourdeau/cyphersolver, `targets/kopp1920no409/recovery`), used unchanged. The scan belongs to the Central Military Archive (CAW-WBH) and is not reproduced here.

## References

- Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Naczelne Dowództwo WP, Oddział II, I.301.8.660, part 6, PDF pp. 83–84.
- CypherSolver, github.com/dbourdeau/cyphersolver: catalogue 11235; target kopp1920no409 (recovery tools).
- A. Nowak, "The Road to Rapallo …", *Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60:3 (2025), 99–132, doi:10.12775/SDR.2025.EN9.04 (not consulted).

## Data

The data files accompany this paper: `transcription.txt` (85 groups, the lost group as `?????`), `key.json`, `decryption.txt` (the grid as decrypted), `reading.tsv` (one row per word: reading, received letters, status) and `check.py` with its output `check_output.txt`.
