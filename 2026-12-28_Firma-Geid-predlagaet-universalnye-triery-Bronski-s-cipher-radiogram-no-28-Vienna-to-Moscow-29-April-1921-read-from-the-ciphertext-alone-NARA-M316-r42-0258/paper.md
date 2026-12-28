---
title: "“Firma Geid predlagaet universal'nye triery”: Mieczysław Broński's cipher radiogram no. 28, Vienna to Moscow, 29 April 1921, on an offer of grain-cleaning machines, read from the ciphertext alone"
author:
  - "Mark Vladimir Prizmic, Independent Researcher, Anaheim, CA"
  - "ORCID 0009-0005-7729-3029 · markvprizmic@alumni.ucla.edu"
date: "Working paper, version 1, 28 December 2026"
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

## Abstract

A typed American copy of an intercepted Soviet radiogram from Vienna to Moscow, addressed to Georgy Chicherin and signed by Mieczysław Broński, is preserved in the State Department's decimal file 861.00 (NARA microfilm M316, roll 42, frame 0258). It bears the number 28, the indicator 19108–32602 and 52 five-letter groups. The WWI Cipher Repository lists it as undeciphered and the CypherSolver catalogue carries it as no. 12712. It is a single columnar transposition of Russian written in Latin letters: 260 letters in a grid of 21 columns. The second indicator group encloses the letter count (3|260|2). I recovered the column order from the ciphertext alone. All 38 words are read: 29 stand as received and 9 need one or more letters corrected, and 247 of the 260 letters agree with the reading as received. The message is for A. M. Lezhava, deputy People's Commissar of Foreign Trade. It reports an offer from the Austrian firm Heid of universal trieurs (grain-cleaning machines) at 36,200 Austrian crowns free on board at Stettin, and says the firm can deliver about a thousand of them at short notice. I found no earlier reading.

## 1. The document

The sheet is a typed copy made for the U.S. High Commission at Constantinople, filed in NARA RG 59, 861.00, and filmed on M316, roll 42, frame 0258 (digital copy in RG 64, series 530216169). Its heading reads *April 30th 1921. From Wien to Moscow — Tchicherin Moskau — Numer 28 — 19108 — 32602*. The close, in clear, is *19108 Nr 32602 Aprelia 29 Nr 294 Bronsky*. The American copyist added a note that the message is "probably in Russian", judging by the word *aprelia*.

The text is 52 groups of five letters in clean typewriting. No group is damaged or missing.

## 2. The system and the key

The plain text, Russian in Latin letters with *x* between some words, is written in rows of 21 letters and sent column by column in a fixed order. With 260 letters the grid has twelve full rows and eight letters in a thirteenth, so the first eight columns hold 13 letters and the other thirteen hold 12.

The second indicator group, 32602, encloses the number of letters: 3|260|2. The same pattern appears in two earlier radiograms of Broński that others have read: no. 160 of 19 November 1920 (23913: 391 letters; CypherSolver `targets/bronski1920no160`) and no. 179 of 13 December 1920 (24383: 438 letters; `targets/bronski1920no179`). Their column orders do not fit no. 28. No order for it is held in the CypherSolver repository, in D. Oranchak's tables, or in my own earlier papers.

**Sending order.** For each block of the ciphertext in turn, the plain column it fills (columns numbered from 0): 3, 12, 7, 11, 14, 17, 20, 0, 10, 18, 9, 1, 4, 8, 15, 19, 5, 13, 6, 16, 2.

## 3. Method and controls

I searched for the order by simulated annealing over column orders at every width from 6 to 24. The score was a four-letter model of Russian in this transliteration, built from the letter counts of the Soviet document collection held in the CypherSolver repository (`targets/swet1921/dvp.u32.gz`). Only width 21 stood out: +0.226 per letter, against −0.55 or lower at every other width. At width 21, 46 of 60 restarts reached the same order. Three copies of the ciphertext with the letters shuffled reached only −0.606 to −0.625 at width 21.

A second control uses no language model. A fixed list of twenty common Russian three-letter strings, chosen in advance (*sto, pre, pro, ost, ogo, ova, eni, tel, ast, tor, ani, nos, raz, eto, nie, ego, ere, sti, kot, tsi*), occurs 11 times in the decryption. With the same letters and 2,000 random width-21 orders it occurs 1.9 times on average (standard deviation 1.4, maximum 9); no random order reaches 11. `check.py` recounts this control.

## 4. Counts

There are 38 words, not counting four separators *x*. Of these, 29 stand as received and 9 are corrected; none is unread, so all 38 are read (100%). Of the 260 letters, 247 (95.0%) agree with the reading as received.

The corrections are: *dlae* → *dlia*, *fiema* → *firma*, *prxdlagaet* → *predlagaet*, *unrwersalqnye* → *uniwersalqnye*, *klasia* → *klassa*, *tdidcatq* → *tridcatq*, *abcmpo* → *awstro*, *tysiaezi* → *tysiaczi*, *seop* → *stop*. Most are single letters. *Abcmpo* accounts for six of the thirteen wrong letters but has one cause: the word was written somewhere along the way in Cyrillic, *австро*, and read as the Latin look-alikes *a b c m p o*.

## 5. The text

**As received (Latin letters of the cipher, word division mine):**

> dlae lezawy x fiema x geid x prxdlagaet unrwersalqnye triery klasia piatq marki dwe s wentiliaciei luchshego ispolnenia tdidcatq shestq tysiach dwesti abcmpo kron fob x stetin x bez upakowki okolo tysiaezi trierow raznyh razmerow mojet dostawitq kratkosroczno seop telegrafiruite sroczno washe reshenie

**In Cyrillic:**

> Для Лежавы. Фирма Гейд предлагает универсальные триеры класса пять, марки ДВЕ(?), с вентиляцией, лучшего исполнения, тридцать шесть тысяч двести австро-крон фоб Штеттин, без упаковки. Около тысячи триеров разных размеров может доставить краткосрочно. Стоп. Телеграфируйте срочно ваше решение.

**In English:**

> For Lezhava. The firm Heid offers universal trieurs, class five, mark "DWE"(?), with ventilation, of the best workmanship, at 36,200 Austrian crowns fob Stettin, without packing. It can deliver about a thousand trieurs of various sizes at short notice. Stop. Telegraph your decision urgently.

## 6. Notes

1. *Heid.* The Maschinenfabriks-Actiengesellschaft N. Heid of Stockerau, near Vienna, was founded by Nikolaus Heid in 1883 and at first made only trieurs for farming and milling (*Darstellungen wirtschaftlicher Unternehmungen*, vol. II, Wienbibliothek). The cipher spells the name *geid*, as Russian renders German *H*.
2. *Triery.* A trieur is a rotating cylinder that sorts seed and grain by size. "Universal" trieurs were sold for both purposes.
3. *Marki dwe.* The letters are certain. They may name a maker's model (DWE) or be the Russian number *dve*, "two". I leave the phrase open.
4. *The price.* The text does not say whether 36,200 crowns is the price of one machine or of a lot.
5. *Lezhava.* Andrei Matveevich Lezhava (1870–1937) was deputy People's Commissar of Foreign Trade in 1921–22 (*Bol'shaia sovetskaia entsiklopediia*, 3rd ed.).
6. *Stettin.* Stettin (Szczecin) was the Baltic port for German and Austrian exports to Soviet Russia in 1920–21. Kopp's SALAMBO radiogram no. 744 of December 1920 reports another order placed FOB Stettin.
7. *The numbers.* The heading gives *Numer 28* and the close *Nr 294*. They are given here as copied; which of them is Broński's dispatch number is not certain.

## 7. Prior art and limits

On 28 December 2026 (04:24–06:20 UTC) I searched for catalogue 12712, frame 042-0258, the cipher groups (*extis taber kihin silyn*, *qmlie*, *kzapo*), the indicator, the names and the words of the reading in:

- the CypherSolver repository (fresh clones, commits 7ddff1434, 0aac5d2e7 and 526a3b1ed), its catalogue entry ("Listed as undeciphered by the WWI Cipher Repository"), its target notes, and its issues and pull requests;
- D. Oranchak's repository doranchak/misc-crypto-mysteries and the repositories of other solvers (OrjanLax345, prinz-ai, NoAutopilot, KubaFracek, JOPPA5, y22t19053, aaymeloglu, bdudout), and GitHub code and commit search;
- the AI Decipherment Register (ai.hcportal.eu, all 2,184 records), Zenodo and a web search.

No reading of this message was found.

**Not checked.** I did not consult *Dokumenty vneshnei politiki SSSR* IV or the published papers of the People's Commissariat of Foreign Trade. A clear copy of the message may be printed there. The transcription is that of one reader, checked against an enlargement of the frame.

## Acknowledgements and credits

The CypherSolver catalogue (D. Bourdeau and contributors) identified the frame, and the WWI Cipher Repository (G. Lasry) lists the message as undeciphered. The indicator convention was first shown in the readings of Broński's nos. 160 and 179 in the CypherSolver repository. The letter counts behind the language model are those of the CypherSolver repository. The scan belongs to the U.S. National Archives and is not reproduced here.

## References

- U.S. National Archives, RG 59, Central Decimal File 1910–29, 861.00, microfilm M316, roll 42, frame 0258 (catalog.archives.gov, RG 64 series 530216169).
- CypherSolver, github.com/dbourdeau/cyphersolver: catalogue 12712; targets bronski1920no160, bronski1920no179, swet1921.
- WWI Cipher Repository, ww1ciphers.com: NARA RG 59 M316 r42 0258.
- *Darstellungen wirtschaftlicher Unternehmungen*, vol. II, "Maschinenfabriks-Actiengesellschaft N. Heid, Stockerau" (Wienbibliothek, digital.wienbibliothek.at).
- *Bol'shaia sovetskaia entsiklopediia*, 3rd ed., "Lezhava, Andrei Matveevich".

## Data

The data files accompany this paper: `transcription.txt` (the 52 groups), `key.json` (width, sending order, indicator), `decryption.txt` (the grid as decrypted), `reading.tsv` (one row per word: reading, received letters, status) and `check.py` with its output `check_output.txt`.
