---
title: "„Przynagla się nadsyłanie wiadomości”: eight Polish General Staff cipher telegrams of October–December 1920 to Riga, Reval, Bucharest and Vienna, read with a known key (CAW-WBH I.301.8.640, parts 2 and 3; old CypherSolver catalogue 8992, 8994, 8995, 9286, 9288, 9289, 9291, 9411)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 2"
---

# Summary

Eight outgoing cipher telegrams of the Polish General Staff, sent between 20 October and 31 December 1920, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, parts 2 and 3). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). After 23 August 1920 the code was sent in five-figure groups; the units are recovered by dropping the indicator and cutting the stream into fours (target `kodst1920b`). Read with the published table, with values from earlier papers and with a few new values, the telegrams give:

* **To the Baltic posts (Riga, Reval, Helsingfors).** Warsaw presses for news of Bolshevik troops concentrating around Pskov and Nevel (8992, 31 December); four officers will leave for Riga on 20 December to set up a link with Latvia, and the attaché is to get the Latvian government to ease their journey by rail from the border of Central Lithuania to Riga via Dźwińsk (8994); a suitable officer for intelligence work in Latvia is available, if needed (8995).
* **To Bucharest.** Lieutenant Sikorski's departure from Romania for Poland is held back until further orders (9289, 6 December), and later he is to stay put until a courier arrives with money and instructions (9286, 28 December); the attaché may come to Warsaw without further orders if need be, after consultation and at the minister's wish (9288, 11 December); the movement of Bolshevik transports to the front is to be watched closely (9411, Bucharest copy, 20 October).
* **To Vienna.** The return of an officer is held back until further orders (9291, 3 December).

Of 211 code units, 155 (73.5%) have a value of grade A or B in the published key. With values published earlier 189 (89.6%) are read, and with the new values 199 (94.3%); two are conjectures and ten are open. Every telegram is read to 91.7% or more of its units. By whole words 120 of 132 (90.9%) are read; three telegrams stay below 90% by words (8992: 88.0%, 9286: 86.7%, 9291: 85.7%).

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`), his readings of the following went online on 28 December 2026 at 14:03 UTC, before they appeared here; **the first published readings are therefore his**: 8992: /m/1440; 8994: /m/1442; 8995: /m/1443; 9286: /m/1429; 9288: /m/1431; 9289: /m/1432; 9291: /m/1434; 9411: /m/1512. The source of each value used here is named in the values file.

**Status.** These are not first decipherments of the code. As far as checked (CypherSolver files, issues and pull requests to commit e9974e9b; GitHub-wide code search for the opening groups; Zenodo; the AI Decipherment Register; the Piłsudski Institute of America's online fonds 701 by register number and subject; web searches; 28 December 2026), no reading of these telegrams was found. CypherSolver describes the sheets ("No interlinear decipherment or associated reading identified") in `research/sweep_2026-12-12_viennabucarest` and `_rigamil`. The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II (1961) and III (1964), and the published documents of the Riga peace talks have **not** been searched, so no priority is claimed.

# The documents

| Cat. | Dispatch | Register | Date | To | Part, PDF p. | Units |
|---|---|---|---|---|---:|---:|
| 8992 | 60039 | 58985/II | 31 Dec | Reval, Riga, Helsingfors (Piskor) | 2, 32 | 41 |
| 8994 | 58424 | 57088/II | 19 Dec | Riga (Kuliński) | 2, 34 | 47 |
| 8995 | 57876 | 57080/II | 18 Dec | Riga (Kuliński) | 2, 35 | 20 |
| 9286 | 57345 | 58965/II | 28 Dec | Bucharest (Piskor) | 2, 18 | 25 |
| 9288 | 55617 | 57333/II | 11 Dec | Bucharest (Rozwadowski) | 2, 20 | 33 |
| 9289 | 55880 | 55188/II | 6 Dec | Bucharest (Kuliński) | 2, 21 | 18 |
| 9291 | 55158 | 55158/II | 3 Dec | Vienna (Stanslicki) | 2, 24 | 12 |
| 9411B | 48233 | 46984/II | 20 Oct | Bucharest (Starżewski) | 3, 58 | 15 |

The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. The name in brackets is the officer who signed. Catalogue 9411 covers two sheets under one number, to Sevastopol (PDF p. 7) and to Bucharest (PDF p. 58); they carry different texts, and only the Bucharest text is given here. Each sheet was read from contrast-enhanced crops of the WBH scan and checked group by group against an independent machine reading; the group counts and first and last groups agree with CypherSolver's sheet descriptions.

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each text and the grade A/B hits counted.

| Text | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 8992 | 5139206748 | 65.7 | 79.0 | 29 | 15 (0/2000) |
| 8994 | 5089412367 | 60.7 | 89.9 | 34 | 17 (0/2000) |
| 8995 | 9136584702 | 35.8 | 35.2 | 17 | 10 (0/2000) |
| 9286 | 1705983246 | 25.6 | 24.2 | 16 | 10 (0/2000) |
| 9288 | 6247398051 | 64.0 | 75.6 | 26 | 12 (0/2000) |
| 9289 | 3459017826 | 17.8 | 15.9 | 15 | 10 (0/2000) |
| 9291 | 7130829546 | 10.6 | 5.9 | 9 | 6 (0/2000) |
| 9411B | 6274503981 | 16.0 | 20.2 | 11 | 8 (0/2000) |

9291 has only 12 units and falls below the acceptance rule. It is kept because its text reads plainly (*wstrzymać … do nadejścia dalszych rozkazów*, as in 9289) and no random order reaches its count; it should be treated with that caution.

**Counting.** A unit is read if its key value is grade A or B (*Key*); if its value was published earlier and fits here (*Others*: key values of grade C accepted in earlier papers, and values of the author's companion papers of 28 December 2026 on other telegrams of this code, named in `values.tsv`); or if it is new and at least two independent places support it (*New*). Conjectures and open units are not counted. Separators count as units but not as words. A word counts by its weakest unit.

| Text | Units | Key | Others | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8992 | 41 | 29 | 5 | 4 | **38** | **92.7** | 0 | 3 | 22/25 | 88.0 |
| 8994 | 47 | 33 | 9 | 2 | **44** | **93.6** | 1 | 2 | 27/30 | 90.0 |
| 8995 | 20 | 17 | 3 | 0 | **20** | **100.0** | 0 | 0 | 13/13 | 100.0 |
| 9286 | 25 | 16 | 5 | 2 | **23** | **92.0** | 0 | 2 | 13/15 | 86.7 |
| 9288 | 33 | 25 | 5 | 1 | **31** | **93.9** | 1 | 1 | 19/21 | 90.5 |
| 9289 | 18 | 15 | 2 | 0 | **17** | **94.4** | 0 | 1 | 10/11 | 90.9 |
| 9291 | 12 | 9 | 2 | 0 | **11** | **91.7** | 0 | 1 | 6/7 | 85.7 |
| 9411B | 15 | 11 | 3 | 1 | **15** | **100.0** | 0 | 0 | 10/10 | 100.0 |
| All | 211 | 155 | 34 | 10 | **199** | **94.3** | 2 | 10 | 120/132 | 90.9 |

**New values.** *nad* (2315), *koncentrac-* (2916), *we* (6810, in Ne-we-l), *Ryg-* (6640), *Dźwińsk* (1972), *pieniądz-* (4780), *obserw-* (6400), and three key values of grade C confirmed by further places: *wykonać* (7347), *kurjer* (0336), *bm.* (5608). Their evidence is in `values.tsv`. Unit 8533, which one earlier paper read as *rotmistrz*, is taken here as *podporucznik*, as another earlier paper showed from "Haller generał [8533]" on sheets signed "Generał podporucznik".

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied.

**8992** (31 December, to Reval, Riga and Helsingfors).
Nr Ew/5 nr 58450 [z] 2 grudnia <..>. Przynagla się nadsyłanie wiadomości o koncentrac(ji) wojsk bolszewickich w okolicach Psków <..> Newel – <..>. Rozkaz dokładnie wykonać.
*Re Ew/5 no. 58450 of 2 December <..>: you are urged to send information on the concentration of Bolshevik troops in the area of Pskov <..> Nevel – <..>. Carry out the order exactly.*

**8994** (19 December, to Riga).
20 grudnia wyjeżdża do Rygi 4 oficerów celem nawiązania łączn(ości) <..>owej z Łotw(ą) <..>. Uzyskać u rządu łotewskiego ułatwienia na przejazd koleją od granicy Lit[wy] Środkowej do Ryg(i) przez Dźwińsk.
*On 20 December four officers leave for Riga to establish a <..> link with Latvia. Obtain from the Latvian government facilities for their journey by rail from the border of Central Lithuania to Riga via Dźwińsk.*

**8995** (18 December, to Riga).
Jest w dyspozycji odpowiedni oficer dla wywiadu na Łotwie. Zawiadomić, czy potrzebny. Przeznacz(…).
*A suitable officer for intelligence work in Latvia is available. Report whether he is needed. Assign(…).* The last unit ends the sheet.

**9286** (28 December, to Bucharest).
Podporucznik Sikorski <..> ma pozostać w <..> do przyjazdu kurjer(a), kto(ry) przewi(ez)ie pieniądze i instrukcje.
*Lieutenant Sikorski <..> is to stay in <..> until the courier arrives, who will bring money and instructions.* The code has *kurjer-i kto-ra przewi-ie*: the endings do not fit a masculine courier, and *-ez-* is missing. A woman courier (*kurjerki, która*) would fit the endings but not the unit *kurjer*, which elsewhere takes *-em* and *-a*. The sense is not in doubt; the words are counted as read.

**9288** (11 December, to Bucharest).
Na tamt. nr 22[-]a z <..> bm. poleca się w razie potrzeby, po porozumieniu i na życzenie posła, bez dalszych rozkazów przyjechać do Warszaw(y).
*To your no. 22-a of the <..>th: if need be, after consultation and at the minister's wish, you are instructed to come to Warsaw without further orders.*

**9289** (6 December, to Bucharest).
Wstrzymać aż do rozkazów wyjazd z Rumunji do kraju podporucznika Sikorski<..>.
*Hold back Lieutenant Sikorski's departure from Romania for Poland until further orders.* The unit after *Sikorski* is open here and in 9286.

**9291** (3 December, to Vienna).
Wstrzymać powrót <..>skiego do nadejścia dalszych rozkazów.
*Hold back <..>ski's return until further orders arrive.* The open unit begins a surname; it occurs with the same surname in other telegrams of the code ("dla porucznika <..>skiego").

**9411B** (20 October, to Bucharest).
Poleca się bacznie obserwować ruch transportów bolszewickich na front poważ(…).
*You are instructed to watch closely the movement of Bolshevik transports to the front <..>.* The Sevastopol sheet of the same number, not counted here, asks for the arrival of Soviet units "from the Polish front" to be watched and dated; together they point to troops moved south after the armistice of 12 October.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, parts 2 and 3: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values of the author's companion papers of 28 December 2026 (markprizmic1-source/preprints, folders named by old catalogue number: 6743, 6832, 9234, 9238, 9241, 9244, 9248, 9263, 9285, 9325, 9358, 9362, 9363, 9367, 9369, 9390, 9405, 9417, 9427), each named in `values.tsv`.

# Data

`telegrams.txt` (transcriptions with digit orders and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
