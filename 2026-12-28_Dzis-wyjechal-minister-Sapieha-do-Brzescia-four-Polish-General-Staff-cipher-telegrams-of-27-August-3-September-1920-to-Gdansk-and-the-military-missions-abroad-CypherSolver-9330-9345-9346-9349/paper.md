---
title: "„Dziś wyjechał minister Sapieha do Brześcia”: four Polish General Staff cipher telegrams of 27 August–3 September 1920 to Gdańsk and the military missions abroad, read with a known key (CAW-WBH I.301.8.640, part 6; old CypherSolver catalogue 9330, 9345, 9346, 9349)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 2"
---

# Summary

Four outgoing cipher telegrams of the Polish General Staff, sent between 27 August and 3 September 1920 to General Borowski in Gdańsk and, by Hughes apparatus and radio, to the Polish military missions abroad, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 6). Each is kept in two copies. They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with the published table, with values from the author's earlier papers and with three new values, they give:

* **28 August (9345).** Minister Sapieha left today for Brest to meet Dąbski; on the whole no change at the front; our regrouping is under way.
* **27 August (9330).** West of the line <..>–Mława a further 3,000 prisoners and much booty were taken; Osowiec, Grajewo and <..>czyn were occupied; in a raid on Kobryń 1,100 prisoners and the staff of the 57th Bolshevik Division were taken; local fighting from Brest to the Dniester.
* **30 August (9346).** Sokółka taken; north of Bełz fighting with Budyonny's cavalry; Pawlenko's army is crossing the Dniester. It ends with an instruction from the cipher section: correspondence with the Supreme Command is to use the special cipher.
* **3 September (9349).** East of Zamość Budyonny's beaten cavalry, which suffered enormous losses, is being pursued; in the north Suwałki has been taken.

Of 205 code units, 145 (70.7%) have a value of grade A or B in the published key. With values published earlier 188 (91.7%) are read, and with the new values 191 (93.2%); five are conjectures and nine are open. Every telegram is read to 90% or more of its units (9349 just: 37 of 41). By whole words 94 of 107 (87.9%) are read; only 9345 reaches 90% by words.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks for the earlier version did not cover that site. For the following his lists do not date the reading, so **which came first is not known**: 9330: /m/1825; 9345: /m/1846; 9346: /m/1851; 9349: /m/1875. 

**Status.** These are not first decipherments of the code. The war news in 9330, 9346 and 9349 was public at the time: the same facts, in other words, are in the General Staff's daily press communiqués nos. 636–645 (24 August–3 September 1920), printed in Pomarański (1920). Not in those communiqués are Sapieha's journey in 9345 and the cipher instruction in 9346. As far as checked (CypherSolver files to commit 2dcc8105, its issues and pull requests; GitHub-wide code search for the opening groups and the office numbers; five other solvers' repositories; Zenodo; the AI Decipherment Register; the Piłsudski Institute of America's online fonds 701 by title for 20 August–5 September 1920; web searches; 28 December 2026, 21:26–23:00 UTC), no reading of these telegrams was found. CypherSolver lists the sheets with their first and last groups (`research/sweep_2026-12-12_auguststaff`, `_minskparis`, `_septembermissions`; `research/hunt_2026-12-22/wbh_b/held.json`), as having no interlinear decipherment. The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III (1964), and *Bitwa warszawska. Dokumenty operacyjne* have **not** been searched, so no priority is claimed.

# The documents

| Cat. | Dispatch | Date | To | PDF p. | Units |
|---|---|---|---|---:|---:|
| 9330 | 38738 (Sz. 38557/II) | 27 Aug | Gen. Borowski, Gdańsk; Hughes list | 52 (copy 53) | 76 |
| 9345 | 39043 (Sz. 38905/II) | 28 Aug | Hughes list (13 posts); radio (5 posts) | 81 (copy 82) | 31 |
| 9346 | 39229 (Sz. 38919/II) | 30 Aug | Gen. Borowski, Gdańsk; Hughes list | 90 (copy 91) | 57 |
| 9349 | 39677 (Sz. 38985/II) | 3 Sep | Hughes list; Gen. Borowski, Gdańsk | 119 (copy 118) | 41 |

The Hughes list on the sheets is Paris, London, Washington, Rome, Vienna, Bern, Brussels, Belgrade, Bucharest, Budapest, Stockholm, Copenhagen and Gdańsk; 9345 also went by radio to Constantinople, Riga, Reval, Sevastopol and Helsingfors. All four are in five-figure groups: the first group is the indicator, and the rest are joined and cut into four-figure code units (target `kodst1920b`). The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. Each sheet was read from contrast-enhanced crops of the WBH scan, compared with its second copy and checked group by group against an independent machine reading. In 9346 the first digit of group 23 is overtyped on both copies; only 6 gives a reading (*Pa-wl-en-ki*), so the group is read 69593.

Of the other sixteen telegrams of 640/6 that the author examined, three read with this code are below 90% and are left for later (9328, 9329, 9348), one is too short to fix its order (9344), and twelve, all to General Listowski of the Polish peace delegation at Minsk (19 August–1 September 1920), do not fit *Kod St I* under any digit order or cut and look like another system.

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is at least 8 units, a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each text and the grade A/B hits counted. The order of 9330 is that of CypherSolver's sheet 6556 (PDF 44, to Gdańsk, the same day); that of 9346 is also held, for sheet 6269 (part 1, PDF pp. 55–56, November 1920). The orders of 9345 and 9349 are not among CypherSolver's held orders.

| Text | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9330 | 9261034875 | 100.3 | 183.6 | 52 | 20 (0/2000) |
| 9345 | 4873216590 | 25.3 | 28.5 | 19 | 11 (0/2000) |
| 9346 | 8312569074 | 77.6 | 121.7 | 47 | 20 (0/2000) |
| 9349 | 5381062947 | 56.6 | 65.1 | 28 | 15 (0/2000) |

**Counting.** A unit is read if its key value is grade A or B (*Key*); if its value was published earlier and fits here (*Others*: values of the author's companion papers of 28 December 2026 on other telegrams of this code, each named in `values.tsv`); or if it is new and at least two independent places support it (*New*); for the names and numbers of the war reports one of the two may be the printed communiqué of the same days. Conjectures and open units are not counted. Separators count as units but not as words. A word counts by its weakest unit.

| Text | Units | Key | Others | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9330 | 76 | 52 | 18 | 1 | **71** | **93.4** | 0 | 5 | 35/39 | 89.7 |
| 9345 | 31 | 19 | 11 | 0 | **30** | **96.8** | 0 | 1 | 18/19 | 94.7 |
| 9346 | 57 | 46 | 5 | 2 | **53** | **93.0** | 3 | 1 | 25/29 | 86.2 |
| 9349 | 41 | 28 | 9 | 0 | **37** | **90.2** | 2 | 2 | 16/20 | 80.0 |
| All | 205 | 145 | 43 | 3 | **191** | **93.2** | 5 | 9 | 94/107 | 87.9 |

**New values.** *Sokółk-* (5941), *-wl-* (4679, in *Pawlenki*) and *57* (8980), each fixed by the communiqué of the same days and supported by a second place for *Sokółk-* (`values.tsv`). Six values found independently here were published earlier today by companion papers on neighbouring sheets and are counted as theirs: *Kobryń* (4669; companion paper 9293), *Suwałk-* (6422), *Zamośc-* (9049), *-wiec* (1849, in *Osowiec*), *3000* (7190) and *my* (0820) (companion paper 9317). With them 6422 replaces the key grade-C value *zupełn*, which companion paper 9395 did not count. Two published values differ for unit 2621 (*przekrocz-/przekracz-* in companion papers 9317, 9362 and 9374, *sforsow-* in 9390); either is the verb of crossing, and the unit after it (*a* or *-ła*) is left as a conjecture.

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied. Spelling as in the code (*armja*, *linji*).

**9330** (27 August, to General Borowski in Gdańsk and the posts on the Hughes list).
Przy <..>[yczn]<..> terenu na zachód od linji <..>[linj] – Mława w<..>to dalszych 3000 jeńców i dużą zdobycz. Zajęliśmy <..>czyn, Osowiec i Grajewo. W wypadzie na Kobryń wzięliśmy 1100 jeńców i sztab 57 dywizji bolszewickiej. Od Brześcia do Dniestru lokalne walki.
*While [systematically clearing] the ground west of the line <..>–Mława, a further 3,000 prisoners and much booty were [taken]. We have occupied <..>czyn [Szczuczyn?], Osowiec and Grajewo. In a raid on Kobryń we took 1,100 prisoners and the staff of the 57th Bolshevik Division. From Brest to the Dniester, local fighting.* Communiqué no. 637 of 26 August gives the clearing of the ground "na zachód od linji Mława – Ciechanów" (over 3,000 stragglers), the raid on Kobryń ("około 1000 jeńców, w tem cały sztab 57-ej dywizji sowieckiej") and Grajewo; no. 636 Osowiec.

**9345** (28 August, by Hughes to thirteen posts and by radio to five).
Dziś wyjechał minister Sapieha do Brześcia celem spotkania się z Dąbsk(im). Naogół na froncie bez zmian. Nasze przegr<..>nie w toku.
*Today Minister Sapieha left for Brest to meet Dąbski. On the whole no change at the front. Our regrouping is under way.* Jan Dąbski headed the Polish delegation at the Minsk talks.

**9346** (30 August, to General Borowski and the posts on the Hughes list).
Oddziały nasze zajęły Sokółk(ę). Na północ od Be[łz]a walki z jazdą Budiennego. Armja Pawlenki przekr[a]cza Dniestr i zajęła <..>. Od [sekcji] szyfrowej: do korespondencji z Naczdow używać szyfru specjalnego.
*Our units have taken Sokółka. North of Bełz, fighting with Budyonny's cavalry. General Pawlenko's army is crossing the Dniester and has taken <..>. From the cipher [section]: for correspondence with the Supreme Command use the special cipher.* Communiqués nos. 639–640 (28–29 August): "Na północ od Bełza zacięte walki z armją konną Budiennego"; "Armja generała Pawlenki … sforsowała przejścia przez Dniestr"; Sokółka. The last sentence is not in print.

**9349** (3 September, to the posts on the Hughes list and General Borowski).
<..> <..> na Dniestr. Na wschód od Zamościa [ścig]amy rozbitą jazdę Budiennego, która poniosła olbrzy[mie] straty. Na północy zajęliśmy Suwałk(i).
*<..> to the Dniester. East of Zamość we are [pursuing] Budyonny's beaten cavalry, which has suffered enormous losses. In the north we have taken Suwałki.* Communiqués nos. 643–644 (1–2 September): Budyonny's army beaten round Zamość, "nie bacząc na olbrzymie straty"; Suwałki entered on 1 September.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 6: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values of the author's companion papers of 28 December 2026 (markprizmic1-source/preprints, folders named by old catalogue number), each named in `values.tsv`.
* S. Pomarański, *Pierwsza wojna polska (1918–1920)*, Warsaw 1920, communiqués nos. 636–645, pp. 286–290 (Jagiellonian Digital Library, item 367791).
* Piłsudski Institute of America, fonds 701 (online), searched by title for 20 August–5 September 1920; none of these four telegrams is there.

# Data

`telegrams.txt` (transcriptions with digit orders and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
