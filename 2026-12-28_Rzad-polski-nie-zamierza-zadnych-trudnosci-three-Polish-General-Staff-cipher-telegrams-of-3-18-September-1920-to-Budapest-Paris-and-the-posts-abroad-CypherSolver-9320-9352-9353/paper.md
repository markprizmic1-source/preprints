---
title: "„Rząd polski nie robi żadnych trudności”: three Polish General Staff cipher telegrams of 3–18 September 1920 to Budapest, Paris and the posts abroad, read in part with a known key (CAW-WBH I.301.8.640, parts 6 and 7; old CypherSolver catalogue 9320, 9352, 9353)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Three outgoing cipher telegrams of the Polish General Staff, of 3, 4 and 18 September 1920, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, parts 6 and 7). They are in the four-figure staff code *Kod St I* (table by Craig Vander Galien and later contributors to CypherSolver, target `kodst1920`). They were sent in five-figure groups, and the units are recovered as in target `kodst1920b`. This paper is a partial reading. It is a companion to the author's paper on eleven telegrams of the same weeks ("By natychmiast energicznie kontruderzyć"). The telegrams give:

* **To Paris (9353, 4 September).** Germany has asked for <..> to move Bolsheviks through <..> from <..> into the interior of Germany, presumably Red Army men interned in East Prussia after the Battle of Warsaw. The Polish government is making no difficulties.
* **Circular war report (9320, 18 September).** The Ukrainian army has taken <..> and the cavalry Jazłowiec. Polish units are on a line of three places that are not read. Large booty was taken at Łuck. Bolshevik attacks on Kobryń have failed. "Our delegation has arrived in Riga."
* **To Budapest (9352, 3 September).** A man is to be sent by the train "<..> 1" to an *ekspozytura*, a branch office; the names are not read.

Of 127 code units, 81 (63.8%) have a grade A or B value in the published key, with values published earlier 105 (82.7%), and with the new values 110 (86.6%) are read; one is a conjecture and 16 are open. By whole words, 57 of 74 (77.0%) are read. The open units are almost all place and personal names that occur only once in the code, so no second place supports them. The war report (9320) can be completed from the General Staff's press communiqué of 18-19 September 1920, which has not yet been compared.

**Version 2** corrects the title and the text of 9353. Version 1 guessed unit 0839 as *zamierza* ("intends"). It is *robi*: the Polish government "is making no difficulties". Four more units are now read: 1293 *głęb-*, 0321 *-ają*, 1961 *-ś-* and 4697 *ekspozytur-*.

**Change in version 3.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks for the earlier version did not cover that site. For the following his lists do not date the reading, so **which came first is not known**: 9320: /m/1919; 9352: /m/1878; 9353: /m/1880. 

**Status.** These are not first decipherments of the code. The same prior-art check as for the companion paper applies (28 December 2026): CypherSolver to commit 3c84d992, GitHub code search for the opening groups, Zenodo, the AI Decipherment Register and web searches. No reading of these telegrams was found. CypherSolver was looked at again on 29 December (commit b493608da0): it has the groups of these sheets, but no reading. The printed collections and the communiqués have not been compared, and no priority is claimed.

# The documents

| Cat. | Dispatch | Office no. | Date | To | Part, PDF p. | Units |
|---|---|---|---|---|---:|---:|
| 9352 | 37943a | 38992/II | 3 Sep | military attaché, Budapest | 6, 123 | 36 |
| 9353 | 40179a | 38998/II | 4 Sep | Polish military mission, Paris | 6, 125 | 35 |
| 9320 | 42987 | 41789/II | 18 Sep | circular (Gdańsk, Gen. Borowski) | 7, 47-48 | 56 |

9320 survives in two copies (pp. 47 and 48), and they have the same groups. The catalogue numbers are old ones, withdrawn by CypherSolver from its open count on 13 December 2026.

# Method and counts

The method, the acceptance rule and the counting are those of the companion paper: a full search of the 3,628,800 digit orders with CypherSolver's `fit.py`, a margin of 12 or more and 15 or more above the best of ten in-group shuffles, and a 2,000-random-order control. 9353's order is that of 9350 (4 September, in the companion paper).

| Text | Digit order | Margin | Above best shuffle | Key A/B hits | Random max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9352 | 8346719052 | 37.2 | 47.0 | 24 | 12 (0/2000) |
| 9353 | 7289053416 | 53.1 | 59.6 | 24 | 13 (0/2000) |
| 9320 | 9714832056 | 60.5 | 75.2 | 33 | 17 (0/2000) |

| Text | Units | Key | Published | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9352 | 36 | 24 | 6 | 1 | **31** | **86.1** | 1 | 4 | 13/18 | 72.2 |
| 9353 | 35 | 24 | 5 | 2 | **31** | **88.6** | 0 | 4 | 19/23 | 82.6 |
| 9320 | 56 | 33 | 13 | 2 | **48** | **85.7** | 0 | 8 | 25/33 | 75.8 |
| All | 127 | 81 | 24 | 5 | **110** | **86.6** | 1 | 16 | 57/74 | 77.0 |

Five values are new since version 1 and rest on two or more telegrams each:

* 0839 *robi*: "czy robi-one przygotowania" (6372), "do prze-robi-enia" (6316), and here "nie robi żadnych trudności". *Zamierza* fits neither 6372 nor 6316.
* 1293 *głęb-*: "głęb-ok-ie wypady" (6793), "do głęb-ok-iej" (46780), and here "do głęb-i Niemiec".
* 0321 *-ają*: "potwierdz-ają" (9445), and here a verb in *-ają się*.
* 1961 *-ś-*: "osiągnęli-ś-my" (44131), and here "wzięli-ś-my".
* 4697 *ekspozytur-*: "szefa ekspozytury" of Section II (37798), "jest oficerem ekspozytury" (6661), and here "do ekspozytury".

The other values beyond the key's grade A/B entries were published in the author's companion papers of 28 December 2026. `values.tsv` names the source of each. In version 1 "<..> i Niemiec" was counted as three words; it is two, *głębi Niemiec*, so the total is now 74.

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied.

**9352** (3 September, to Budapest).
Na tamt. nr 529 z 31 [8]: należy Ul-in-ca odstawić pociągiem "<..> 1" do ekspozytury <..> b. w. w <..>ie <..>y Sobieski.
*To your no. 529 of 31 [August]: Ul-in-ca(?) is to be sent by the train "<..> 1" to the branch office <..>; <..> Sobieski.* The sense of the names is not recovered.

**9353** (4 September, to Paris).
Niemcy zwróciły się z prośbą o <..> przetransportowania przez <..> bolszewików z <..> do głębi Niemiec. Rząd polski nie robi żadnych trudności <..>.
*Germany has asked for <..> to transport through <..> Bolsheviks from <..> into the interior of Germany. The Polish government is making no difficulties <..>.*

**9320** (18 September, circular).
Armja ukraiń<..> zajęła <..>e – Jazłowiec, <..>. Oddziały nasze <..>ają się do linji <..> – <..> – <..>. W Łucku <..> wzięliśmy dużą zdobycz. Bolszewicy bez rezultatu atakują Kobryń wzmożon(…). Nasza delegacja przyjechała do Rygi.
*The Ukrainian army has taken <..>, Jazłowiec and <..>. Our units <..> to the line <..> – <..> – <..>. At Łuck we took large booty. The Bolsheviks attack Kobryń <..> without result. Our delegation has arrived in Riga.* The Riga peace conference opened on 21 September.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, parts 6 and 7: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values of the author's companion papers of 28 December 2026 (markprizmic1-source/preprints), each named in `values.tsv`.

# Data

The data files are `telegrams.txt`, `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number above.
