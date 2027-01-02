---
title: "„Utworzyła się Rada Obrony Państwa”: five Polish General Staff cipher telegrams of 26 June – 3 July 1920 in Kod St I, on the Bolshevik offensive, the arms of General Bredow's troops and the Council of State Defence (CAW-WBH I.301.8.640/4, pp. 47–76; CypherSolver 9395–9399)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA"
  - "ORCID 0009-0005-7729-3029 · markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 4"
lang: en
mainfont: DejaVu Serif
fontsize: 10pt
geometry: margin=2.2cm
---

## Abstract

**Change in version 4.** The note on priority is corrected. Version 3 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Changes in version 3.** Code unit 0438 is *Mohylów*, not *Kamieniec*: in 9396 the front ends at Mohylów on the Dniester.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:41 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9396 (28 December, 14:03 UTC). For 9395, 9397, 9398, 9399 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication for 9397, 9398, 9399. The source of each value used here is named in the values file.

Five cipher telegrams that the Polish General Staff sent between 26 June and 3 July 1920 are read here with the published key to the four-digit code *Kod St I*. The key is Craig Vander Galien's (CypherSolver, `targets/kodst1920/key.tsv`). The originals are in the Central Military Archive, Warsaw (CAW-WBH I.301.8.640/4, pp. 47–76), and are numbered 9395–9399 in the CypherSolver catalogue. Four are situation reports to Polish missions abroad (Sevastopol, Gdańsk and seventeen other posts): the Bolshevik attacks at Zwiahel and Mozyr, Budyonny's cavalry behind the Słucz line, the loss of Mozyr and Kalenkovichi, and a demand to deny Soviet claims about damage done in Kiev. One, to the military attaché in Bucharest, lists the arms and ammunition of General Bredow's troops for their transit through Romania. The last (3 July) reports the forming of the Council of State Defence (*Rada Obrony Państwa*) and its make-up. The digit order of every part was found by the frame fit of the CypherSolver code and passes its rule. Of 578 code units, 434 (75.1 %) are read with key values of grades A and B alone, 503 (87.0 %) with values of other workers, and 541 (93.6 %) with the values argued here. Each of the five telegrams is read to 88 % or more. This is **not a first decipherment**: the key is published, and the second half of 9396 is already published as CypherSolver 6476. This paper gives the full text of these telegrams as sent. The news in them was in part public at the time.

**Version 2** (29 December 2026) corrects one value. Unit 8444 is *dłu-*, not *bli-*: 9398 has "przy dłuższym", and speaks of a longer, not a nearer, passage. The counts of units read are unchanged. The evidence is in `values.tsv`.

## 1. Sources and method

**Documents.** Centralne Archiwum Wojskowe, Wojskowe Biuro Historyczne, I.301.8.640/4 (digitised copy), pp. 47–76. Each telegram is a sheet of four-digit groups, often with a typed copy or a Hughes tape. Where two copies exist they were compared group by group; the differences are noted in `transcriptions.txt`.

| No. | Telegram (dispatch) | Date 1920 | To | Pages | Units |
|---|---|---|---|---|---:|
| 9395 | 26274 = 26315/II | 26 June | Michalski (Sevastopol) and 17 posts | 48–50 | 84 |
| 9396 | 27326 = 27063/II | 30 June | Borowski (Gdańsk) and 17 posts | 57–60 | 133 |
| 9397 | 27344 = 27098/II | 1 July | Borowski and 17 posts | 63–65 | 101 |
| 9398 | 27347 = 27099/II | 2 July | military attaché, Bucharest | 67 | 125 |
| 9399 | 27375 = 27746/II | 3 July | Borowski and 17 posts | 74–76 | 135 |

**Code.** *Kod St I* is a four-digit code. Each sheet replaces the ten digits by a permutation of its own (here "order"), and one sheet may change order in mid-text at a group of four equal digits (1111, 0000, 3333, 2222). The short word before such a group is the key word that names the next order; no new indicator follows the change. Frame units were looked up in `key.tsv` (CypherSolver commit 2e0870d). The order of each part was found by `fit.search` from the same folder. The rule for a pass is at least 8 groups, a margin of at least 12 over the next order and at least 15 over the best of five shuffled texts.

| Part | Groups | Order | Margin | Above shuffled |
|---|---:|---|---:|---:|
| 9395 | 84 | 6054273918 | 152.4 | 218 |
| 9396 a / b (after 1111) | 57 / 79 | 5680491732 / 1359674280 | 78.5 / 136.6 | 133 / 205 |
| 9397 a / b (after 0000) | 42 / 63 | 9370185426 / 6487203159 | 48.3 / 77.4 | 82 / 146 |
| 9398 a / b (after 3333) | 61 / 68 | 0268439571 / 2069735148 | 90.3 / 97.2 | 163 / 162 |
| 9399 a / b (after 2222) | 102 / 38 | 0689413752 / 1374906582 | 169.7 / 47.0 | 273 / 63 |

**Counting.** Shares are of code units of the text. The indicator, the key-change groups and the key words before them are left out. A unit counts as read if its value fits the place. Three levels are given: key grades A/B alone; with values of other workers on these telegrams (the author's other *Kod St I* working notes, and key grade-C values that fit every use; all listed in `values.tsv` with their source); and with the values of this paper. This paper's values are graded **A** (two or more independent places), **B** (one other place, or the sense fixed by a clear copy, a printed communiqué or a known fact), **S** (one place, but the split is forced by the word) and **C** (conjecture, not counted). This paper proposes 53 values: 37 counted (A 13, B 13, S 11) and 16 conjectures. All are listed with their places in `values.tsv`.

## 2. Results

| No. | Units | Key A/B | + other workers | + this paper | Conjectures | Open |
|---|---:|---:|---:|---:|---:|---:|
| 9395 | 84 | 85.7 % | 94.0 % | **97.6 %** | 2 | 0 |
| 9396 | 133 | 77.4 % | 91.0 % | **98.5 %** | 2 | 0 |
| 9397 | 101 | 77.2 % | 89.1 % | **91.1 %** | 6 | 3 |
| 9398 | 125 | 68.8 % | 84.0 % | **88.0 %** | 1 | 14 |
| 9399 | 135 | 70.4 % | 80.0 % | **93.3 %** | 8 | 1 |
| **All** | **578** | **75.1 %** | **87.0 %** | **93.6 %** | 19 | 18 |

The first half of 9396, the part not published before, has 54 units and is read to 98.1 %. Under the real digit orders 434 units have key values of grade A or B; under 2000 random orders per part the best is 110, and none comes near.

The values that carry most weight are *wczoraj* (0698), *przegr-* (7748), *uważ-* (7218), *wchodz-* (3964), *odezw-* (9154), *społeczeństw* (6307), *mobilizac* (3114) and *uderzeni* (5530). The last four are fixed by the clear copies 28777/II and 28358/II of two other telegrams, held by the Piłsudski Institute of America (file 701-003-002-013). *Latyczów* (5968) and *Szepietówka* (1782) follow from the communiqué of 30 June. The figure 2308 = 5 (from the author's batch-6 notes) gives 9398 the reference "nr Ew/5 27307/II", which is the Bucharest telegram of 28 June (CypherSolver 9382).

## 3. Texts

Polish as read, in the spelling of 1920; [..] = not read; [x?] = conjecture; ‖ = key change. English below each.

**9395** (26 June; p. 48 is a short copy, p. 50 the Sevastopol copy with the last sentence; signed Kuliński).

Lokalne ataki bolszewików na Podolu odparto. Nieprzyjaciel [uporczywie] atakuje nasze pozycje w rejonie Zwiahla i Mozyrza. Wszystkie dotychczasowe ataki odparto, dalsze walki w toku. Od Szacilek wzdłuż Berezyny i na Aucie spokój. O ile Wrangel uważa za [wskazane?] wysłanie poczty z wiadomościami [samolotem?] dla Naczdow do Płoskirowa, to zgoda.

*Local Bolshevik attacks in Podolia beaten off. The enemy is attacking our positions [hard] near Zwiahel and Mozyr. All attacks so far beaten off; fighting goes on. From Szacilki along the Berezina and on the Auta, quiet. If Wrangel thinks it [advisable] to send mail with news [by aeroplane?] for the Supreme Command to Płoskirów, agreed.*

**9396** (30 June; key word before the change: *carmen*).

Pod naporem bolszewików wojska nasze, które [uporczywie] broni[ły] linji rzeki Słuczy, zostały atakowane przez konną armję Budiennego, która w [tyłu?] frontu naszego w rejonie Zwiahla dąży do opanowania Równego. ‖ Nadto ataki nieprzyjaciela na Polesiu zmuszają nas do opuszczenia Mozyrza i Kalenkowicz. Na północy bolszewicy podciągają nowe siły i [..]ują się do decydującego uderzenia na Mołodeczno i Mińsk. Zacięte walki na linji od Berezyny przez Mozyrz – Uborć – Równo – Szepietówka, Ostropol, Latyczów – Mohylów trwają.

*Under Bolshevik pressure our troops [stubbornly] holding the line of the Słucz were attacked by Budyonny's cavalry army, which, [behind?] our front near Zwiahel, is making for Równe. ‖ Moreover enemy attacks in Polesie force us to give up Mozyr and Kalenkovichi. In the north the Bolsheviks bring up fresh forces and [prepare] for a decisive blow at Mołodeczno and Minsk. Fierce fighting goes on along the line from the Berezina by Mozyr – Uborć – Równe – Szepetówka, Ostropol, Latyczów – Mohylów.*

**9397** (1 July).

Od wczoraj naogół na froncie [sytuacja] nie uległa zmianie. W rejonie Zwiahla zarządzona została lokalna kontrakcja celem nawiązania [..]onych [..]. ‖ Na północ od [Prypeci?] oddziały nasze, w [stałym?] kontakcie z nieprzyjacielem, cofają się na linję P[tycz?] – [Prypeć?]. Należy energicznie dementować [oszczerstwa?] bolszewickie o zniszczeniach dokonanych przez nas w Kijowie; zostały [..] [tylko?] mosty na Dnieprze.

*Since yesterday no change on the front on the whole. Near Zwiahel a local counter-attack was ordered to restore [..]. North of the [Pripet?] our troops, in [close?] contact with the enemy, are falling back to the line P[tycz?] – [Pripet?]. Bolshevik [slanders] about destruction done by us in Kiev must be firmly denied; only the bridges over the Dnieper were [..].*

**9398** (2 July, to Bucharest; single copy; the typed number 27347 is corrected to 27099).

W uzupełnieniu tutejszej nr Ew/5 27307/II. Transport broni Bredowa wyniesie: karabinów 4450, [..]ów [..], kulomiotów 2[..], karabin. [..]ych 9, szabel 615, dział z [..] [..] 13. ‖ Naboi [..]1625[00], do karabinów maszynowych [..] [..] – do dział 4[..]. Po [..] [..]e część i [..]skie. Oddziały B[redowa] na przejazd przez Rumunję otrzymują 3-go racje dzienne amunicji. Przy dłuższym [..]niu przejazdu [..] na miejscu konieczne. Kroki poczynić.

*Further to our no. Ew/5 27307/II. The arms of Bredow's transport will come to: rifles 4450, [..] [..], machine guns 2[..], [..] rifles 9, sabres 615, guns with [..] 13. ‖ Cartridges [..]1625[00], for machine guns [..], for guns 4[..]. [..]. Bredow's units get daily rations of ammunition on the 3rd for the crossing of Romania. In case of a longer [..] of the crossing, [..] on the spot is needed. Take steps.*

**9399** (3 July; key word before the change: *perfidia*).

Na froncie bez szczególnych zmian. Na Podolu wszystkie ataki bolszewików odparto. Na reszcie frontu nieprzyjaciel przegrupowuje się celem dalszej ofensywy. W kraju pod przewodnictwem Naczelnego Wodza utworzyła się Rada Obrony Państwa. W skład jej wchodzą: Marszałek Sejmu, Premjer, 3 przedstawiciele rządu, 3 [przedstawicieli?] wojskowości i 10 posłów [wybranych?] przez [kluby sejmowe?]. ‖ Rada posiada władzę [zupełną?] w sprawach wojny i pokoju. [Ogłoszona?] zostanie odezwa nawołująca do mobilizacji sił społeczeństwa w walce z [..].

*No particular change on the front. In Podolia all Bolshevik attacks beaten off. On the rest of the front the enemy is regrouping for a further offensive. At home a Council of State Defence has been formed under the Commander-in-Chief. Its members: the Speaker of the Sejm, the Prime Minister, 3 members of the government, 3 [representatives?] of the army and 10 deputies [chosen?] by the [Sejm clubs?]. ‖ The Council has [full?] power in matters of war and peace. An appeal will be [issued] calling on the nation to mobilise its forces in the struggle against [..].*

## 4. Notes

The make-up in 9399 is that of the law of 1 July 1920 on the Council of State Defence (*Dziennik Ustaw* 1920, no. 53, item 327, art. 2), which names the Chief of State as chairman, the Speaker, ten deputies named by the Sejm, the Prime Minister, three members of the government and three representatives of the army. The telegram names the chairman as Commander-in-Chief (Piłsudski held both offices) and, if the conjectures are right, has the deputies chosen by the Sejm clubs. 9398 adds to the earlier telegram on the passage of General Bredow's group from Romania (9382). Its figures are the least secure part of this paper: fourteen units, mostly figures, are open.

## 5. Prior work and claim

- **CypherSolver** (github.com/dbourdeau/cyphersolver, commit 2e0870d, 28 Dec 2026): the second half of 9396 is the same text as catalogue 6476 (dispatch 31164, 23 July 1920: "Powtarza się depeszę nr 27326 od zmiennika"), published there with holes. The values here fill those holes (*nadto, zmuszają, decydującego uderzenia, Szepietówka, Ostropol, Latyczów*). The first half of 9396 and the other four telegrams are not in the repository as texts. Closed pull request #3300 reads fourteen other telegrams of the same volume (catalogue 7007–7167); none of them is one of these five.
- **Zenodo**, the **AI Decipherment Register** (ai.hcportal.eu) and the Piłsudski Institute catalogue: nothing on these telegrams (28 Dec 2026).
- **Print.** M. Pomarański, *Pierwsza wojna polska* (Warsaw, 1920) prints the daily communiqués. The copy used (Jagiellonian Digital Library 367791) lacks 24–30 June, so 9395 and 9396 could not be compared. 9397 and 9399 do not repeat the communiqués of 1–3 July, though 9399 shares the regrouping phrase of 2 July. *Dokumenty i materiały do historii stosunków polsko-radzieckich* II–III and *Bitwa warszawska … Dokumenty operacyjne* were **not** searched.
- **Claim.** The key and method are Craig Vander Galien's; this paper adds transcriptions, the digit orders, 37 counted values and the texts. It gives the full text of these five telegrams as sent. It claims no first decipherment and no priority for the news, much of which was public.

## Data

`transcriptions.txt` (all groups as on the sheets), `values.tsv` (every value used beyond `key.tsv` A/B, with source, grade and places), `check.py` (recounts the fits and the shares from a CypherSolver clone; `python check.py /path/to/cyphersolver`) and `check_output.txt`. Archive images are not reproduced.

## Acknowledgements and references

Craig Vander Galien, *Kod St I* key and fit (CypherSolver PR #1926, `targets/kodst1920/`). Dan Bourdeau and contributors, CypherSolver catalogue. Centralne Archiwum Wojskowe, Warsaw. Piłsudski Institute of America, file 701-003-002-013. *Ustawa z dnia 1 lipca 1920 r. o utworzeniu Rady Obrony Państwa*, Dz.U. 1920 nr 53 poz. 327. M. Pomarański, *Pierwsza wojna polska* (Warsaw, 1920).
