---
title: '"Który się stał centrum sowieckiem": seven Polish General Staff cipher telegrams of January to October 1920, on Danzig, Upper Silesia, the Gakow affair and the front (Kod St I; CAW-WBH I.301.8.640 and 652)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 3"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Seven outgoing cipher telegrams of the Polish General Staff, from files I.301.8.640 and I.301.8.652 of the Central Military Archive in Warsaw (CAW-WBH), are read here in the staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). They complete a group of 34 telegrams that CypherSolver had set aside, of which 25 are in two earlier papers (doi:10.5281/zenodo.25748950 and 10.5281/zenodo.25749008); two of the 34 remain too broken to print.

- **37524** (23 August, circular). Danzig "has become a Soviet centre". On 19 August the Danzig Germans stopped a train with 742 re-emigrants on the way to Poland, because there were men of military age among them, and had wagons(?) with Polish war material uncoupled. The only way to secure Poland's treaty rights is to add at least a regiment to the garrison and give power to the military. A shorter version (37524g) went to General Borowski in Gdańsk: the High Command will take steps "to change the state of affairs in the Free City".
- **37798** (26–27 August, "strictly secret", to the chief of staff in Kraków in person). Weapons of an outpost of the staff's Section II may be assigned "to the Silesians". The second Silesian rising had ended on 25 August. This telegram has only 23 words, four of them unread, and the unread ones include the names of the outposts.
- **35441** (2 September, to Berne). Aleksander Gakow is indeed an official of Section II with matters to settle abroad, but the High Command "has nothing in common" with an affair in which his name stands; he is ordered back to Warsaw at once and must return 3,200 Swiss francs.
- **62** (25 January, to Helsingfors and to Captain Myszkowski in Riga). The Bolsheviks have moved troops from the Estonian to the Latvian front: two brigades of the 10th division, the 3rd Petrograd regiment and part of a brigade of the 53rd division.
- **36956** (19 August), **44088** (27 September). War reports: the counter-offensive from the Wieprz with over 5,000 prisoners; Grodno, the Zelwianka, Równe.
- **48408** (21 October). The armistice line, with the places on the Polish side, from Deraźnia to Nieśwież.

Of 929 code units, **886 are read (95.4%)**: 68.0% from the published key's grade A/B values alone, 86.2% with values from other contributors and from earlier papers, and the rest with new values (7.4% supported by two or more places or by print, 1.7% fixed at one place). By words: 439 of 486 (90.3%). Five telegrams stand at 91-93% of their words, 37798 at 82.6% and 36956 at 80.8%. (62 is counted twice, once for each of its two encipherments.) Square brackets mark holes and supplied parts; words marked (?) are conjectures. Neither is counted as read.

**Change in version 3.** The note on priority is corrected. Version 2 said that George Lasry's lists do not date some of his readings; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. One data row is corrected: unit 0218 is the sign "drop the last letter of the entry before it" (10.5281/zenodo.25752907), not *n(i)*. Texts and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 29 December 2026 at 10:27 UTC. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of these telegrams. By the dates in his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`), his readings of the following were published earlier: 37524, 37798, 48408 (28 December, 14:03 UTC). The first published readings of these are therefore his. For 44088, 62 they date the web page, 27 December, but not the reading. They count the page date as the first publication. For 35441, 36956 they give no date. Which reading of 35441, 36956, 44088, 62 came first is not known. The source of each value used here is named in the values file.

**Status.** These are not first decipherments: the code was broken by others. As far as checked (CypherSolver at commit `b493608da0`, its issues and pull requests; Zenodo; the AI Decipherment Register; web searches; 29 December 2026), no reading of these telegrams was found. This paper gives texts; 36956 and 37798 are partial. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; *Bitwa warszawska 1920. Dokumenty operacyjne*; collections on Danzig and the Silesian risings; the Piłsudski Institute's fonds 701; the repositories of other contributors.

# The documents

| Telegram | Sz. no. | Date (1920) | To | File part: PDF pp. | Units read | Words read |
|----------|-----------|--------|--------------------------|------------|-------------:|-------------:|
| 62h | Ew/6 62/II | 25 Jan | military attaché, Helsingfors; Haller | 652/1:19 | 54/56 (96.4%) | 27/29 (93.1%) |
| 62r | Ew/6 62/II | 25 Jan | Capt. Myszkowski, Latvian High Command, Riga; Haller | 652/1:20 | 54/56 (96.4%) | 27/29 (93.1%) |
| 36956 | 36615/II | 19 Aug | circular; Gdańsk | 6:15, 16 | 136/147 (92.5%) | 63/78 (80.8%) |
| 37524g | 37427/II | 23 Aug | Borowski, Gdańsk (own order) | 6:37 | 37/37 (100.0%) | 22/22 (100.0%) |
| 37524 | 37427/II | 23 Aug | circular | 6:38 | 225/237 (94.9%) | 126/137 (92.0%) |
| 37798 | 38263/II | 26-27 Aug | Chief of Staff, Kraków district (personal); Maj. Kierzkowski | 6:72 | 36/40 (90.0%) | 19/23 (82.6%) |
| 35441 | 38977/II | 2 Sep | military attaché, Berne | 6:116 | 179/186 (96.2%) | 83/90 (92.2%) |
| 44088 | 44436/II | 27 Sep | circular; Gdańsk | 7:102, 103 | 93/96 (96.9%) | 41/44 (93.2%) |
| 48408 | 46995/II | 21 Oct | attachés in 18 posts; Rozwadowski | 3:46 | 72/74 (97.3%) | 31/34 (91.2%) |

Parts without a prefix belong to file 640.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). Telegrams in groups of five figures are joined and cut again in fours. For every part all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded. Every part passes both, and no random order reached the real count of key units.

| Part | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 36956 | 9214807536 | 147 | 245.5 | 368.9 | 99 / 33 |
| 37524g | 8054172936 | 37 | 26.3 | 54.4 | 27 / 14 |
| 37524.1 | 7083196542 | 85 | 106.8 | 191.3 | 53 / 24 |
| 37524.2 | 5897612403 | 80 | 101.9 | 162.5 | 49 / 24 |
| 37524.3 | 7602598341 | 72 | 98.5 | 176.0 | 51 / 20 |
| 37798 | 7580236941 | 40 | 22.3 | 67.3 | 23 / 15 |
| 35441.1 | 6178035924 | 132 | 207.2 | 348.1 | 91 / 41 |
| 35441.2 | 9054283617 | 55 | 71.1 | 118.7 | 40 / 17 |
| 44088 | 9261034875 | 96 | 162.5 | 222.7 | 66 / 25 |
| 48408 | 3752049816 | 75 | 118.1 | 147.7 | 51 / 22 |
| 62h | 1374906582 | 56 | 67.9 | 141.0 | 44 / 21 |
| 62r | 5430167982 | 56 | 67.9 | 136.6 | 43 / 18 |

37524 changes its order twice and 35441 once, at a group of one repeated digit; the word before it is a Latin key word that is no part of the message (*firmus* and *[n]aops* in 37524, *vesania* in 35441).

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new here and rests on two or more telegrams or on an outside source (N), or on one place where spelling or print leaves no choice (S). Conjectures (C) and open units (U) do not count. A word counts only if all of it is read. All groups were read twice from the scans.

**A correction to the public key: 9167 is *ki*, not *i*.** The key gives *i* (grade B). But more than ten telegrams need *ki*: *wal-ki* (four), *niemiec-ki*, *partyzanc-ki-ch*, *niespodzian-ki*, *poles-ki-m*, *finlandz-ki*, *Puzyr-ki*, *Dubien-ki*, *rozbit-ki*. With it 62 reads *3-go pułk Piotrogrod-z-ki*, and 9367 *Piotrogrod* also fits catalogue 6371, "to be transported to [9367]-u. The Putiłow factories".

**Other new values.** 7883 *emigran-* (*re-emigran-tami*, and *re-emigran-tów* in catalogue 6474); 2066 *tami*; 9668 *zakoń-*, which a length sign cuts to *zako* in *Ślą-zako-m* (the key has *koń*); 0291 the ordinal ending *-go*. `values.tsv` has all of them with evidence.

**Slips and filler (`emendations.tsv`).** In 44088 two units have two figures the wrong way round: 5718 for 7518 (*oper-uje*) and 6497 for 6479 (*rzeki*). The figures are clear on both copies, so these are the encoder's slips. They are emended here; without that 44088 would stand at 39 of 44 words (88.6%). In 48408 the code has *yzm* where *całym* is meant; this is not counted as read. Where a five-figure telegram needs one more unit to fill its last group, that unit is filler. Among the 25 five-figure telegrams of this group, seven of the nine whose length exactly fills the last group end in a unit that makes no sense, against one of the other 16. The last units of 35441 and 48408 are therefore left out. The same holds for the unread last units of 44064, 44113, 44126, 44132 and 44154 in the two earlier papers.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, emendations, values with evidence, texts, and `check.py`, which re-derives every order, runs both controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.

# Texts

## 62h, 25 Jan 1920, military attaché, Helsingfors; Haller, 652/1:19

*Polish.* Nr 2[…]/2 Ew/6. Zapewnia się, iż bolszewicy […] przerzucili z frontu estońskiego na front łotewski 2 brygady 10-a dywizji i 3-go pułk Piotrogrodzki i część 2. brygady 53-go dywizji.

*English.* No. 2[…]/2 Ew/6. It is asserted that the Bolsheviks have moved from the Estonian front to the Latvian front 2 brigades of the 10th division, the 3rd Petrograd regiment and part of the 2nd brigade of the 53rd division.

## 62r, 25 Jan 1920, Capt. Myszkowski, Latvian High Command, Riga; Haller, 652/1:20

*Polish.* Nr 2[…]/2 Ew/6. Zapewnia się, iż bolszewicy […] przerzucili z frontu estońskiego na front łotewski 2 brygady 10-a dywizji i 3-go pułk Piotrogrodzki i część 2. brygady 53-go dywizji.

*English.* No. 2[…]/2 Ew/6. It is asserted that the Bolsheviks have moved from the Estonian front to the Latvian front 2 brigades of the 10th division, the 3rd Petrograd regiment and part of the 2nd brigade of the 53rd division.

## 36956, 19 Aug 1920, circular; Gdańsk, 640/6:15-16

*Polish.* Kontrofensywa nasza rozwija się bardzo pomyślnie. Sikorski zajął […]. W rejonie tym wzięto od początku akcji przeszło 3000 jeńców, […] kulomiotów i 5 dział. Południowa grupa uderzeniowa osiągnęła linję: Sławatycze - północ Międzyrzec - […] […] - północ(?) Mińsk Mazowiecki. Wzięto przeszło 5000 jeńców, 20 dział i dużo materjału wojennego. 58. dywizja bolszewicka rozbita(?), […] 57-go silnie [po]szarpana. Kontrakcja celem zlikwidowania […]y w rejonie […] - Buska w toku. Front wewnętrzny też(?) […]; niesnaski partyjne ustały(?); naród wierzy że chwila […]a […].

*English.* Our counter-offensive is developing very favourably. Sikorski took […]. In that area over 3,000 prisoners, […] machine guns and 5 guns have been taken since the action began. The southern strike group reached the line Sławatycze - north of Międzyrzec - […] - Mińsk Mazowiecki. Over 5,000 prisoners, 20 guns and much war material taken. The 58th Bolshevik division was broken up(?), […] the 57th badly mauled. A counter-action to clear out the […] in the area of […] - Busk is under way. The home front [is] also(?) […]; party quarrels have ceased(?); the nation believes that the moment […].

## 37524g, 23 Aug 1920, Borowski, Gdańsk (own order), 640/6:37

*Polish.* Naczdow po porozumieniu się z ministerstwem spraw zagranicznych i aljantami poczyni odpowiednie kroki zmierzające do zmiany stosunków na terenie Wolnego Miasta Gdańska.

*English.* The High Command, after reaching an understanding with the Foreign Ministry and the Allies, will take suitable steps aimed at changing the state of affairs in the Free City of Danzig.

## 37524, 23 Aug 1920, circular, 640/6:38

*Polish.* W związku ze współdziałaniem Niemiec z Rosją sowiecką trwa w Gdańsku, który się stał centrum sowieckiem, w dalszym ciągu ruch skierowany przeciw Polsce, a popierający(?) bolszewików. 18 sierpnia […] […] [rada?] gdańskiej […] prosi wysokiego komisarza, aby ogłosił w [wojnie?] między Rosją a Polską ścisłą neutralność na terenie Wolnego Miasta Gdańska. 19 firmus sierpnia Niemcy gdańscy zatrzymali pociąg z 742 reemigrantami wracającymi do Polski, zarzutując to tem, że między reemigrantami są mężczyźni w wieku poborowym, których Niemcy nie chcą wpuścić do Polski. Równocześnie […] w Gdańsku rozkazano(?) odczepić od pociągu wagony(?) […]ami i naops idącymi do Polski, a to z tego powodu, że to materjał wojenny polski. Wskutek obecnego stanu rzeczy rząd polski ponosi niezmierne straty. Jedynem wyjściem celem uzyskania praw przyznanych Polsce traktatem jest wzmocnienie(?) załogi conajmniej o 1 pułk i przeznaczenie władzy w ręce wojskowe.

*English.* In connection with Germany's cooperation with Soviet Russia, a movement directed against Poland and favouring(?) the Bolsheviks continues in Danzig, which has become a Soviet centre. On 18 August the Danzig […] asked the High Commissioner to proclaim strict neutrality in the […] between Russia and Poland on the territory of the Free City of Danzig. On 19 [key word FIRMUS] August the Danzig Germans stopped a train with 742 re-emigrants returning to Poland, on the plea that among them there are men of military age, whom the Germans do not want to let into Poland. At the same time […] in Danzig ordered(?) uncoupled from the train wagons(?) [with …] and [key word] going to Poland, because it was Polish war material. In the present state of things the Polish government is suffering immense losses. The only way to obtain the rights granted to Poland by the treaty is to strengthen(?) the garrison by at least one regiment and put authority in military hands.

## 37798, 26-27 Aug 1920, Chief of Staff, Kraków district (personal); Maj. Kierzkowski, 640/6:72

*Polish.* Następującą ściśle tajną depeszę dać do wiadomości szefa ekspozytury […] oddziału 2 naczdow. […] broń ekspozytury […]y można w miarę […]ania przeznaczyć Ślązakom.

*English.* The following strictly secret telegram to be made known to the head of the […] Outpost (ekspozytura), Section II, High Command. […] weapons of the […] Outpost may, as they are […], be assigned to the Silesians.

*Note: the second Silesian rising ended on 25 Aug 1920. "Ślązakom" = Ślą(sk) + zako(ń..) + m, two entries cut by the length signs.*

## 35441, 2 Sep 1920, military attaché, Berne, 640/6:116

*Polish.* Na tamt. 19[…]/R i szczegól[…]/E komunikuje się: Gakow Aleksander jest istotnie funkcjonarjuszem b. w. oddziału 2 naczdow i jako taki otrzymał cały szereg spraw do załatwienia za granicą. Wszelkie […] finansowe Gak-[…] noszą charakter prywatny, o ile tutejsz. dowództwu wiadomo. […] wystawił Gakowi uwierzytelnienie na odbiór 20 tysięcy franków, licząc, że jako obcokrajowemu da mu się uwolnić z pod sekwestru vesania. Należy natychmiast donieść, że naczdow ze sprawą […]-Gak nic wspólnego nie ma; Gakowi zakomunikować rozkaz natychmiastowego powrotu do Warszawy. 3200 fr. s. […] musi zwrócić, odpierając pakiet z posel.

*English.* Re yours 19[…]/R and […]/E: Aleksander Gakow is in fact an official of the [former?] Section II of the High Command and as such was given a whole range of matters to settle abroad. All the financial [operations?] of Gak-[…] are of a private character, so far as the command here knows. […] issued Gakow credentials for receiving 20 thousand francs, reckoning that as a foreigner he would manage to free them from sequestration [key word VESANIA]. Report at once that the High Command has nothing in common with the […]-Gak[ow] affair; pass on to Gakow the order to return to Warsaw immediately. He must give back 3,200 Swiss francs […] on collecting the packet from the legation.

## 44088, 27 Sep 1920, circular; Gdańsk, 640/7:102-103

*Polish.* Prawe skrzydło Pawlenki obsadziło Mińskowce. Jazda nasza operuje na wschód od Równego, stoimy pod Drohiczynem. Opanowaliśmy Zelw. i linję rzeki Zelwianki. Zajęliśmy Łunną - […]. W [walkach] z Grodna do […]omli wzięliśmy tysiąc jeńców i dużą zdobycz. Na północny wschód od Lidy operuje nasza jazda.

*English.* Pavlenko's right wing took Mińskowce. Our cavalry is active east of Równe; we stand before Drohiczyn. We hold Zelwa and the line of the river Zelwianka. We took Łunna - […]. In the [fights] from Grodno to […] we took a thousand prisoners and large booty. Our cavalry is operating north-east of Lida.

*Note: two transposed code groups are emended: 5718 for 7518 (oper-uje) and 6497 for 6479 (rzeki); the digits are clear on both copies, so the slips are the clerk's.*

## 48408, 21 Oct 1920, attachés in 18 posts; Rozwadowski, 640/3:46

*Polish.* Dnia 18./10 rozpoczęło się zawieszenie broni na [całym](!) froncie. […] linja rozejmowa przebiega od południa: Deraźnia - Chmielnik - Zwiahel - Olewsk, Kapcewicze, Grabowo, Słuck, Nieśwież (wszystkie miejscowości po naszej stronie), stąd na północ linja […] graniczna.

*English.* On 18/10 the armistice began on the [whole] front (the code has "na yzm front", a coding slip). [The] armistice line runs from the south: Deraźnia - Chmielnik - Zwiahel - Olewsk, Kapcewicze, Grabowo, Słuck, Nieśwież (all places on our side), and from there northward the […] frontier line.
