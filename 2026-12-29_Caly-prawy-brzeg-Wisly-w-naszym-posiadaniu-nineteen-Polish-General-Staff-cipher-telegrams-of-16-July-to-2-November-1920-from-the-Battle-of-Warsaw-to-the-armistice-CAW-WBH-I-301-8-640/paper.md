---
title: '"Cały prawy brzeg Wisły w naszym posiadaniu": nineteen Polish General Staff cipher telegrams of 16 July to 2 November 1920, from the Battle of Warsaw to the armistice (Kod St I; CAW-WBH I.301.8.640)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 4"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

File I.301.8.640 of the Central Military Archive in Warsaw (CAW-WBH) holds the outgoing cipher telegrams of the Polish General Staff for 1920. Nineteen of them, sent between 16 July and 2 November, are read here in the staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). CypherSolver had set these sheets aside unread. They give:

- **The Battle of Warsaw as reported abroad.** 36918 (17 August): all attacks on Warsaw beaten off, Ciechanów taken, the offensive begun from the line Dęblin–Kock. 36920 (18 August): Włodawa, Wisznice and Międzyrzec taken, "the whole right bank of the Vistula is in our hands". 36971 (20 August): 10,000 prisoners; the Bolsheviks thrown out of Płock after a bloody fight. 36982 (21 August): Brest taken. 37907 and 38308 (23–24 August): the Soviet 3rd cavalry corps surrounded, Białystok taken.
- **Before the battle.** 7516 (16 July, to General Szeptycki): the Foreign Ministry thinks it very doubtful that the Bolsheviks will accept an armistice; improve the position by a counter-attack.
- **Lithuania.** 40718 (5 September): German–Lithuanian–Bolshevik cooperation, and Lithuanian troops attacking east of the line Suwałki–Augustów "without any cause on our side". 45536 (3 October): the talks at Suwałki have led to a suspension of arms.
- **The Niemen battle.** 44064, 44113, 44131, 44132, 44154, 44153, 45536 and 45998 (25 September – 8 October): Szepetówka, Pińsk, Grodno, Lida, Baranowicze, Nowogródek and Kojdanów taken.
- **Riga.** 44131 (29 September) ends with a message for Dąbski, the head of the Polish delegation: in the next few days a courier will leave with "our new and final" frontier terms.
- **England and Ukraine.** The long form of 44064 (to Paris, London, Vienna, Budapest) says the High Command has word that England has begun talks with unknown Ukrainian representatives, and asks the attachés to find out with whom.
- **Business.** 36140a (24 August, Paris): pay of the officers and men of units to be raised in France, with a request that the French government advance the money against a note of debt. 50285 (2 November): foreign officers to be taken into the Polish army only with the War Ministry's consent, and to travel at their own cost. 43057: buy "Marconi's [wir]eless almanac". Supplements to 44113 name the staff's own ciphers: "ST 1" with the sign 11 is to be destroyed.

Of 2,405 code units, **2,326 are read (96.7%)**: 71.7% from the published key's grade A/B values alone, 89.4% with values from other contributors and from earlier papers, and the rest with new values (5.9% supported by two or more places or by print, 1.4% fixed at one place). By words: 1,177 of 1,260 (93.4%). Each telegram stands at 90% of its words or more. Square brackets mark holes; words marked (?) are conjectures and are not counted as read.

**Version 2** corrects one place. Unit 8444 is *dłu-*, not *bli-*, and 3954 is *list*: in 36140a the Polish envoy in Paris is to sign the undertaking "a następnie list dłużny", and afterwards a note of debt. Version 1 had a hole and "bliżny" there. The evidence is in `values.tsv`.

**Change in version 4.** The note on priority is corrected. Version 3 said that George Lasry's lists do not date some of his readings; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Changes in version 3.** Code unit 0903 is *techniczn-* ("technical"), not *związan-*: 36140a has "trudności technicznych". Code unit 7901 is 19, not 20; no printed text uses it.

**Priority.** Version 1 of this paper was published on Zenodo on 29 December 2026 at 10:04 UTC. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of these telegrams. By the dates in his lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`), his readings of the following were published earlier: 36140, 40718, 44064, 44153, 45998, 50285 (28 December, 14:03 UTC); 37907 (29 December, 02:04 UTC). The first published readings of these are therefore his. His lists date his reading of the following later than this paper: 36971 (29 December, 13:31 UTC). For 36920, 36982, 44113, 44131, 44132 they date the web page, 27 December, but not the reading. They count the page date as the first publication for 36920, 44113, 44132. For 36918, 38308, 43057, 44154, 7516 they give no date. Which reading of 36918, 36920, 36982, 38308, 43057, 44113, 44131, 44132, 44154, 7516 came first is not known. 45536 is probably his /m/1547, dated 28 December, 14:03 UTC. The source of each value used here is named in the values file.

**Status.** These are not first decipherments: the code was broken by others. As far as checked (CypherSolver at commit `b493608da0`, its issues and pull requests; Zenodo; the AI Decipherment Register; web searches; 29 December 2026), no reading of these telegrams was found. This paper gives full texts. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; *Bitwa warszawska 1920. Dokumenty operacyjne*; the papers of the Riga conference; the Piłsudski Institute's fonds 701. The war news is partly the same as in the daily communiqués printed by S. Pomarański, *Pierwsza wojna polska* (Warsaw 1920), and those served as a check.

# The documents

| Telegram | Sz. no. | Date (1920) | To | File part: PDF pp. | Units read | Words read |
|----------|-----------|--------|--------------------------|------------|-------------:|-------------:|
| 7516 | 29473/II | 16 Jul | command of Gen. Szeptycki's Front | 5:20 | 52/54 (96.3%) | 25/27 (92.6%) |
| 36918 | 36613/II | 17 Aug | circular; Gdańsk | 6:12, 13 | 109/115 (94.8%) | 46/51 (90.2%) |
| 36918x | 36613/II | 17 Aug | supplement to Brussels, Constantinople, Sevastopol | 6:13 | 22/22 (100.0%) | 11/11 (100.0%) |
| 36920 | 35398/II | 18 Aug | circular; Gdańsk | 6:8, 9, 11 | 162/167 (97.0%) | 86/94 (91.5%) |
| 36971 | 36666/II | 20 Aug | circular; Gdańsk | 6:20, 21 | 127/135 (94.1%) | 63/70 (90.0%) |
| 36982 | 36679/II | 21 Aug | circular; Gdańsk | 6:30, 31 | 127/129 (98.4%) | 60/62 (96.8%) |
| 37907 | 37446/II | 23 Aug | circular; Gdańsk | 6:57, 58 | 156/158 (98.7%) | 87/91 (95.6%) |
| 38308 | 37448/II | 24 Aug | circular; Gdańsk | 6:59, 60 | 89/92 (96.7%) | 54/57 (94.7%) |
| 36140a | 37429/II | 24 Aug | military attaché, Paris | 6:39 | 432/454 (95.2%) | 230/254 (90.6%) |
| 40718 | 40240/II | 5 Sep | circular; Gdańsk | 6:129, 130 | 92/93 (98.9%) | 49/51 (96.1%) |
| 43057 | 43082/II | 25 Sep | military attaché, Paris | 7:88 | 33/34 (97.1%) | 9/10 (90.0%) |
| 44064 | 43087/II | 25-26 Sep | circular; long form to Paris, London, Vienna, Budapest | 7:91, 95, 97 | 187/192 (97.4%) | 81/86 (94.2%) |
| 44113 | 44456/II | 29 Sep | circular; Gdańsk | 7:111, 112 | 48/50 (96.0%) | 22/24 (91.7%) |
| 44113r | 44456/II | 29 Sep | supplement to Riga | 7:112 | 26/27 (96.3%) | 14/15 (93.3%) |
| 44113s | 44456/II | 29 Sep | supplement to Sevastopol | 7:112 | 43/44 (97.7%) | 22/23 (95.7%) |
| 44131 | 44473/II | 29 Sep | Gen. Kuliński, Polish peace delegation, Riga; Starzewski | 7:115 | 109/112 (97.3%) | 56/59 (94.9%) |
| 44132 | 44474/II | 30 Sep | circular; Gdańsk | 7:116, 117 | 69/70 (98.6%) | 36/38 (94.7%) |
| 44154 | 44481/II | 30 Sep | Gen. Kuliński, Riga; Rozwadowski | 7:120 | 58/60 (96.7%) | 27/29 (93.1%) |
| 44153 | 44480/II | 1 Oct | attachés abroad | 3:54 | 47/48 (97.9%) | 22/23 (95.7%) |
| 45536 | 44468/II | 3 Oct | attachés abroad | 3:53 | 80/81 (98.8%) | 44/45 (97.8%) |
| 45998 | 45852/II | 8 Oct | Stockholm, Copenhagen, London and others | 3:50 | 33/33 (100.0%) | 18/18 (100.0%) |
| 50285 | - | 2 Nov | attachés in 15 capitals; Kuliński | 1:121 | 225/235 (95.7%) | 115/122 (94.3%) |

"Circular" means the posts abroad, by Hughes telegraph and radio; most circulars went to General Borowski in Gdańsk as well. 36918x, 44113r and 44113s are supplements for single posts, typed below the main text. The clear text of 36918x is typed on its own sheet and agrees with the reading. 44153 and 44154 are two versions of the same news.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). Sheets up to about 23 August are in groups of four figures; later ones are in groups of five, which are joined and cut again in fours. For every text all 3,628,800 permutations were scored with the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded. Every text passes both, and no random order reached the real count of key words.

| Text | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 36920 | 2069735148 | 167 | 269.6 | 431.1 | 122 / 39 |
| 36918 | 5243179680 | 115 | 204.6 | 289.1 | 81 / 27 |
| 36918x | 5243179680 | 22 | 29.9 | 33.0 | 17 / 10 |
| 36971 | 8039271654 | 135 | 231.4 | 369.9 | 97 / 33 |
| 36982 | 2856930147 | 129 | 226.1 | 356.2 | 95 / 32 |
| 36140a.1 | 7856430219 | 95 | 162.9 | 267.2 | 69 / 28 |
| 36140a.2 | 8976013452 | 112 | 184.9 | 288.9 | 75 / 30 |
| 36140a.3 | 7983126504 | 95 | 165.1 | 240.4 | 64 / 27 |
| 36140a.4 | 8702914356 | 75 | 117.6 | 170.9 | 50 / 24 |
| 36140a.5 | 0937165248 | 77 | 86.7 | 165.9 | 55 / 24 |
| 37907 | 7083196542 | 158 | 285.0 | 461.0 | 116 / 38 |
| 38308 | 2901657438 | 92 | 137.4 | 199.6 | 62 / 37 |
| 40718 | 1670254839 | 93 | 147.6 | 227.3 | 72 / 25 |
| 43057 | 5436729180 | 34 | 54.1 | 63.0 | 26 / 11 |
| 44064.1 | 5436729180 | 132 | 232.5 | 340.0 | 104 / 34 |
| 44064.2 | 5897612403 | 60 | 88.1 | 144.2 | 50 / 21 |
| 44113 | 1068973425 | 50 | 59.5 | 80.8 | 32 / 16 |
| 44113r | 1068973425 | 27 | 21.3 | 27.8 | 18 / 11 |
| 44113s | 1068973425 | 44 | 54.5 | 67.6 | 32 / 17 |
| 44131 | 1068973425 | 112 | 169.3 | 285.5 | 80 / 29 |
| 44132 | 8312569074 | 70 | 105.8 | 148.0 | 54 / 22 |
| 44154 | 8312569074 | 60 | 80.3 | 122.7 | 45 / 18 |
| 45998 | 6329480157 | 33 | 35.0 | 50.1 | 26 / 12 |
| 45536 | 5381062947 | 81 | 151.9 | 210.0 | 59 / 22 |
| 44153 | 5897612403 | 48 | 80.8 | 89.5 | 35 / 17 |
| 50285.1 | 3046178529 | 163 | 285.8 | 472.5 | 103 / 39 |
| 50285.2 | 6490215387 | 72 | 95.9 | 178.3 | 53 / 21 |
| 7516 | 7963851042 | 54 | 85.3 | 123.8 | 43 / 17 |

**Changes of order inside a telegram.** 36140a changes its order four times, 44064 and 50285 once. A group of one repeated digit marks the change, and the word before it is a Latin key word that is no part of the message: *beta*, *biga* and *zeta* can be read in 36140a and *libamentum* in 50285 (see doi:10.5281/zenodo.25730215 and the author's note on such key words, "Enciphered with the word Metus", for others).

**Two readings.** All groups were read twice from the scans, the second time without sight of the first. Of 2,081 groups compared, 22 differed; the images settled most of them. With three more found on a last look, 13 groups of the first reading were changed. Four of these (in 40718) are pen corrections on one of the two file copies. In 45536, 44153, 50285 and 36140a a few smudged or overtyped digits could be settled only by the sense; they are listed in `transcriptions.txt`. 36920 has two groups that differ between its copies.

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new here and rests on two or more telegrams or on an outside source (N), or on one place where spelling or print leaves no choice (S). Conjectures (C) and open units (U) do not count. A word counts only if all of it is read. `values.tsv` gives the evidence for each value.

**Main new values.** *Places:* 4392 Białystok, 1591 Łomża, 3213 Kolno, 5568 Pułtusk (earlier taken for Przasnysz), 1040 Chełm, 0400 Horyń, 9306 *północ*, 6372 Berdyczów, 4515 *Ukraińcy*, 2162 Niemen. *Numbers fixed by the communiqués:* 1893 = 32 and 5772 = 17 (36982 and communiqué 630), 5307 = 100 and 2143 = 400 (44131 and communiqué 671: 100 machine guns and 400 wagons at Pińsk), 6427 = 36 (45536 and communiqué 674: 36 machine guns at Baranowicze). *Words:* 1004 *żołd*, 6936 *sztab*, 9131 *otocz-*, 9670 *likwidacj-*, 1159 *powrócić*. One published value looks wrong: 0218 is given as *przekracza*, but *zapew-[]* in three telegrams needs *n(i)*.

**Slips in the originals.** In 37907 both copies clearly have 2387 *piechot* where 2383 *zaję-* is meant ("after taking Bielsk"). In 40718 both have *z będzie*, where "from Germany" or the like is expected. In 45536 *bolszewicy* stands where one expects *do*. 44131 and 44132 say that the staff of the 2nd Soviet army was taken at Pińsk; the communiqué, correctly, says the 4th.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, values with evidence, texts, and `check.py`, which re-derives every order, runs both controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site (captures of July 2020 in the Internet Archive) and are not redistributed.

# Texts

## 7516, 16 Jul 1920, command of Gen. Szeptycki's Front, 640/5:20

*Polish.* Ministerstwo spraw zagranicznych zawiadamia, że przyjęcie zawieszenia broni przez bolszewików według najnowszych wiadomości bardzo wątpliwe. Poczynić najenergiczniejsze starania, by przez kontrakcję sytuację poprawić i [umożliwić?] dalsze [rokow]anie.

*English.* The Foreign Ministry informs that, by the latest news, acceptance of the armistice by the Bolsheviks is very doubtful. Make the most energetic efforts to improve the situation by a counter-action and […] further […].

## 36918, 17 Aug 1920, circular; Gdańsk, 640/6:12-13

*Polish.* Wszystkie zacięte ataki nieprzyjaciela na - Warszawę odparte. Na północy zajęliśmy: Sochocin, Nowe Miasto, […] i Ciechanów. Przeszliśmy do ofensywy z linji Dęblin - Kock. Zajęto Parczew, […] Żelechów […]. Nieprzyjaciel w popłochu wycofuje się z linji Wisły (rejon Otwocka) w(?) kierunku wschodnim. W walkach tych wzięto […] jeńców i dużo materjału wojennego.

*English.* All the enemy's fierce attacks on Warsaw beaten off. In the north we took Sochocin, Nowe Miasto, […] and Ciechanów. We went over to the offensive from the line Dęblin - Kock. Parczew, […] Żelechów […] taken. The enemy is withdrawing in panic from the Vistula line (Otwock area) eastward. In these fights […] prisoners and much war material were taken.

## 36918x, supplement to Brussels, Constantinople, Sevastopol; its clear text is typed below it, 640/6:13

*Polish.* Natychmiast depeszować przyjazd kurjera z pakietem szyfr nr 24794/2 i 10227/2.

*English.* Telegraph at once the arrival of the courier with the packet, nos. 24794/II and 10227/II.

## 36920, 18 Aug 1920, circular; Gdańsk, 640/6:8-9, 11

*Polish.* Na południowym odcinku walki z jazdą Budiennego w rejonie […]. Na froncie środkowym ofensywa nasza rozwija się nader pomyślnie. Wojska nasze zajęły Włodawę, Wisznice, Międzyrzec, odej[…] i Kołbiel. Nieprzyjaciel wycofuje się w popłochu. Wzięto dużą siłę jeńców, 10 dział i 35 karabinów maszynowych. Akcja nasza z przyczółka mostowego Warszawy rozpoczęła się dzisiaj. Na północ od Warszawy po za[…]tych walkach zajęto Serock - […]. […]ujemy(?) […] i Pułtusk. Wzięto 2000(?) jeńców i dużą zdobycz wojenną. Straty bolszewików w zabitych i rannych są bardzo znaczne. Atak bolszewików na […] odparto. Cały prawy brzeg Wisły w naszym posiadaniu.

*English.* On the southern sector, fighting with Budyonny's cavalry in the area of […]. On the central front our offensive is developing most favourably. Our troops took Włodawa, Wisznice, Międzyrzec, […] and Kołbiel. The enemy is withdrawing in panic. A large number of prisoners, 10 guns and 35 machine guns were taken. Our action from the Warsaw bridgehead began today. North of Warsaw, after [stubborn] fights, Serock - […] was taken. […] and Pułtusk. 2,000(?) prisoners and large war booty taken. The Bolsheviks' losses in killed and wounded are very considerable. A Bolshevik attack on […] was beaten off. The whole right bank of the Vistula is in our hands.

## 36971, 20 Aug 1920, circular; Gdańsk, 640/6:20-21

*Polish.* Oddziały nasze zajęły Kodeń, Drohiczyn, […], Wyszków. Nieprzyjaciel […] w popłochu. Południowa grupa uderzeniowa od początku kontrakcji wzięła 10 tysięcy jeńców, 30 dział, 130 karabinów maszynowych. Na północ od Pułtuska ciężkie walki. Po przejściowym zajęciu(?) Płocka przez bolszewików wyparto(?) ich z koc·a(!) po krwawej walce i zmuszono do pośpiesznej(?) ucieczki(?). Toczą się walki około Lwowa, kontrakcja w toku. W powyższych walkach zostały poważnie nadszarpnięte dywizje sowieckie 4., 16.(?) i 8.

*English.* Our detachments took Kodeń, Drohiczyn, […] and Wyszków. The enemy [is retreating] in panic. The southern strike group has taken 10,000 prisoners, 30 guns and 130 machine guns since the counter-action began. North of Pułtusk, heavy fighting. After a passing occupation of Płock by the Bolsheviks they were driven out [of the town?] after a bloody fight and forced into hasty(?) flight. Fighting goes on around Lwów; a counter-action is under way. In the above fights the Soviet 4th, 16th and 8th divisions were badly mauled.

## 36982, 21 Aug 1920, circular; Gdańsk, 640/6:30-31

*Polish.* Walki w rejonie Lwowa przybierają pomyślny dla nas charakter, rozbita została 6-go dywizja jazdy Budiennego. W rejonie Hrubieszowa i Chełma akcja nieprzyjaciela wstrzymana. Zajęliśmy Brześć. Akcja na Bielsk - Białystok w toku. Wojska nasze obsadziły linję Siemiatycze - Granne - Małkinia, Brok, […], Pułtusk. 2., 8-go, 10. i 17-go dywizja sowiecka zostały rozbite(?). Generał Skierski wziął dotychczas 10 tysięcy jeńców, 32 działa i 112 kulomiotów.

*English.* The fighting around Lwów is taking a turn favourable to us; the 6th division of Budyonny's cavalry was broken up. In the area of Hrubieszów and Chełm the enemy's action has been halted. We took Brest. Action towards Bielsk - Białystok under way. Our troops hold the line Siemiatycze - Granne - Małkinia, Brok, […], Pułtusk. The 2nd, 8th, 10th and 17th Soviet divisions were broken up(?). General Skierski has so far taken 10,000 prisoners, 32 guns and 112 machine guns.

## 37907, 23 Aug 1920, circular; Gdańsk, 640/6:57-58

*Polish.* Generał Sikorski rozbił 51-go dywizję bolszewicką, zabierając dalszych 10 tysięcy jeńców, sztab, 17 dział, dużą siłę taborów. Otoczony 3-go korpus jazdy sowieckiej stara się przebić na północ. Dotychczas wzięto już przeszło […] tysięcy jeńców, 200 dział i tysiąc k. maszyn. Po zajęciu Bielska posuwamy się na Białystok. Akcja na Ostrołękę i Łomżę rozwija się pomyślnie. Linja Mława - Działdowo w naszym ręku(?). Atak bolszewików na Brześć odparto. W pomyślnej kontrakcji zajęliśmy Hrubieszów, Dubienkę i Opalin. Kontrofensywa nasza na północ i wschód od Lwowa zmusiła(?) bolszewików do odwrotu, Budienny się [cofa] za Bug.

*English.* General Sikorski broke the 51st Bolshevik division, taking a further 10,000 prisoners, its staff, 17 guns and a great deal of transport. The encircled 3rd Soviet cavalry corps is trying to break through northward. Over […] thousand prisoners, 200 guns and a thousand machine guns have been taken so far. After taking Bielsk we are moving on Białystok. The action towards Ostrołęka and Łomża is developing favourably. The line Mława - Działdowo is in our hands(?). A Bolshevik attack on Brest was beaten off. In a successful counter-action we took Hrubieszów, Dubienka and Opalin. Our counter-offensive north and east of Lwów forced the Bolsheviks to retreat; Budyonny is [withdrawing] behind the Bug.

*Note: the code gives 2387 "piechot" where 2383 "zaję" is meant (one digit).*

## 38308, 24 Aug 1920, circular; Gdańsk, 640/6:59-60

*Polish.* Siła jeńców i zdobycz stale się wzmaga. Białystok zdobyty. Na froncie północnym likwidacja otoczonych oddziałów bolszewickich postępuje pomyślnie, akcja nasza rozwija się w kierun[…]ach na: Ostrołęka - Kolno, Łomża, Myszyniec, Chorzele. Ostatnie już zajęto. Rozbitki 3 korpusu jazdy bezskutecznie usiłują przebić się w kierunku na wschód i północ. Na całym froncie wojska bolszewickie cofają się w […] […].

*English.* The number of prisoners and the booty keep growing. Białystok captured. On the northern front the clearing up of the encircled Bolshevik units is going well; our action is developing towards Ostrołęka - Kolno, Łomża, Myszyniec, Chorzele. The last [named] already taken. The remnants of the 3rd cavalry corps are trying in vain to break through eastward and northward. Along the whole front the Bolshevik troops are falling back in […].

## 36140a, 24 Aug 1920, military attaché, Paris, 640/6:39

*Polish.* Na tamt. nr 1[…]/P. 1[…]. Warunki podane pod E.W./2 nr 311[…]/2 w porozumieniu z odnośnemi m.s-mi zmienia się następująco: uzupeł. 3. Rząd polski wypłacać będzie oficerom zwyczajny żołd francuski oraz dodatek na ekwipunek w wysokości 600 franków, żołnierzom […] żołd 20 cent., i podoficerom 25 f. dziennie. Prosi rząd francuski, gdyż […] by wypłaty na żołd, dodatek na ekwipunek i utrzymanie na ziemi francuskiej i podczas transportu przeprowadzał rząd Francji w fr[…]ach na konto rządu polskiego, a to wskutek trudności technicznych […]nia pieniędzy i brak waluty francuskiej, i by rząd fr. kredytował tę sumę […] żołd, awans na ekwipunek, utrzymanie i drobniejsze koszta, o ile możności i na prawa(?) wraz z ustalić się mającemi odsetkami. Beta bez uwzględnienia tej prośby rząd polski nie byłby w stanie […] wypłatę względnie ustalić tak dogodnych warunków żołdu. Poseł nasz podpisze powyższe zobowiązanie rządu polskiego, a następnie list dłużny. Po przybyciu oddziałów na terytorjum polskie wypłata żołdu i utrzymania ich następuje przez rząd polski w markach polskich według kursu co 10 dni ustalanego. Biga uzupeł. 6. Rząd polski zobowiązuje się wypłacać zapomogi dla inwalidów i pensje dla rodzin poległych(?) według prawa francuskiego. Całą sprawę formowania, a więc i werbunku, przeznaczyć rządowi francuskiemu […], dając, o ile by ten ze względów politycznych żądał, tylko swoją […]ę. […] jeżeliby nie dało się wystawić […] 4 pułków jazdy(?), w […]cie wystawić […] […] można, resztę zeta tem […]owym, który się […] żołnierzem polskim. Eskadry lotnicze o ile możności w […]cie. Wszystkie drobne sprawy załatwiać […]ie. Depeszować, czy(?) pierwsze oddziały będą gotowe.

*English.* Re yours no. 1[…]/P. The terms given under E.W./2 no. 311[…]/2 are changed, in agreement with the ministries(?) concerned, as follows. Supplement to 3: the Polish government will pay officers the ordinary French pay and a kit allowance of 600 francs, soldiers […] pay of 20 centimes and non-commissioned officers 25 f. a day. It asks the French government that payments for pay, kit allowance and keep on French soil and during transport be made by the French government in francs on the Polish government's account, because of the technical difficulties of [sending] money and the lack of French currency, and that the French government credit this sum, with interest to be fixed. [Key word BETA] Unless this request is granted, the Polish government would not be able to […] payment or fix such favourable terms of pay. Our envoy will sign the above undertaking of the Polish government, and afterwards a note of debt. After the units reach Polish territory, their pay and keep will be paid by the Polish government in Polish marks at a rate fixed every ten days. [Key word BIGA] Supplement to 6: the Polish government undertakes to pay relief to invalids and pensions to the families of the fallen(?) according to French law. The whole matter of forming the units, and so of recruiting too, to be left to the French government, giving, should it so demand for political reasons, only our […]. If 4 cavalry regiments could not be raised […]. [Key word ZETA] […] Air squadrons as far as possible in […]. Settle all minor matters [on the spot]. Telegraph when(?) the first detachments will be ready.

## 40718, 5 Sep 1920, circular; Gdańsk, 640/6:129-130

*Polish.* Istnieje pewna […] współdziałania niemiecko-litewsko-bolszewickiego. [Na] północ od Włodawy i na zachód od Hrubieszowa ataki przeciwnika odparto. Na reszcie frontu bez zmian. Na wschód od linji Suwałki - Augustów wojska litewskie, bez żadnego z naszej strony powodu, rozpoczęły przeciw nam akcję zaczepną. Duże oddziały bolszewickie przechodzą z będzie(!) przez Litwę do bolszewików.

*English.* There is a certain […] of German-Lithuanian-Bolshevik cooperation. North of Włodawa and west of Hrubieszów the enemy's attacks were beaten off. No change on the rest of the front. East of the line Suwałki - Augustów Lithuanian troops, without any cause from our side, opened offensive action against us. Large Bolshevik detachments are crossing from […] through Lithuania to the Bolsheviks.

*Note: "z będzie" (0099) is what both copies have; the sense wants "from Germany" or the like, so an encoding slip.*

## 43057, 25 Sep 1920, military attaché, Paris, 640/7:88

*Polish.* Kupić i przysłać najbliższym kurjerem "Marconi's […]eless almanac", najnowsze wydanie.

*English.* Buy and send by the next courier "Marconi's [wir]eless almanac", latest edition.

## 44064, 25-26 Sep 1920, circular; long form to Paris, London, Vienna, Budapest, 640/7:91, 95, 97

*Polish.* Jazda nasza zajęła Szepetówkę. Sforsowaliśmy kanał Dniepr-Bug. Zajęliśmy Berezę [Kartu]ską - Różanę. Kuźnica przejściowo została opuszczona. Dalsze ataki bolszewików w rejonie Brzostowicy odparto. W kontrakcji złamaliśmy opór nieprzyjaciela, który wycofuje się na wschód. Zajęliśmy Indurę. Przekraczamy Niemen pod Hożą. W akcji przez Druskieniki zajęliśmy Porzecze, biorąc jeńców: bolszewików i Litwinów oraz zdobycz. [key word] Naczdow posiada wiadomości, że Anglja rozpoczęła rokowania z dalej nieznanemi przedstawicielami ukraińskiemi. Należy tej sprawie poświęcić baczną uwagę i zbadać, czy oraz z jakiemi kołami ukraińskiemi […] […]. O wynikach donieść telegraficznie […].

*English.* Our cavalry took Szepetówka. We forced the Dnieper-Bug canal. We took Bereza [Kartu]ska - Różana. Kuźnica was given up for a time. Further Bolshevik attacks near Brzostowica were beaten off. In a counter-action we broke the resistance of the enemy, who is withdrawing east. We took Indura. We are crossing the Niemen at Hoża. In an action through Druskieniki we took Porzecze, capturing Bolshevik and Lithuanian prisoners and booty. [Key word, then the part only the long form has:] The High Command has information that England has begun talks with Ukrainian representatives not further known. Close attention is to be given to this matter, and it is to be found out whether and with which Ukrainian circles [the talks are held]. Report the results by telegraph […].

## 44113, 29 Sep 1920, circular; Gdańsk, 640/7:111-112

*Polish.* Zajęliśmy Płoskirów - Korzec - Sarny, […]. W Janowie wzięto sztab sowieckiej 55. i 57. i dużą zdobycz. Zbliżamy się do linji Szczary, atakujemy Lidę […].

*English.* We took Płoskirów - Korzec - Sarny, […]. At Janów the staffs of the Soviet 55th and 57th [divisions] and large booty were taken. We are nearing the line of the Szczara and attacking Lida […].

## 44113r, supplement to Riga, 640/7:112

*Polish.* Od sekcji szyfrowej: do korespondencji z ministerstwem wojsk. używać szyfru "ST 1[…]1" ze znakiem 50.

*English.* From the cipher section: for correspondence with the War Ministry use the cipher "ST 1[…]1" with the sign 50.

## 44113s, supplement to Sevastopol, 640/7:112

*Polish.* Od sekcji szyfrowej: szyfr "ST 1" ze znakiem 11 zniszczyć! Do korespondencji z naczdow używać szyfru specjalnego "ST […]ie 201" ze wskaźnikiem 30.

*English.* From the cipher section: destroy the cipher "ST 1" with the sign 11! For correspondence with the High Command use the special cipher "ST […] 201" with the indicator 30.

## 44131, 29 Sep 1920, Gen. Kuliński, Polish peace delegation, Riga; Starzewski, 640/7:115

*Polish.* Na południu zajęliśmy Bar - Latyczów - Starokonstantynów. Na Horyniu nieprzyjaciel stawia opór. Zdobyliśmy Pińsk od południa, biorąc 3000 jeńców, sztab 2 armji sowieckiej, 100 kulomiotów, 400 wagonów i [inną] zdobycz. Zajęliśmy Grodno i osiągnęliśmy linję Szczary. Nieprzyjaciel w zupełnym odwrocie, nasz oddział wypadowy zajął Lidę. Zawiadomić Dąbskiego, że w najbliższych dniach [wy]jedzie kurjer z nowemi i ostatecznemi naszemi [warunka]mi granicznemi.

*English.* In the south we took Bar - Latyczów - Starokonstantynów. On the Horyń the enemy is resisting. We took Pińsk from the south, capturing 3,000 prisoners, the staff of the Soviet 2nd [sic; communiqué: 4th] army, 100 machine guns, 400 wagons and [other] booty. We took Grodno and reached the line of the Szczara. The enemy is in full retreat; our raiding detachment took Lida. Inform Dąbski that in the next few days a courier will [leave] with our new and final frontier [terms].

## 44132, 30 Sep 1920, circular; Gdańsk, 640/7:116-117

*Polish.* Ukraińcy zajęli Bar - Latyczów - Starokonstantynów. Zdobyliśmy Pińsk, biorąc 3000 jeńców, sztab 2 bolszewickiej, 100 karabinów maszyn. oraz(?) ogromną siłę taboru i amunicji. Zajęliśmy Grodno i osiągnęliśmy linję Szczary. Nieprzyjaciel w zupełnym odwrocie. Nasz oddział wypadowy zajął Lidę […].

*English.* The Ukrainians took Bar - Latyczów - Starokonstantynów. We took Pińsk, capturing 3,000 prisoners, the staff of the 2nd Bolshevik [army], 100 machine guns and a huge quantity of transport and ammunition. We took Grodno and reached the line of the Szczara. The enemy is in full retreat. Our raiding detachment took Lida […].

## 44154, 30 Sep 1920, Gen. Kuliński, Riga; Rozwadowski, 640/7:120

*Polish.* Ukraińcy zajęli Deraźnię. Nasze wojska zajęły Zwiahel. Budienny cofa się na Berdyczów. Zajęliśmy Baranowicze, pod Lidą rozbiliśmy(?) 3. armję bolszewicką i wzięliśmy 12 tysięcy jeńców i 50 dział […].

*English.* The Ukrainians took Deraźnia. Our troops took Zwiahel. Budyonny is withdrawing on Berdyczów. We took Baranowicze; at Lida we routed(?) the 3rd Bolshevik army and took 12,000 prisoners and 50 guns […].

## 44153, 1 Oct 1920, attachés abroad, 640/3:54

*Polish.* Nasze wojska zajęły Zwiahel, Ukraińcy Deraźnię. Zajęliśmy również Baranowdo(!). Pod Lidą rozbiliśmy(?) 3-go armję bolszewicką i wzięliśmy 12 tysięcy jeńców i 50 dział.

*English.* Our troops took Zwiahel, the Ukrainians Deraźnia. We also took Baranowicze. At Lida we routed(?) the 3rd Bolshevik army and took 12,000 prisoners and 50 guns.

## 45536, 3 Oct 1920, attachés abroad, 640/3:53

*Polish.* Zajęliśmy Nowogródek, zbliżamy się do Miru. Zdobycz w Baranowiczach: 36 karabin. maszyn. i tysiąc jeńców. Na wschód od Pińska wzięto 2000(?) jeńców i 6 dział, na południu bez zmian. Rokowania z Litwinami rozpoczęte w Suwałkach doprowadziły już 1. października bolszewicy(!) zawiesza(!) broni na tym froncie.

*English.* We took Nowogródek and are nearing Mir. Booty at Baranowicze: 36 machine guns and a thousand prisoners. East of Pińsk 2,000(?) prisoners and 6 guns were taken; no change in the south. The talks with the Lithuanians begun at Suwałki led already on 1 October to a suspension of arms on that front.

*Note: the groups give "październik - a - bolszewicy - zawiesz - a - broni"; one expects "do zawieszenia broni".*

## 45998, 8 Oct 1920, Stockholm, Copenhagen, London and others, 640/3:50

*Polish.* W walce na wschód od Zwiahla wzięliśmy 600 jeńców. Na północy zajęliśmy Kojdanów i zbliżamy się do Mołodeczna.

*English.* In a fight east of Zwiahel we took 600 prisoners. In the north we took Kojdanów and are nearing Mołodeczno.

## 50285, 2 Nov 1920, attachés in 15 capitals; Kuliński, 640/1:121

*Polish.* Poniższy rozkaz m.s. front(!) oddział 2 nr 43[…]-go og. […]./[…] z 14 1 przesyła się do ścisłego wykonania: anuluje się rozkaz m.s. wojsk oddział 1 sztabu nr […]04/[…] z 29 lipca 1920. Przyjmowanie kontraktowo do wojska polskiego oficerów obcych może być przeprowadzane(?) w dalszym ciągu jedynie na mocy rozkazów m.s. wojskowych 17[…]/W.M. 20 z 15 września 19 r. 2253/N z 8 października 20 r., podanych ogólnikiem naczdow 12[…]5[…]2, dopiero po otrzymaniu zgody m.s. wojsk. na skutek wysłanych uprzednio m. wojsk. dokumentów niewątpliwie wystarczających. LIBAMENTUM Co do oficerów rezerwowych armji francuskiej utrzymuje się w mocy rozkaz […]02/2 m.m. 19 z 24 października 19 r., zabrania się pod osobistą pieniężną odpowiedzialnością wydawanie jakichkolwiek zaliczek na podróż, którą oficerowie obcy winni odbywać na własny koszt.

*English.* The following order of the War Ministry, Section II no. 43[…], of 14 […] is forwarded for strict execution: the order of the War Ministry, Section I of the Staff, no. […]04/[…] of 29 July 1920 is cancelled. The taking of foreign officers into the Polish army by contract may go on only under the orders of the War Ministry 17[…]/W.M.20 of 15 September 1919 and 2253/N of 8 October 1920, given in the High Command's circular 12[…], and only after the consent of the War Ministry has been received on the strength of undoubtedly sufficient documents sent to it beforehand. [Key word LIBAMENTUM] As to reserve officers of the French army, the order […]02/2 M.M.19 of 24 October 1919 stays in force; it is forbidden, under personal financial responsibility, to issue any advances for the journey, which foreign officers must make at their own cost.
