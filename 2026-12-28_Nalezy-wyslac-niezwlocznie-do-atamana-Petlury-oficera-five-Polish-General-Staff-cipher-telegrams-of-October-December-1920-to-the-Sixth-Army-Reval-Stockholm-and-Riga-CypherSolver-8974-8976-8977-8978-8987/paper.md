---
title: "„Należy wysłać niezwłocznie do atamana Petlury oficera”: five Polish General Staff cipher telegrams of October–December 1920 to the Sixth Army, Reval, Stockholm and Riga, read with a known key (CAW-WBH I.301.8.640, part 2; old CypherSolver catalogue 8974, 8976, 8977, 8978, 8987)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 4"
---

# Summary

Five outgoing cipher telegrams of the Polish General Staff, sent between 24 October and 28 December 1920 and signed by General Kuliński, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 2). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with the published table, with values from the author's earlier papers and with ten new values, they give:

* **To the Sixth Army, for Colonel Bołdeskuł at Berdyczów (8974, 24 October).** An officer is to be sent without delay to Ataman Petliura to put to him the effects of a temporary truce and to urge immediate action of the Ukrainian troops on the southern sector. A lasting ceasefire on the Ukrainian army's front "nie ma racji": a longer ceasefire would give no chance to organise, in such a strip of territory, an army able ever to stand against the Bolsheviks, who, using the time, could bring large forces to the Ukrainian front. According to Bołdeskuł's report, the Bolshevik commission in Berdyczów denies that a ceasefire with Petliura has been reached.
* **To Reval, on Savinkov's Russian units.** A quoted message, signed Abłamowicz: the Russian Political Committee takes over <..>, has presented a plan and seeks material means; the Supreme Command's position is to act energetically without committing itself; expenses so far and for the coming days will be covered; the money is to be brought along (8978, 24 October). A dispatch signed by Savinkov asking De<..>al to come to Warsaw at once is to be passed on (8976, 3 December).
* **To Stockholm (8977, 28 December).** An officer, Jan <..>ski, is placed at the disposal of the attaché in Reval.
* **To Riga (8987, 17 December).** The questions of the ships and of the experts' positions are being settled; <..>'s presence at the conference is still needed.

Of 377 code units, 287 (76.1%) have a value of grade A or B in the published key. With values published earlier 337 (89.4%) are read, and with the new values 348 (92.3%); 29 are open. Every telegram is read to 90.0% or more of its units. By whole words 151 of 179 (84.4%) are read, and only 8976 reaches 90% by words; the open units fall mostly on names and rare words.

**Version 2** corrected unit 8444 to *dłu-*, not *bli-*: "na czas dłuższy", a longer ceasefire, not one "for the near term", would give no chance to organise an army (8974). **Version 3** reads the name that signs the quoted message in 8978: *ab-łam-owi-cz*, Abłamowicz. He is Konstanty Abłamowicz, deputy military delegate at the Reval legation from 1920 (zolnierze-niepodleglosci.pl, no. 180905). It also reads *Berdyczów* and *przedstawił* in 8974 and *polityczny* in 8978.

**Change in version 4.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`), his readings of the following went online on 28 December 2026 at 14:03 UTC, before they appeared here; **the first published readings are therefore his**: 8974: /m/1494; 8976: /m/1482; 8977: /m/1489; 8978: /m/1495; 8987: /m/1471. The source of each value used here is named in the values file.

**Status.** These are not first decipherments of the code. As far as checked (CypherSolver files, issues and pull requests to commit f507c0c2; GitHub-wide code search for the opening groups; Zenodo; the AI Decipherment Register; the Piłsudski Institute of America's online fonds 701 by name and subject, including the 63 scans of file 701/3/2, telegrams from Riga of October–December 1920; 28 December 2026), no reading of these telegrams was found. CypherSolver lists the sheets with their first groups (`research/hunt_2026-12-22/wbh_b/held.json`; `research/sweep_2026-12-12_warsawoct`). The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II (1961) and III (1964), and the published documents of the Riga peace talks have **not** been searched, so no priority is claimed.

# The documents

| Cat. | Dispatch | Date | To | PDF p. | Groups | Units |
|---|---|---|---|---:|---|---:|
| 8974 | 48460 (Sz. 49137/II) | 24 Oct | 6th Army command, for Col. Bołdeskuł, Berdyczów | 110 | four-figure | 175 |
| 8976 | 55036 | 3 Dec | Militpologne, Reval | 82 | five-figure | 30 |
| 8977 | 57063 (Sz. 58971/II) | 28 Dec | Militpologne, Stockholm | 99 | five-figure | 22 |
| 8978 | 48381 | 24 Oct | Militpologne, Reval | 112 | five-figure | 110 |
| 8987 | 57410 (Sz. 57082/II) | 17 Dec | Polmission Matuszewski, Riga | 68 | five-figure | 40 |

The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. Each sheet was read from contrast-enhanced crops of the WBH scan and checked group by group against an independent machine reading. For 8974 the archive keeps two forms under one dispatch number: PDF 110 is in Kod St I with four-figure groups and is read here; PDF 109 is in five-figure groups that do not fit Kod St I at any offset and are left aside (this sheet and six other telegrams of 640/2, to Colonels Rybak, Bołdeskuł and Hempel, Lieutenant Dukiet and the Armistice Commission, look like another code read in three-figure units; that is the subject of further work).

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). Five-figure sheets are first turned into four-figure units by dropping the indicator and cutting the digit stream into fours (target `kodst1920b`). For every text all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is at least 8 units, a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each text and the grade A/B hits counted.

| Text | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 8974 | 8956372041 | 306.0 | 506.4 | 134 | 63 (0/2000) |
| 8976 | 6753918402 | 40.5 | 54.1 | 25 | 14 (0/2000) |
| 8977 | 2819350476 | 20.0 | 27.6 | 14 | 11 (0/2000) |
| 8978 | 3156287409 | 197.4 | 308.5 | 83 | 33 (0/2000) |
| 8987 | 2675089431 | 73.5 | 93.4 | 32 | 14 (0/2000) |

**Counting.** A unit is read if its key value is grade A or B (*Key*); if its value was published earlier and fits here (*Others*: values of the author's companion papers of 28 December 2026 on other telegrams of this code, each named in `values.tsv`); or if it is new and at least two independent places support it (*New*). Conjectures and open units are not counted. Separators count as units but not as words. A word counts by its weakest unit.

| Text | Units | Key | Others | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8974 | 175 | 133 | 20 | 7 | **160** | **91.4** | 0 | 15 | 76/90 | 84.4 |
| 8976 | 30 | 25 | 4 | 0 | **29** | **96.7** | 0 | 1 | 13/14 | 92.9 |
| 8977 | 22 | 14 | 5 | 1 | **20** | **90.9** | 0 | 2 | 9/11 | 81.8 |
| 8978 | 110 | 83 | 17 | 3 | **103** | **93.6** | 0 | 7 | 39/46 | 84.8 |
| 8987 | 40 | 32 | 4 | 0 | **36** | **90.0** | 0 | 4 | 14/18 | 77.8 |
| All | 377 | 287 | 50 | 11 | **348** | **92.3** | 0 | 29 | 151/179 | 84.4 |

**New values.** *wykorzy-* (3022, in *wykorzystując*), *dłu-* (8444, in *dłuższy*), and three key values of grade C confirmed by further places: *lu* (0067 and 7599, in *Petlury*, *Rewlu*) and *sku* (9541, in *skutki*). New in version 3: *ab* (5012) and *łam* (1453), both in the name Abłamowicz here and in other telegrams to Reval (9434, 6268); *-ił* (3003); *Berdyczów* (6372); *polityczn-* (7384). Their evidence is in `values.tsv`.

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied. Spelling as in the code (*Rumunja*, *armji*).

**8974** (24 October, to the Sixth Army command, for Colonel Bołdeskuł at Berdyczów).
Należy wysłać niezwłocznie do atamana Petlury oficera, który <..>mu przedstawił <..> skutki chwilowego rozejmu i <..>łgo do natychmiastowej akcji wojsk ukraińskich na południowym odcinku frontu. <..> trwałe zawieszenie broni na froncie armji ukraińskiej nie ma racji <..>tu. Zawieszenie broni na czas dłuższy nie da możności w tak<..>m pasie terytorjalnym zorganizowania armji, która by kiedykolwiek mogła przeciwstawić się armji bolszewickiej. <..> bolszewicy, wykorzystując czas, mogą ściągnąć na <..> frontu ukraińskiego znaczne siły. <..>a się <..>. Według raportu pułkownika Boł<..> komisja bolszewicka w Berdyczowie zaprzecza, jakoby ich <..>e osiąg<..> zawieszenie broni z Petlurą.
*An officer is to be sent without delay to Ataman Petliura to put to him <..> the effects of a temporary truce and <..> to immediate action of the Ukrainian troops on the southern sector of the front. <..> a lasting ceasefire on the front of the Ukrainian army makes no sense. A ceasefire for a longer time gives no chance, in such a strip of territory, to organise an army that could ever stand against the Bolshevik army. <..> the Bolsheviks, using the time, can bring large forces to <..> the Ukrainian front. According to Colonel Bołdeskuł's report, the Bolshevik commission in Berdyczów denies that they have reached a ceasefire with Petliura.* The name *Bołdeskuł* is spelt *bo-ł-<..>-<..>* in the code and supplied from the address; the Polish–Soviet armistice of 12 October 1920 came into force on 18 October, and Petliura's army fought on alone until 21 November.

**8976** (3 December, to Reval).
Zakomunikować De<..>alowi następującą depeszę podpisaną przez Sawinkowa: Proszę o natychmiastowy przyjazd do Warszawy.
*Pass to De<..>al the following dispatch signed by Savinkov: "Please come to Warsaw at once."*

**8977** (28 December, to Stockholm).
Na nr 255/t <..>szy <..>ski Jan(a) do dyspozycji attaché w Rewlu.
*To no. 255/t: <..> Jan <..>ski <..> at the disposal of the attaché in Reval.*

**8978** (24 October, to Reval).
„<..>nic tworzących się <..>ą obejmuje Rosyjski Komitet Polityczny, akcje p<..>tując przedstawiony plan i czyni <..> starania o zapewnienie środków materjalnych. Abłamowicz. Wyniki starań zostaną zakomunikowane. Stanowisko Naczdow: <..>e, <..> energicznie, bez angażowania się w <..>kach. Rozchody dotychczasowe i dni najbliższych będą pokryte. Pieniądze przy<..>ę ze sobą.” Rano.
*"The <..> of the [units] being formed <..> are taken over by the Russian Political Committee, which, [suppor]ting the actions, has presented a plan and is seeking material means. Abłamowicz. The results of these efforts will be reported. The Supreme Command's position: <..>, energetically, without committing itself in <..>. The expenses so far and for the coming days will be covered. I will bring the money with me." Morning.* The Russian (Political) Committee in Warsaw was Boris Savinkov's; its units were then forming in Poland.

**8987** (17 December, to Riga).
Na nr 6. Sprawę statków, stanowiska eks<..>tów i d<..>jet stan<..>a <..>twia się, obecność <..> na konferencji jeszcze konieczna.
*To no. 6: the question of the ships, the positions of the experts and the <..> budget(?) <..> are being settled; the presence of <..> at the conference is still necessary.* The units *d-je-t* most likely stand for *budżet*; it is counted as read, the open unit before *-twia* as not.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 2: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values of the author's companion papers of 28 December 2026 (markprizmic1-source/preprints, folders named by old catalogue number, and Zenodo 10.5281/zenodo.25730215), each named in `values.tsv`.
* Piłsudski Institute of America, fonds 701, file 701/3/2 (telegrams from Riga, October–December 1920), checked for clear copies; none of these five telegrams is there.

# Data

`telegrams.txt` (transcriptions with digit orders and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
