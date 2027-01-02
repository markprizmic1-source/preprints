---
title: "„Militpologne”: nine Polish General Staff cipher telegrams of October–December 1920 to the Riga peace delegation, Paris, Vienna, Bern, Bucharest and the attachés abroad, read with a known key (CAW-WBH I.301.8.640, parts 2 and 3; old CypherSolver catalogue 9416, 9419, 9421, 9423, 9424, 9425, 9447, 9448, 9454)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 2"
---

# Summary

Nine outgoing cipher telegrams of the Polish General Staff, sent between 1 October and 10 December 1920, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, parts 2 and 3). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). They are sent in five-figure groups, from which the code units are recovered by dropping the indicator and cutting the stream into fours (target `kodst1920b`). Read with the published table, with values from earlier papers and with some new values, they give:

* **The end of the war in the east, as told to the posts abroad** (9421, 4 October; 9448, 1 October, to the Riga delegation). The pursuit reaches the Słucz; Nieśwież, Mir and Nowogródek; the Lithuanians fall back to the Foch line. 9421 also gives the new telegraphic address of all military posts abroad from 20 October, "Militpologne", while the purchasing mission keeps "Milpolach".
* **Volunteers and visas** (9419, 12 October, circular). Visas and entry permits for Russian soldiers and Russians who wish to join the Russian units formed in Poland are stopped at once, with the end of the war as the reason; they are to be directed to Wrangel.
* **Paris** (9425, 7 October: the Belgian military authorities report that all German troops have been sent from the Rhine to the east; 9424, 29 October: a garbled telegram is to be repeated and the state of the Danzig question reported), **Vienna** (9416, 2 October: locomotives held on the way to Poland), **Bucharest** (9423, 15 October: roubles taken by the Romanians), **Bern** (9447, 10 December: Sahm of Danzig has left for Geneva to work against a mandate for Poland) and **the Riga delegation** (9454, 12 October: petrol for the delegation waits in Danzig).

Of 484 code units, 336 (69.4%) have a value of grade A or B in the published key. With values published earlier 420 (86.8%) are read, and with the new values 443 (91.5%); seven are conjectures and 34 are open. Every telegram is read to 90.0% or more of its units. By whole words 241 of 280 (86.1%) are read; only 9424 (90.9%) and 9425 (93.1%) reach 90% by words.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`), his readings of the following went online on 28 December 2026 at 14:03 UTC, before they appeared here; **the first published readings are therefore his**: 9416: /m/1536; 9419: /m/1542; 9421: /m/1546; 9423: /m/1554; 9424: /m/1560; 9425: /m/1519; 9447: /m/1476; 9448: /m/1499; 9454: /m/1506. The source of each value used here is named in the values file.

**Status.** These are not first decipherments of the code. As far as checked (CypherSolver files, issues and pull requests to commit f507c0c2; GitHub-wide code search for the opening groups; Zenodo; the AI Decipherment Register; web searches; 28 December 2026), no full reading of these telegrams was found. One exception must be stated: **9421 is the same text as CypherSolver `kodst1920` no. 6447** (dispatch 38570, part 3, PDF 85), read there in part (33.3% of units, "… will be from 20 [October] … …t Pol…n"); the copy on PDF 52 is read here in full. A tenth telegram of the same pages, 45945 (45460/II) of 5 October to Petliura's liaison officer on a plot against the Chief Ataman (old no. 9418, PDF 38–39), is left out: the author's companion paper on CypherSolver 9417 already gives its text from the copy on PDF 36. CypherSolver lists the other sheets, with their first and last groups, as withdrawn holds (`research/hunt_2026-12-22/wbh_b/held.json`, "partly readable with the project codebook"). The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II (1961) and III (1964), the published documents of the Riga peace talks and the Piłsudski Institute's fonds 701 have **not** been searched, so no priority is claimed.

# The documents

| Cat. | Dispatch | Register | Date | To | Part, PDF p. | Units |
|---|---|---|---|---|---:|---:|
| 9416 | 45238 | 44494/II | 2 Oct | Vienna | 3, 41 | 46 |
| 9419 | 46792 | 45897/II | 12 Oct | seven posts (Starżewski) | 3, 48 | 80 |
| 9421 | 45551 | 38570/II | 4 Oct | eighteen posts ("Kopja") | 3, 52 | 90 |
| 9423 | 41692 | 46943/II | 15 Oct | Bucharest | 3, 61 | 42 |
| 9424 | 50323 | 49528/II | 29 Oct | Paris, Capt. Morstin (Matuszewski) | 3, 69 | 35 |
| 9425 | 46303 | 45839/II | 7 Oct | Paris, Capt. Morstin | 3, 83 | 43 |
| 9447 | 57563 | 57329/II | 10 Dec | Bern (Kuliński) | 2, 74 | 47 |
| 9448 | 45518 | 45518/II | 1 Oct | Riga, peace delegation (Rozwadowski) | 2, 121 | 65 |
| 9454 | 46733 | 45895/II | 12 Oct | Riga, peace delegation (Starżewski) | 2, 128 | 36 |

The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. The name in brackets is the officer who signed. Each sheet was read from contrast-enhanced crops of the WBH scan and checked group by group against an independent machine reading (tesseract); every disagreement was settled on the image. Three readings need a word: in 9416 group 23 is typed with six digits, *239730*; it is read *39730*, the only one of the three possible cuts with which the digit order fits (margin 2.0 with the six digits, 70.4 with *39730*). In 9454 group 11 is corrected by hand on the sheet from *08309* to *08301*.

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each text and the grade A/B hits counted. All nine pass both. 9419 and 9454, both signed by Starżewski on 12 October, have the same order.

| Text | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9416 | 7638905421 | 70.4 | 100.7 | 32 | 15 (0/2000) |
| 9419 | 6490215387 | 140.3 | 209.6 | 54 | 25 (0/2000) |
| 9421 | 7163809254 | 130.5 | 211.4 | 57 | 27 (0/2000) |
| 9423 | 7180395264 | 56.4 | 91.2 | 31 | 15 (0/2000) |
| 9424 | 3108795462 | 56.4 | 80.8 | 27 | 14 (0/2000) |
| 9425 | 5471632890 | 48.1 | 77.9 | 32 | 15 (0/2000) |
| 9447 | 5410628937 | 68.2 | 90.6 | 32 | 16 (0/2000) |
| 9448 | 5897612403 | 93.2 | 135.3 | 49 | 23 (0/2000) |
| 9454 | 6490215387 | 34.7 | 67.2 | 24 | 14 (0/2000) |

**Counting.** A unit is read if its key value is grade A or B (*Key*); if its value was published earlier and fits here (*Others*: key values of grade C accepted in earlier papers, and values of the author's companion papers of 28 December 2026 on other telegrams of this code, each named in `values.tsv`); or if it is new and at least two independent places support it (*New*). Conjectures and open units are not counted. Separators and quotation marks count as units but not as words. A word counts by its weakest unit.

| Text | Units | Key | Others | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9416 | 46 | 31 | 11 | 0 | **42** | **91.3** | 1 | 3 | 21/24 | 87.5 |
| 9419 | 80 | 54 | 12 | 6 | **72** | **90.0** | 1 | 7 | 41/49 | 83.7 |
| 9421 | 90 | 57 | 18 | 6 | **81** | **90.0** | 3 | 6 | 33/42 | 78.6 |
| 9423 | 42 | 31 | 6 | 1 | **38** | **90.5** | 1 | 3 | 25/29 | 86.2 |
| 9424 | 35 | 27 | 4 | 1 | **32** | **91.4** | 1 | 2 | 20/22 | 90.9 |
| 9425 | 43 | 32 | 6 | 3 | **41** | **95.3** | 0 | 2 | 27/29 | 93.1 |
| 9447 | 47 | 31 | 12 | 0 | **43** | **91.5** | 0 | 4 | 21/25 | 84.0 |
| 9448 | 65 | 49 | 8 | 4 | **61** | **93.8** | 0 | 4 | 35/39 | 89.7 |
| 9454 | 36 | 24 | 7 | 2 | **33** | **91.7** | 0 | 3 | 18/21 | 85.7 |
| All | 484 | 336 | 84 | 23 | **443** | **91.5** | 7 | 34 | 241/280 | 86.1 |

**New values** (evidence in `values.tsv`): *pościg* (5080), *Pińsk-* (7084), *prusk-* (3215), *-amy* (3363), *adres* (9882), *zagranicz-* (7642), *mili* (9937) and *og* (2954) in *Mili-t-pol-og-n(e)*, *wstrzymać* (7543), *wydaw-* (1719), *wjazd* (1343), *wstąpić* (8796), *piśm-* (7366), *mają* (6109), *ren* (1682), *benzyn-* (7052), and key values of grade C confirmed by further places: *jako* (0240), *październik* (1016), *form-* (8561), *nad* (8522). One correction to an earlier table: 1682 is *ren* (*z nad Ren-u*; *De-ren-ta-l*, Savinkov's aide, in two published texts), not *ł*. For *mili* and *og* the second place is the address itself: the sheets of November and December 1920 are headed "Militpologne".

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied.

**9421** (4 October, to eighteen posts).
Na wschód od Zwia<..>cze rozbiliśmy 44 [korpus] sowiecki, biorąc 1200 jeńców. Na <..> północnym pościg trwa. Zajęliśmy <..>inrec – <..>ck – Nieśwież – <..>ie, Orany. <..>tem adresowym wszystkich wojskowych placówek zagranicznych będzie od 20 października [„]Militpologn(e). Misja zakupów zatrzymuje <..> Milpolach. Zawiadomić tamtejsze władze.
*East of Zwia<..> we routed the Soviet 44th [corps?], taking 1,200 prisoners. On the northern <..> the pursuit goes on. We have taken <..>, <..>, Nieśwież, <..> and Orany. From 20 October the telegraphic address of all military posts abroad will be "Militpologne". The purchasing mission keeps <..> "Milpolach". Inform the authorities there.* (Same text as CypherSolver no. 6447.)

**9448** (1 October, to the Polish peace delegation in Riga).
Na froncie południowym osiągnęliśmy w pościgu linję Słucz(y). Akcja <..> Pińska na <..>inrec w toku. Na północy <..>amy nieprzyjaciela w kierunku na Nieśwież, Mir i Nowogródek. W rejonie od <..> do granicy pruskiej Litwini wycof(ują) się na linję Focha.
*On the southern front our pursuit has reached the line of the Słucz. The operation <..> Pińsk on <..> is in progress. In the north we are <..> the enemy towards Nieśwież, Mir and Nowogródek. In the area from <..> to the Prussian border the Lithuanians are falling back to the Foch line.*

**9419** (12 October, to Paris, Stockholm and Belgrade by Hughes, to Riga, Reval, Helsingfors and Constantinople by radio).
Poleca się niezwłocznie wstrzymać wydawanie wiz i zezwoleń na wjazd do Polski wojskowym rosyjskim i <..> Rosjanom, <..>ącym wstąpić jako ochot<..> do oddziałów ro(syjskich), jakie dotychczas formowały się w Polsce. Należ<..> to końcem wojny i <..> ich do Wrangla <..>. Proszę <..>centrować przy tym <..> dla akcji w ich [imieniu].
*You are instructed to stop at once issuing visas and permits to enter Poland to Russian soldiers and <..> Russians <wish>ing to join, as volunteers, the Russian units formed in Poland until now. This is to be <explained> by the end of the war, and they are to be <directed> to Wrangel. Please <con>centrate at the same time <..> for the campaign in their [name].*

**9425** (7 October, to Captain Morstin, Paris).
Belgijskie władze wojskowe mają wiadomość o wysłaniu wszystkich wojsk niemieckich z nad Renu na wschód. Sprawdzić tę <..> <..> w Paryżu. W razie potwierdzenia podać miejsce przeznaczenia tych wojsk.
*The Belgian military authorities have news that all German troops have been sent from the Rhine to the east. Check this <..> in Paris. If it is confirmed, report where these troops are going.*

**9424** (29 October, Matuszewski to Captain Morstin, Paris).
Treść tamt. depeszy nr <..>5/a z 26 października jest niezrozumiałą. Należy depeszę natychmiast powtórzyć i dokładnie podać sytuację sprawy gdańskiej <..>.
*The text of your telegram no. <..>5/a of 26 October cannot be understood. Repeat the telegram at once and report exactly how the Danzig question stands <..>.*

**9416** (2 October, to Vienna).
<..>icz zatrzymują parowozy i <..> wysyłane z <..> do Polski. Interwenjować pilnie w porozumieniu z poselstwem. Czekać z wysyłaniem dalszych, aż przewóz zupełnie pewny.
*<..>icz are holding back locomotives and <..> sent from <..> to Poland. Intervene urgently together with the legation. Wait before sending more until the transport is quite safe.*

**9423** (15 October, to Bucharest).
Na nr 2023 z 20.9. Suma<..> <..> tysięcy rubli s<..>owane przez Rumunów jest <..> państwa, wobec czego należy o zwrot ich interwenjować na piśmie. O rezultatach zawiadomić.
*To no. 2023 of 20 September: the sum of <..> thousand roubles <..> by the Romanians is <..> of the state, so their return is to be pressed for in writing. Report the results.*

**9447** (10 December, to Bern).
Dla delegacji w Genewie: Nad<..> Sahm wyjechał 8 grudnia do <..>wy, aby przeciwdziałać <..>czeniu nam mandatu. Starać się doprowadzić do ostatecznej <..>y przed jego przybyciem.
*For the delegation in Geneva: Ober<..> Sahm left on 8 December for <..> to work against the <..> of the mandate to us. Try to bring about a final <..> before he arrives.* Heinrich Sahm was President of the Senate of the Free City of Danzig; the League of Nations was then dealing with the question of a mandate in Danzig.

**9454** (12 October, Starżewski to the Polish peace delegation in Riga).
Benzyna i <..>ry dla delegacji są w Gdańsku. Mogą odejść <..> do Ryg(i) 16 października. Ze<..>ce, Pan Generał depeszować, czy wysyłać.
*Petrol and <lubrica>nts for the delegation are in Danzig. They can leave <..> for Riga on 16 October. <..>, General, wire whether to send them.*

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, parts 2 and 3: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later). The partial reading of no. 6447 is theirs.
* Values of the author's companion papers of 28 December 2026 on other telegrams of the code (markprizmic1-source/preprints; Zenodo, including 10.5281/zenodo.25730215), each named in `values.tsv`.

# Data

`telegrams.txt` (transcriptions with digit orders and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
