---
title: "“Mogu nemedlenno kupit’ u Orenshteina i Koppelia tri ekskavatora”: Viktor Kopp’s SALAMBO radiogram no. 491 of 13 November 1920 on purchases for Lezhava, read from the cipher alone"
subtitle: "Central Military Archive, Warsaw (CAW-WBH), I.301.8.660, part 7, PDF pp. 37–38; CypherSolver catalogue 6903"
author: "Mark Vladimir Prizmic (Independent Researcher, Anaheim, CA; ORCID 0009-0005-7729-3029)"
date: "Working paper, version 1, 27 December 2026"
---

# Abstract

A Polish intercept of a Soviet radiogram from Berlin, dispatch no. 491 of 13 November 1920, signed by Viktor Kopp, is read here for the first time as far as I could check. The cipher is a single columnar transposition of Russian written in Latin letters (the SALAMBO system). The indicator, spoken in the heading as *odin sem shest dva* and closed with 11762, gives key number 11 and a length of 762 letters. No order for key 11 was known. The 25-column order was recovered from the ciphertext alone. Under it the text scores 0.362 on a four-letter model of this traffic, against a best of −0.792 for 1,000 shuffled orders (z = 25.1).

The message is a point-by-point reply to telegrams from A. M. Lezhava of the Commissariat of Foreign Trade. It covers school maps bought for 382,320 marks, an order delayed for lack of money, and pens and pencils bought and shipped. It offers three excavators from Orenstein & Koppel at once, noting that the firm reports Reval has already ordered ten. Kopp objects that handing the order to Reval is “tactically and practically impermissible” and contrary to Lezhava’s circular of 5 October, no. 2273.

Of 124 words, 62 come out whole from the key (50.0%). 55 need corrected or filled letters, mostly letter pairs this Toruń hand writes alike. 117 are identified (94.4%) and 7 are not read.

# 1. The document

Polish radio intelligence at Toruń took down the Berlin transmission on 18 November 1920 at 12.30, on forms numbered 2752 (CAW-WBH folios 877–878; PDF pp. 37–38 of the online file I.301.8.660, part 7). The heading reads *berlin nr 117 w 174 – volkskommissar des auswärtigen tchitcherin – moskau – funkspruch nr 491 vom 13 november 1920 salambo odin sem schest dva*. The body runs to 22 lines of five-letter groups and closes *vo 11762 – Kopp ar – 12.12*.

Following the indicator rule of this traffic, the last three figures are the number of letters (762) and the first two the key number (11). I received 747 letters. Five single letters are missing in short groups (*naii, adni, zd k*, and the four-letter group *opaz*, whose missing letter falls at the end; see §3). Two whole five-letter groups were lost.

The catalogue entry of the CypherSolver project (D. Bourdeau and contributors; catalogue 6903) identifies the intercept and gives its folio data. I am grateful for it.

# 2. Method

The transcription (file `transcription.txt`) was made from the scan in one pass. Line 3, groups 4–5, was re-read at higher magnification. The scoring model is a four-letter model with back-off, trained on the decryptions of SALAMBO, ROSSIA and related 1920 Soviet traffic published by the CypherSolver project. Those decryptions supply only letter statistics: no column order of theirs is used.

The column order was found by simulated annealing over orders of every width from 13 to 34. Each run placed two lost five-letter groups anywhere in the stream. Width 25 alone separated from the rest: 0.346 against −0.35 or lower for every other width. The same order came out of two of six random restarts at width 25. The best restarts at other widths, and the same search on a letter-shuffled tape (−0.51), gave no text.

With the order fixed, the four-letter group *opaz* was tested with its missing letter in each position. Putting it last (*opaz?*) raises the score from 0.355 to 0.362. It also makes the word *zakaz* in row 23 come straight from the received letters, so it is adopted.

The key is in `key.json`: width 25, 762 cells, the sending order of the plain-text columns, and the tape with its 15 unknown cells. The plain text is written across rows of 25, and the columns are sent whole, top to bottom. The first 12 columns are one letter longer (762 = 30 × 25 + 12).

**Control.** The key scores 0.3624. 1,000 random column orders of width 25 on the same tape give mean −1.010, sd 0.055 and best −0.792, so z = 25.1, with none at or above. The same order on the tape with its letters shuffled scores −0.978. `check.py` recomputes all of these.

# 3. The reading

`reading.txt` gives the decryption cell by cell, using three marks:

- a lower-case letter is exactly what the key gives (check.py refuses the file otherwise);
- a capital is a letter corrected or filled;
- a dot is a cell not read.

`words.tsv` lists each word with its class. The marker *x*, which brackets names in this traffic, is not counted as a word. A run of unread cells counts as its length divided by 6.5 words.

Most corrections are pairs that this copyist forms almost alike: *c/e* (the commonest), *o/v*, *n/u*, *s/r*, *y/g* and *h/k/b*. The scan does not settle these by itself. On line 3, for example, the group I first read *stnio* is plainly *rtuio* at higher magnification, which is what the key wants. So most corrections are best taken as letters the key decides, not as proven slips of the operator.

Transliterated as received, with corrected letters in capitals and unread stretches shown as “…”:

> x lejave x vasha dva vosem nul x … Chetyre VOsem sem kupil ShkolQnye Karty na summu … TrIsta Vosemqdesiat Dve tysiAChi trista dvadCatq marok stOP Vasha dvesti dvadCatq tri … vypolnenie Zakaza zaderjalosq iz za OtsuTstviia deneg stop vasha dVesti dVadCatq dva peRqia i karandasHi Chastqw kupleny i otpravleny glaVnym je Obrazom zakazanye Budut poStAvliatqsia otdelqnymi parTiiami primu srochnye mery uskoreNIia stop vaSha dvesti shestqdesiat deViatq mogu nemedlenno kupitq u x orensteina x x koppelia x trI ekSKavatoRa no eta firma soobsCaet CHto x reVelq x uje zakazal desiatQ shtuK telegrafiruitE zakazatq li esce Tri stOp perEdaCHu zakazA vo x revele x sChITaw taKtiCheski i praKtiCHeski nedopustiMo i … protivoreCHasCee vaShemu Cirkuliaru ot piatoGo oktiabria nOmer dve tysiaCHi dVesti semqdesiat tri a Vosemq tySiaCh dvesti semq priNiato … mnow kiSpolNeniw stop

In Russian:

> Лежаве. Ваша два-восемь-ноль … четыре-восемь-семь: купил школьные карты на сумму … триста восемьдесят две тысячи триста двадцать марок. Стоп. Ваша двести двадцать три: … выполнение заказа задержалось из-за отсутствия денег. Стоп. Ваша двести двадцать два: перья и карандаши частью куплены и отправлены, главным же образом заказанные будут поставляться отдельными партиями; приму срочные меры ускорения. Стоп. Ваша двести шестьдесят девять: могу немедленно купить у Оренштейна и Коппеля три экскаватора, но эта фирма сообщает, что Ревель уже заказал десять штук; телеграфируйте, заказать ли ещё три. Стоп. Передачу заказа в Ревель считаю тактически и практически недопустимо[й] и противоречащ[ей] вашему циркуляру от пятого октября номер две тысячи двести семьдесят три, а восемь тысяч двести семь принято … мною к исполнению. Стоп.

In English:

> To Lezhava. Your 280 … 487: I bought school maps for the sum of … 382,320 marks. Stop. Your 223: … the filling of the order was delayed by lack of money. Stop. Your 222: pens and pencils have been bought in part and sent; the goods ordered will mainly be supplied in separate lots; I shall take urgent measures to speed this up. Stop. Your 269: I can buy three excavators at once from Orenstein and Koppel, but the firm reports that Reval has already ordered ten; wire whether to order three more. Stop. Handing the order over to Reval I consider tactically and practically impermissible and contrary to your circular of 5 October no. 2273, while [your] 8207 has been accepted … by me for execution. Stop.

The digits of the first reference (“two eight nought … four eight seven”) are spelled out. Part of it, in row 2, is unread. The other unread stretches are the start of row 4 before the sum, 17 letters after “your 223” (row 7), one letter before *protivorechashchee*, and two letters in row 30.

# 4. Counts

From `check.py`:

- **Words:** 124 in all. 62 come out whole from the key (50.0%), 55 need corrected or filled letters, 117 are identified (94.4%) and 7 are not read.
- **Cells:** of 762, 651 are as the key gives them, 78 are corrected or filled, and 33 are not read.

Read letter for letter as received, the text falls well short of 90%. That reflects the copy, not the key.

# 5. Context

Orenstein & Koppel of Berlin built excavators as well as locomotives. Reval (Tallinn) was then the Soviet trade gateway to the West. The message shows Kopp’s Berlin mission buying for the Commissariat of Foreign Trade and resisting the transfer of an order to the trade office in Reval. I have not tried to identify Lezhava’s telegrams nos. 222, 223, 269, 280 and 8207, or the circular no. 2273.

# 6. Priority and limits

The catalogue (CypherSolver at commit 9f1629461) lists the message as open, with no reading.

Searches between 02:51 and 04:07 UTC on 27 December 2026 found no reading and no reservation of this message:

- the CypherSolver issues and pull requests;
- D. Oranchak’s tables;
- the repositories of other active solvers;
- the AI Decipherment Register;
- Zenodo, by topic and by solver;
- web searches in English and Russian.

A. Nowak’s study of Kopp’s reports to Chicherin (*Studia z Dziejów Rosji i Europy Środkowo-Wschodniej* 60/3, 2025) does not cite it.

I have **not** searched *Dokumenty vneshnei politiki SSSR*, vol. III, *Sovetsko-germanskie otnosheniia*, vol. II, or V. L. Chernoperov’s monographs on Kopp. A printed text from the Russian archives may exist.

The transcription is a single pass. The corrections rest mainly on letter shapes, and a second, independent transcription would firm up the count. A reader of Russian should check the reading.

# Data

The files are `transcription.txt`, `key.json`, `decryption.txt`, `reading.txt`, `words.tsv`, `check.py` and `check_output.txt`. Run `python3 -I check.py <path to a clone of github.com/dbourdeau/cyphersolver>`.

# Acknowledgements

The intercept was identified and described in the CypherSolver catalogue (D. Bourdeau and contributors). The letter model is trained on decryptions published there by its contributors. The scans are those published by the Wojskowe Biuro Historyczne.
