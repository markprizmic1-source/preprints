---
title: "„By natychmiast energicznie kontruderzyć”: eleven Polish General Staff cipher telegrams of 25 August – 28 September 1920, from the Battle of Warsaw to the Niemen, read with a known key (CAW-WBH I.301.8.640, parts 6 and 7; old CypherSolver catalogue 9317, 9318, 9319, 9321, 9322, 9350, 9351, 9354, 9355, 9356, 9357)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Eleven outgoing cipher telegrams of the Polish General Staff, sent between 25 August and 28 September 1920, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, parts 6 and 7). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). After 23 August 1920 the code was sent in five-figure groups; the units are recovered by dropping the indicator and cutting the stream into fours (target `kodst1920b`). Read with the published table, with values from earlier papers and with a few new values, the telegrams give:

* **To Marshal Foch, through Captain Morstin in Paris (9321, 22 September).** Two divisions with a cavalry group are marching through Polesie and two more are going by rail through Lwów to the northern front, "where we already dispose of 12 strong divisions"; the Poles are waiting in a favourable grouping for the Bolshevik forces to gather, "so as to counter-attack energetically at once". It was sent on the eve of the Niemen battle. Halfway through, after the repeated group 88888 and the key word *remulus*, the sheet changes to another digit order. Six days later (9322, 28 September) Morstin is told that the Bolsheviks, attacked on the Niemen, are in full retreat, and that the Poles aim for the line Lida – Grodno – Baranowicze. He is also to say at the Quai d'Orsay and to the Marshal that Warsaw wants General Henrys, head of the French military mission, kept in Warsaw a while longer: his recall now would be most undesirable for "this joint work of ours". This sheet too changes key, after 55555 and the key word *nebula*.
* **To Morstin, "extrême urgence" (9350, 4 September).** The Marshal and the Foreign Ministry are to be told at once that the Lithuanians attacked a Polish cavalry detachment at Sejny the day before and moved together with the Bolsheviks; ten battalions are coming from Grodno, from Sejny and through Suwałki towards Augustów. Warsaw lodges an energetic protest and states that the Lithuanians are fighting on the Bolshevik side.
* **War reports to the attachés (circulars through General Borowski in Gdańsk).** The Allied political-military mission leaves Warsaw, judging the situation secure; Hrubieszów, briefly lost, is retaken; 10,000 prisoners and 40 guns are taken; the operation against Osowiec is going well (9354, 25 August). Latvia agrees to the conference in Riga, and Dąbski returns to Warsaw with part of the delegation (9356, 31 August). Near Zamość, Budyonny's army is in retreat (9357, 2 September). At Sejny the Lithuanians drive the Polish cavalry out of the town (9351, 4 September). Kowel is taken with 3,000 prisoners and three aircraft, and in the Suwałki region the Lithuanians attack and take Sejny (9318, 15 September). The Dniester is crossed, the cavalry takes Łuck, the Stochód line is reached and Bałachowicz takes a thousand prisoners (9319, 16 September).
* **Two short orders.** One machine gun is to be sent at once by special officer to Colonel Kochański in Gdańsk, needed by the morning of 1 September (9355, 30 August, repeated 6 September). To Bucharest: the Supreme Command's press bureau never sent a Lieutenant Czewuski(?) and does not know him (9317, 28 September).

Of 959 code units, 680 (70.9%) have a value of grade A or B in the published key. With values published earlier, 875 (91.2%) are read, and with the new values 887 (92.5%); six are conjectures and 66 are open. Every telegram is read to 90.9% or more of its units. By whole words, 436 of 505 (86.3%) are read; only 9317 and 9355 reach 90% by words (the others: 82.0-88.9%).

**Change in version 3.** The note on priority is corrected. Version 2 said that George Lasry's lists do not date some of his readings; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Changes in version 2.** Code unit 0218 is a sign, "drop the last letter of the entry before it" (shown in 10.5281/zenodo.25752907), not *przekracza*. In 9322 it follows *wyszkolenie* and gives *wyszkoleni-a*. It is still not counted, so the counts do not change. The readings by George Lasry are credited.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 23:58 UTC. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of these telegrams. By the dates in his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`), his readings of the following were published earlier: 9319 (28 December, no time given); 9356, 9357 (28 December, 14:03 UTC). The first published readings of these are therefore his. His lists date his reading of the following later than this paper: 9351 (29 December, 02:04 UTC). For 9318, 9321, 9350, 9354, 9355 they date the web page, 27 December, but not the reading. They count the page date as the first publication for 9321, 9354. For 9317, 9322 they give no date. Which reading of 9317, 9318, 9321, 9322, 9350, 9354, 9355 came first is not known.

**Status.** These are not first decipherments of the code. As far as checked, no reading of these telegrams was found. The check covered CypherSolver's files, issues and pull requests to commit 3c84d992; a GitHub-wide code search for the opening groups; the clones of D. Oranchak, cipher-lab, KubaFracek, OrjanLax345 and y22t19053; Zenodo; the AI Decipherment Register; and web searches, on 28 December 2026. CypherSolver lists the sheets as held, with their groups but no reading (`research/hunt_2026-12-22/wbh_b/held.json`; `research/sweep_2026-12-12_stafflate` and `_warsawcopies`). The war reports cover the same events as the General Staff's daily press communiqués of those days, which were printed in the newspapers and in the 1920 collection of communiqués; the communiqués were not compared word by word. The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III (1964), and *Bitwa warszawska. Dokumenty operacyjne* (1995-96) have **not** been searched, so no priority is claimed.

# The documents

| Cat. | Dispatch | Office no. | Date | To | Part, PDF p. | Units |
|---|---|---|---|---|---:|---:|
| 9354 | 38371 | (docket 38565/38567) | 25 Aug | circular (Gdańsk, Gen. Borowski) | 6, 77-78 | 128 |
| 9355 | 264/A.D. | 38936/II | 30 Aug, repeated 6 Sep | Gdańsk, for Col. Kochański | 6, 99-100 | 36 |
| 9356 | 39082 | 38948/II | 31 Aug | circular (Gdańsk, Gen. Borowski) | 6, 104-105 | 77 |
| 9357 | 39097 | 38956/II | 2 Sep | circular | 6, 109 | 72 |
| 9350 | 269/A0 | 38989/II | 4 Sep | Capt. Morstin, Paris | 6, 120 | 95 |
| 9351 | 39690 | 38991/II | 4 Sep | circular (Gdańsk, Gen. Borowski) | 6, 121-122 | 70 |
| 9318 | 41282 | 41749/II | 15 Sep | circular | 7, 29-30 | 102 |
| 9319 | 42972 | 41776/II | 16 Sep | circular (Gdańsk, Gen. Borowski) | 7, 40-41 | 75 |
| 9321 | 43279 | 43034/II | 22 Sep | Capt. Morstin, Paris | 7, 62 | 114 |
| 9317 | 43085 | 44437/II | 28 Sep | military attaché, Bucharest | 7, 104 | 47 |
| 9322 | 44105 | 44440/II | 28 Sep | Capt. Morstin, Paris | 7, 109 | 143 |

The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. Where two pages are given, the second is a copy (*Kopja*) or, for 9355, the sheet of the repetition. The copies have the same groups, and they were compared. Each sheet was read from contrast-enhanced crops of the WBH scan and checked against an independent machine reading. On two sheets one digit is blotted on both copies: in 9351 group 46 (2?628) and in 9356 group 6 (0?665). Only one digit gives sense in each (0 and 8, "cofa się z miasta", "zgodziła się"), so those digits are used. In 9357 a first group, 26..8, is struck out on the sheet, and two groups are typed without a space (5044426728).

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). For every text, and for each part of a text sent under a key change, all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each part and the grade A/B hits counted. Every part passes the rule, and no random order comes near the real one.

| Text | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9317 | 1705983246 | 72.9 | 105.5 | 37 | 15 (0/2000) |
| 9318 | 0813946527 | 133.6 | 235.8 | 70 | 35 (0/2000) |
| 9319 | 8362491750 | 98.8 | 127.3 | 51 | 31 (0/2000) |
| 9321, groups 1-41 | 5943106872 | 60.4 | 110.1 | 40 | 16 (0/2000) |
| 9321, groups 43-end | 3192584067 | 105.5 | 132.6 | 48 | 18 (0/2000) |
| 9322, groups 1-60 | 7634258910 | 107.0 | 176.8 | 52 | 20 (0/2000) |
| 9322, groups 62-end | 2416370859 | 97.0 | 141.6 | 49 | 21 (0/2000) |
| 9350 | 7289053416 | 157.7 | 214.6 | 60 | 25 (0/2000) |
| 9351 | 7163809254 | 131.7 | 182.2 | 52 | 21 (0/2000) |
| 9354 | 5436729180 | 227.8 | 347.6 | 89 | 34 (0/2000) |
| 9355 | 3590761248 | 39.8 | 56.3 | 27 | 13 (0/2000) |
| 9356 | 5139206748 | 149.6 | 211.8 | 59 | 33 (0/2000) |
| 9357 | 3046178529 | 126.5 | 182.7 | 52 | 20 (0/2000) |

Some of these orders recur on other sheets of the code: 9317's order is that of 9286 (December), 9351's is that of 9437 (November), 9356's is that of 8992 (December), and the second order of 9321 is that of 9326 (16 August); 9350 and 9353 (4 September, not read here) share an order. In 9321 group 42 (88888), and in 9322 group 61 (55555), separates the two parts and is not a code unit. The units after it start again at the next group, with no new indicator. The last word before it is the key word, *r-em-ul-us* and *ne-bu-la*, as the code's other key changes are announced by a Latin word.

**Counting.** A unit is read if its key value is grade A or B (*Key*). It is also read if its value was published earlier and fits here (*Published*): these are key values of grade C accepted in earlier papers and values of the author's companion papers of 28 December 2026 on other telegrams of this code, each named in `values.tsv`. Last, it is read if it is new and at least two independent places support it (*New*). Conjectures and open units are not counted. Separators count as units but not as words. A word counts by its weakest unit.

| Text | Units | Key | Published | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9317 | 47 | 37 | 8 | 0 | **45** | **95.7** | 0 | 2 | 24/26 | 92.3 |
| 9318 | 102 | 70 | 21 | 2 | **93** | **91.2** | 2 | 7 | 41/50 | 82.0 |
| 9319 | 75 | 51 | 19 | 1 | **71** | **94.7** | 0 | 4 | 32/36 | 88.9 |
| 9321 | 114 | 87 | 17 | 1 | **105** | **92.1** | 0 | 9 | 55/64 | 85.9 |
| 9322 | 143 | 101 | 29 | 0 | **130** | **90.9** | 2 | 11 | 61/72 | 84.7 |
| 9350 | 95 | 60 | 25 | 2 | **87** | **91.6** | 1 | 7 | 54/61 | 88.5 |
| 9351 | 70 | 51 | 14 | 0 | **65** | **92.9** | 0 | 5 | 28/33 | 84.8 |
| 9354 | 128 | 87 | 29 | 3 | **119** | **93.0** | 1 | 8 | 55/64 | 85.9 |
| 9355 | 36 | 27 | 7 | 0 | **34** | **94.4** | 0 | 2 | 21/23 | 91.3 |
| 9356 | 77 | 58 | 11 | 2 | **71** | **92.2** | 0 | 6 | 36/42 | 85.7 |
| 9357 | 72 | 51 | 15 | 1 | **67** | **93.1** | 0 | 5 | 29/34 | 85.3 |
| All | 959 | 680 | 195 | 12 | **887** | **92.5** | 6 | 66 | 436/505 | 86.3 |

**New values.** These are *ofensyw-* (4726), *-wiec* (1849, in Osowiec), *Zamośc-* (9049), *3000* (7190), *bataljon* (7575), *zgromadz-* (9777), *Rad-* (8771, in Radzanów) and *ś* (8851), and the key value *ły* (4468, grade C) is confirmed by further places. Their evidence is in `values.tsv`. Several place names here (Sejny 6879, Suwałki 6422, Augustów 9865, Hrubieszów 8721, Lwów 8191, Grodno 5317) were published the same day in the author's companion paper on fourteen telegrams of 7-25 September 1920 ("Litwini przekraczają ją zbrojnie"); they are counted here as published and named in `values.tsv`. That paper also corrects unit 6422 from *zupełn-* to *Suwałk-/suw-*; it gives "Suwalszczyźnie" in 9318 here, which agrees. One unit of 9322 (0218) is the sign that drops the last letter of the entry before it; it is not counted.

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied.

**9354** (25 August, circular).
W rejonie Ra<..>a i Radzanowa <..> rozbitków bolszewickich. Zajęliśmy <..>, Ostrołękę, <..>. W walkach pod <..> wzięliśmy 10 tysięcy jeńców, 40 dział, <..> kulomiotów. Akcja na Osowiec rozwija się pomyślnie. Hrubieszów, przejściowo zajęty przez bolszewików, został odzyskany z powrotem. Pod Zabłudowem w <..>l(i) <..> jeńców. Na południowym odcinku pomyślne walki lokalne. Koalicyjna misja polityczno-wojskowa, uważając sytuację za zupełnie utrzym[an]ą, opuszcza dzisiaj Warszawę.
*In the area of Ra<..> [Raciąż?] and Radzanów, <..> Bolshevik stragglers. We took <..>, Ostrołęka, <..>. In the fighting at <..> we took 10,000 prisoners, 40 guns and <..> machine guns. The operation against Osowiec is going well. Hrubieszów, briefly taken by the Bolsheviks, has been recovered. At Zabłudów <..> prisoners. On the southern sector, successful local fighting. The Allied political-military mission, considering the situation fully secured, leaves Warsaw today.*

**9355** (30 August, repeated 6 September, to General Borowski for Colonel Kochański; "doręczyć natychmiast").
Należy natychmiast wysłać przez specjalnego oficera jeden kulomiot <..>u "Ma-n-d-ts(?)" 1 z <..> amunicji. Karabin ten jest potrzebny na pierwszego września rano, terminowo.
*Send at once by a special officer one <..> machine gun "<..>" 1 with <..> ammunition. This gun is needed by the morning of 1 September, without fail.*

**9356** (31 August, circular).
Łotwa zgodziła się na konferencję polsko-bolszewicką w Rydze. Dąbski z częścią delegacji powrócił do Warszawy. Ofensywa <..> rozwija się pomyślnie. Ataki bolszewików na wschód od <..>a i w rejonie Zamościa odparto. Zdobyliśmy Gródek, <..> i <..> na <..>ka, biorąc 1<..> jeńców.
*Latvia has agreed to the Polish-Bolshevik conference in Riga. Dąbski has returned to Warsaw with part of the delegation. The <..> offensive is going well. Bolshevik attacks east of <..> and near Zamość were repulsed. We took Gródek, <..> and <..>, taking 1<..> prisoners.*

**9357** (2 September, circular).
W rejonie Zamościa <..>ym atakiem duż(ych) nad<..>n(ych) wojsk naszych armję Budiennego. Bu. w <..>ym odwrocie, wzięto dużą zdobycz. Na wschód od Lwowa odrzuc(ono) <..> bolszewików za Bug i <..>. Na reszcie frontu pomyślne walki lokalne.
*Near Zamość, by a <..> attack of large <..> forces of ours, Budyonny's army [was beaten]. Bu(dyonny) is in <..> retreat; large booty was taken. East of Lwów the Bolsheviks were thrown back across the Bug and <..>. Successful local fighting on the rest of the front.* (The battle of Komarów, 31 August.)

**9350** (4 September, to Captain Morstin in Paris, "extrême urgence").
[Zameldować] natychmiast Marszałkowi i w Ministerstwie Spraw Zagranicznych: Litwini zaatakowali wczoraj oddział naszej jazdy, przybyły do Sejn, i ruszyli wraz z bolszewikami. Dzisiaj w 10 bataljonów <..> z Grodna, z Sejn i przez Suwałki na Augustów; kazały naszej jeździe <..>ąć się pilnie do <..>j Grodu. <..>amy nadto protest energiczny i <..>ujemy, <..>ie że Li(twini) walczą [rano] przeciw <..> po stronie bolszewi(ków). Stał(…).
*Report at once to the Marshal and at the Foreign Ministry: yesterday the Lithuanians attacked a detachment of our cavalry that had come to Sejny, and moved together with the Bolsheviks. Today ten battalions <..> from Grodno, from Sejny and through Suwałki towards Augustów; they forced our cavalry to <..> hastily to <..> Grodno. We also <..> an energetic protest and <..> that the Lithuanians are fighting against <..> on the side of the Bolsheviks.* The value *rano* (4176, published) gives no sense in "walczą rano przeciw"; the last unit, *stał-*, ends the sheet.

**9351** (4 September, circular).
Na froncie południowym zajęliśmy <..> <..>o, Góry, Bu<..>k, Bełz, Ty[szow]ce. W rejonie Wojsławic ataki bolszewików odparto. W Sejnach jazda nasza została <..>nięta przez Litwinów i cofa się z miasta. Na reszcie frontu bez zmian.
*On the southern front we took <..>, Góry, Bu<..>k, Bełz and Tyszowce. Near Wojsławice the Bolshevik attacks were repulsed. At Sejny our cavalry was [driven out] by the Lithuanians and is withdrawing from the town. No change on the rest of the front.*

**9318** (15 September, circular).
Na południu rozpoczęta celem osiągnięcia <..>niejszych <..> ofensywa nasza doprowadziła do zajęcia <..>a <..>owa <..> i Kowla, gdzie wzięliśmy: 3000 jeńców, 3 samolot(y), 2 <..>, <..> dział oraz duży tabor kolejowy. W wypadzie w rejonie Staworowa(?) <..>aśmy 250 jeńców i 10 kulomiotów. Na Suwalszczyźnie Litwini zaatakowali nas i zajęli Sejny.
*In the south our offensive, begun to reach more <..> <..>, has led to the capture of <..> and Kowel, where we took 3,000 prisoners, 3 aircraft, 2 <..>, <..> guns and a large railway train. In a raid near Stawory(?) we took 250 prisoners and 10 machine guns. In the Suwałki region the Lithuanians attacked us and took Sejny.* (Kowel, 13 September; Sejny, 9-10 September.)

**9319** (16 September, circular).
<..> przekracza Dniestr i zajęli Korościatyn i <..>. Oddziały nasze zajęły Panuchów – Mylatyn – Świniuchy. Jazda zdobyła Łuck. Na wschód od Kowla osiągnęliśmy linję Stochód. Bałachowicz zajął <..> <..>yrski, biorąc tysiąc jeńców. Na reszcie frontu spokój. Posługiw(…).
*<..> is crossing the Dniester and has taken Korościatyn and <..>. Our units have taken Panuchów – Mylatyn – Świniuchy. The cavalry has captured Łuck. East of Kowel we have reached the line of the Stochód. Bałachowicz has taken <..>, capturing a thousand prisoners. Quiet on the rest of the front.* The last word, *posługiw-* ("use…"), ends the sheet and begins a sentence that is not there.

**9321** (22 September, to Captain Morstin in Paris).
W uzupełnieniu za[…] naszego <..> ostatni<..> komunikatami poleca się donieść Marszałkowi, generał Rozwadowski, że <..> po<..>eniu <..> polsk(ich) 2-go dywizje z grupą jazdy marszem przez Polesie [REMULUS] a 2 niebawem koleją przez Lwów przerzucone zostają na front północny, gdzie już <..> dyspozycj(i) […]ujemy 12 silnemi dywizjami <..> i oczekujemy tylko w korzystnym ugrupowa(niu) <..> <..>ego na zgromadzenia się sił bolszewickich, by natychmiast energicznie kontruderzyć.
*In addition to our <..> last communiqués, you are instructed to report to the Marshal, from General Rozwadowski, that <..> two divisions with a cavalry group, marching through Polesie, and two more shortly by rail through Lwów, are being moved to the northern front, where we already dispose of 12 strong divisions <..>; we are only waiting, in a favourable grouping, for the Bolshevik forces to gather, so as to counter-attack energetically at once.* "Marszałek" in telegrams to Paris is Foch.

**9322** (28 September, to Captain Morstin in Paris).
Bolszewicy atakowani nad Niemnem w pełnym odwrocie. <..> nasze dążą do osiągnięcia linji Lida – Grodno – Baranowicze. Spodziewamy się 29 września zająć Lidę oraz Pińsk i <..>ch<..>nąć następnie bolszewików w <..>a. Oczekujemy akcji bolszewickiej z rejonu Berezyny. [NEBULA] Oddać do <..>ienia na Ku<..>d'<..>sai i u Marszałka, że życzymy sobie pozostawienia jeszcze Henrysa w Warszawie, którym <..> <..>em rano(?) plan wyszkol(enia) <..>a armji, i bardzo niepożądanem <..>oby tera(z) <..>nie tej wspólnej <..> naszej pracy.
*The Bolsheviks, attacked on the Niemen, are in full retreat. Our <..> aim to reach the line Lida – Grodno – Baranowicze. On 29 September we expect to take Lida and Pińsk and then to <..> the Bolsheviks in <..>. We expect Bolshevik action from the Berezina area. — To be passed to <..> at the Quai d'Orsay and to the Marshal: we wish General Henrys to be left in Warsaw a while longer, with whom <..> the army's training plan <..>, and it would be most undesirable now to <..> this joint work of ours.* General Paul Henrys headed the French military mission in Poland.

**9317** (28 September, to the military attaché in Bucharest).
Na nr 2015 z 23 września. Biuro Prasowe Naczdow[u] porucznika Cze-w-us-skiego nie wysyłało i takowego nie zna. <..> <..> za nr-em 31 11 6 b. w. nie wystawiano.
*To your no. 2015 of 23 September: the Press Bureau of the Supreme Command did not send a Lieutenant Czewuski(?) and does not know him. <..> under no. 31116 b.w. was not issued.* Someone in Romania seems to have presented himself, with a document, as an officer of the Supreme Command's press bureau.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, parts 6 and 7: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values of the author's companion papers of 28 December 2026 (markprizmic1-source/preprints), each named in `values.tsv`.

# Data

The data files are `telegrams.txt` (transcriptions with digit orders, key segments and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
