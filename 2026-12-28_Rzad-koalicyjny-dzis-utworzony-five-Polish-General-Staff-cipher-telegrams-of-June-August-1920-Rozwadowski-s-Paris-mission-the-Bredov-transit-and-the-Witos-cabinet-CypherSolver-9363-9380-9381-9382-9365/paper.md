---
title: "\"Rząd koalicyjny dziś utworzony\": five Polish General Staff cipher telegrams of June–August 1920 to Paris, Bucharest and the military attachés (the end of Rozwadowski's Paris mission, the Bredov transit through Romania, the Witos cabinet and the front), read with a known key (CAW-WBH I.301.8.640/5, pp. 53–88; old CypherSolver catalogue 9363, 9380, 9382, 9381, 9365)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 28 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

The five cipher telegrams studied here were sent by the Polish Supreme Command (Naczelne Dowództwo WP, Sztab Generalny) between 28 June and 3 August 1920. The typed office copies are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.640, part 5, PDF pp. 53–88). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`).

* **9382** (tape 27307, Sz. 26363/II, 28 June, to the military attaché in Bucharest): with Lieutenant Han, find out whether Romania will lend rolling stock to carry General Bredov's men from the frontier to the port; failing trains, 4 locomotives to Galați; failing that, the Poles will carry them by their own means; the first train can leave on the […]th of July; arrange with Wrangel that his ships meet the trains; an answer on men, arms and ammunition will follow.
* **9363** (31807, Sz. 31737/II, 24 July, to the Polish military mission in Paris): General Rozwadowski, two days after becoming chief of the General Staff, winds up the mission; military-political business in France passes for now to Captain Dow[…], "strictly according to the legation's instructions", while Captain Morstin and Lieutenant Zaleski stay on as liaison officers with Marshal Foch.
* **9380** (30898, Sz. 31748/II, 26 July, to Paris, 17 posts and Gdańsk): the war report of 24–26 July (Susk taken, the Bolshevik 131st brigade routed, the front broken on the Niemen); the Soviet government has accepted the armistice proposal; "Rząd koalicyjny dziś utworzony": Witos premier, Daszyński deputy, Skulski, Sapieha for foreign affairs, Grabski.
* **9381** (31842, Sz. 31781/II, 27 July, to Paris, 17 posts and Gdańsk): the Bolsheviks take Kuźnica, cross the Zbrucz near Podwołoczyska and reach the "Clemenceau line"; the front from the Sokołda through Świsłocz, Nowy Dwór and the Jasiołda to the Styr and the Seret; an armistice is possible, the Reds ask for 30 July.
* **9365** (31832, Sz. 33520/II, 3 August, to the mission in Paris): refers back to 9363 ("nr 31807/2"): Morstin and Zaleski liaison with Foch; keep in constant touch with the envoy.

Of 577 code units in the five texts, 411 (71.2%) read with values of grade A or B in the published key. With values from the author's companion readings of the same code and with grade-C key entries that fit every use here, 483 (83.7%); with the new values of grades A and B set out here, 527 (91.3%); and with new values that rest on one place only but are fixed by the word or by a known name (grade S), 543 (94.1%). By text, in the last column: 9363 94.9%, 9380 96.1%, 9382 94.4%, 9381 91.5%, 9365 90.7%. `check.py` recounts every figure.

**Status.** These are not first decipherments. The key is not mine, and CypherSolver has shown rough machine look-ups of these pages, made from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`). Those look-ups fit one digit order to each page; three of the five telegrams change order part-way, so they read only the first stretch. The war news in 9380 and 9381 is in print: the daily press communiqués of 24–28 July 1920 report the same events, partly in the same words (Pomarański 1920, nos. 605–609). As far as checked, no full text of these cipher telegrams has been published. The claim is only that: **the first full published texts of the five telegrams, as far as checked, read with a known key.**

# 1. The documents

| No. | Register (tape / Sz.) | Date (1920) | To | PDF pp. | Indicator | Units |
|----|--------|-----|----------------|----------|------|---:|
| 9382 | 27307 / 26363/II | 28 Jun | military attaché, Bucharest | 61 | 5638 | 195 |
| 9363 | 31807 / 31737/II | 24 Jul | military mission, Paris | 53 | 4085 | 79 |
| 9380 | 30898 / 31748/II | 26 Jul | Paris, 17 posts (p. 58); Gdańsk (p. 59) | 58, 59 | 1144 | 154 |
| 9381 | 31842 / 31781/II | 27 Jul | Capt. Morstin, Paris, 17 posts (p. 65); Gdańsk (p. 66) | 65, 66 | 1121 | 106 |
| 9365 | 31832 / 33520/II | 3 Aug | military mission, Paris | 88 | 4086 | 43 |

Each page was transcribed twice from the scan at full size. The two copies of 9380 (pp. 58 and 59) and of 9381 (pp. 65 and 66) agree group for group. Four groups of 9363 are overtyped and one of 9382 has a struck first figure; in each case the figure typed last is read (list in `transcriptions.txt`). One group of 9365 has lost a figure to a punch hole. No archive image is reproduced.

**Key changes.** Three telegrams change their digit order part-way. The clerk spells a short word in the old order and then types a group of one repeated figure: (ce)-sa-r 6666 in 9380; g-[…]-ia 8888 in 9381; (lo)-t-o-s 8888 and la-cu-na 2222 in 9382. The text after the group fits another order. In 9382 the order after *lotos* is the one that the same word announces in another of the author's companion readings of this code (batch 8), so the word names the next order. The spelled word and the repeated group are left out of every count.

# 2. Method and controls

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten figures are replaced by a permutation (Vander Galien's model). For each stretch between key changes all 3,628,800 permutations were scored with `fit.py` of the CypherSolver target, without plaintext. The target's rule asks for a margin of at least 12 over the next different order and a score at least 15 above the best of ten copies with the figures shuffled inside each group. As a second control, 2,000 random orders were applied and the units with a grade A/B value counted.

| Stretch | Groups | Digit order | Margin | Above null | Key A/B hits | Random orders: max of 2,000 |
|---|---:|---|---:|---:|---:|---:|
| 9363 | 79 | 7548023961 | 110.4 | 161.4 | 53 | 22 |
| 9380 (1) | 64 | 6054273918 | 112.8 | 157.4 | 51 | 18 |
| 9380 (2) | 90 | 0689413752 | 131.5 | 171.0 | 63 | 25 |
| 9382 (1) | 56 | 1705983246 | 79.4 | 147.8 | 44 | 18 |
| 9382 (2) | 68 | 1608742395 | 104.5 | 159.0 | 51 | 24 |
| 9382 (3) | 71 | 0365912748 | 113.8 | 170.8 | 53 | 23 |
| 9381 (1) | 45 | 5928417063 | 49.7 | 67.0 | 32 | 13 |
| 9381 (2) | 61 | 4829375061 | 92.6 | 109.8 | 39 | 19 |
| 9365 | 42 | 7802391564 | 59.6 | 59.9 | 25 | 14 |

(Order: the code figure for cipher 0, 1, … 9.) Every stretch passes, and in each the search over all orders returns the order used. Two orders recur elsewhere in the same volume: 0689413752 (9380, after *cesar*) opens telegram 33389 of 3 August (p. 89), and 7802391564 (9365, 3 August) is the order of telegram 32576/II of the same day (p. 94).

**Counting.** A unit counts as read, column by column: (1) if its key value is grade A or B; (2) also if it has a value from a companion reading of this code, a value proposed by agp1p7, or a key value of grade C that fits every use here; (3) also if it has a new value that makes sense in at least two independent places (A) or in one other place, or is fixed by a crib (B; the cribs are the Bucharest replies and the printed communiqués described below); (4) also if it has a new value that rests on this text only but is forced by the word or a known fact (S: *Dasz*-yński, *Sku*-lski, *Sap*-ieha, *Mor*-stin, *Foch*). The one punch-hole group of 9365 (326? = code 201x) is counted with B: of the ten candidates only 2010, the key's *i*, fits (*Zalesk-i*). Conjectures are shown in the texts but never counted.

| Text | Units | Key A/B | + companion, key C | + new A/B | + new S | Unread |
|---|---:|---:|---:|---:|---:|---:|
| 9363 | 79 | 53 (67.1%) | 66 (83.5%) | 71 (89.9%) | 75 (94.9%) | 4 |
| 9380 | 154 | 114 (74.0%) | 134 (87.0%) | 143 (92.9%) | 148 (96.1%) | 6 |
| 9382 | 195 | 148 (75.9%) | 164 (84.1%) | 180 (92.3%) | 184 (94.4%) | 11 |
| 9381 | 106 | 71 (67.0%) | 87 (82.1%) | 94 (88.7%) | 97 (91.5%) | 9 |
| 9365 | 43 | 25 (58.1%) | 32 (74.4%) | 39 (90.7%) | 39 (90.7%) | 4 |
| All | 577 | 411 (71.2%) | 483 (83.7%) | 527 (91.3%) | 543 (94.1%) | 34 |

Only the column "Key A/B" rests on values already published by others; the rest are proposals and are listed with their evidence in `values.tsv`.

# 3. Texts

{ } = value new here; […] = unread; [x?] = conjecture, not counted; ‖ = key change. Values from the published key, from companion readings and accepted grade-C entries are not marked (`check.py` prints the basis of every unit). Endings that the code leaves out are supplied without a mark.

**9382, 28 June, to Bucharest.** *W związku z porucznikiem […] Hanem wspólnie zbadać, czy Rumunja nie będzie {skłonn}ą do […]owania [przynajmniej?] pewnej części potrzebnego taboru dla transportu Bredowców od granicy do portu. Byłoby {bardzo} pożądane. ‖ Jeżeli w żaden sposób nie {da} się {uzyskać} odpowiednich pociągów, wówczas konieczne […] jest {wydost}anie 4 {parowoz}ów od granicy do {Galac}u […], w terminach, które będą wskazane {następnie}. W razie niemożliwości {uzyska}nia pociągów Bredow{cy} {przewiez}ieni będą środ{kami} naszemi. ‖ {Pierwsz}y pociąg […] może [2 or 5?]-go lipca, {kierując} się do granicy względnie do portu; [następne?] odchodzić będą w […]ach d[…]ych. Proszę porozumi{eć} się z W{ran}glem celem korespondencji {statk}ów z pociągami. W sprawie sił i broni i {amunicj}i odpowiedź wysłana będzie {wkrótce}.*

"Together with Lieutenant […] Han, find out whether Romania would be willing to [lend?] at least part of the rolling stock needed to carry Bredov's men from the frontier to the port. Very desirable. If suitable trains cannot be had at all, 4 locomotives must be obtained from the frontier to Galați […], on dates to be given later. If trains cannot be had, Bredov's men will be carried by our own means. The first train can [leave?] on the [2nd or 5th] of July, going to the frontier or on to the port; [the next ones?] will leave at […] intervals. Please arrange with Wrangel that the ships connect with the trains. On men, arms and ammunition an answer will be sent shortly."

Two documents in the Piłsudski Institute of America confirm the context and served as cribs. On 21 June the Polish minister in Bucharest reported that Romania agreed to the transit of 10,000 of Bredov's men from Poland to Galați and that arms and ammunition could travel separately (file 701-002-025-007). On 29 June the attaché, Major Gorka, answered "Nr. 27307/II z dn. 28/VI", that is this telegram, which he found partly unclear: Lieutenant Han had not arrived, locomotives were hard to get, the connection of trains with ships was already arranged, and Bredov's men would board General Wrangel's ships at Galați (file 701-002-025-036). The values *parowoz*, *wydost*, *Galac*, *statk* and *amunicj* are graded B on these grounds. The day of the first train is unit 2308, which two companion readings render as 2 and as 5.

**9363, 24 July, to the military mission in Paris.** *Zwijając [moją?] misję, dziękuję {serdecz}nie generałowi za zastępstwo i proszę, aby zechciał zarzą{dzić}: wszystkie sprawy wojskowo-polityczne we Francji załatw{iać} ma na razie kapitan Do-w[…] ściśle {według} wskazań posel[stwa]; {natomiast} kapitan {Mor}stin i porucznik Zaleski zostają nadal {oficerami} łącznik{owymi} [oraz?] przy marszałku {Foch}u. Rozwadow[ski].*

"Winding up [my] mission, I thank the General warmly for standing in and ask him to order: all military-political matters in France are for now to be handled by Captain Dow[…] strictly according to the instructions of the legation; Captain Morstin and Lieutenant Zaleski, however, stay on as liaison officers [also?] with Marshal Foch. Rozwadowski."

Rozwadowski had headed the Polish military mission in Paris and became chief of the General Staff on 22 July 1920. The unit after *Do-w* (6865, also in 9365) is unread; *do w[…]* "for […]" is also possible.

**9380, 26 July, to Paris, the posts and Gdańsk.** *Ataki na linji Zbrucza odparto. Akcja nasza na zachód od Dubna doprowadziła do [rozbic?]ia części […]-go [korpusu?] sowieckiego i 14 dywizji jazdy. Wypadem zajęliśmy {Sus}k, rozbija{jąc} 131 brygadę bolszewicką. Zdobyto {baterj}ę, tabory, {przeszło} 20 k.m., […]ję i jeńców. ‖ Nieprzyjaciel cofa się w {popłoch}u. Ataki bolszewickie na linji kanału Ogińskiego odparto. Na linji Niemna {przerwani}e naszego frontu. Rząd sowietów zgodził się na {propozycj}ę rozejmu. Rząd koalicyjny dziś utworzony: premjer Witos, zastępca {Dasz}yński, {Sku}lski, zagranicznych {Sap}ieha {i} Grabski. […]e oddziały armji ochotniczej od{chodz}ą na front. […]ar ochot. postępuje.*

"Attacks on the Zbrucz line were repulsed. Our action west of Dubno led to the [destruction?] of part of the Soviet […]th [corps?] and the 14th Cavalry Division. In a raid we took Susk, routing the Bolshevik 131st brigade. A battery, wagons, over 20 machine guns, […] and prisoners were captured. The enemy is falling back in panic. Bolshevik attacks on the line of the Ogiński canal were repulsed. On the Niemen line our front has been broken. The Soviet government has accepted the proposal of an armistice. A coalition government was formed today: Witos premier, Daszyński deputy, Skulski, [for] foreign [affairs] Sapieha, and Grabski. […] units of the volunteer army are leaving for the front. [Volunteer recruiting?] goes on."

The first part follows the communiqué of 24 July (no. 605) closely: Susk, the 131st brigade, the battery, "przeszło 20 karabinów maszynowych", the enemy falling back "w popłochu". The Witos cabinet was formed on 24 July 1920. The word *spraw* before *zagranicznych* is not in the cipher text.

**9381, 27 July, to Paris, the posts and Gdańsk.** *Na północy bolszewicy po {naszym} od{wro}cie zajęli […], {Kuźnic}ę, […]. Na południu pod Ka[…] i Podwołoczyskami przekroczyli Zbrucz. […]jąc Sokółkę, bo[lszewicy] [osiągnęli?] linję Clemenceau. ‖ Obecna linja frontu od północy: rzeki {Sokoł}da i […]a, m. Świ{sło}cz, m. Nowy Dwór, rz. {Jasi}ołda do […]ula – Nobel – Styr – {Seret}. Zawarcie rozejmu {możliw}e, {żąda}ne przez czerwonych na 30 lipca.*

"In the north, after our withdrawal, the Bolsheviks took […], Kuźnica and […]. In the south they crossed the Zbrucz near Ka[…] and Podwołoczyska. [Taking?] Sokółka, the Bolsheviks [reached?] the Clemenceau line. The present front from the north: the rivers Sokołda and […], Świsłocz, Nowy Dwór, the river Jasiołda to […] – Nobel – Styr – Seret. The conclusion of an armistice is possible; the Reds ask for it on 30 July."

The "Clemenceau line" is the Allied line of 8 December 1919, the basis of the "Curzon line" of July 1920. The communiqués of 25–28 July (nos. 606–609) give the same events: Kuźnica taken by the enemy, the Zbrucz crossed, fighting on the Sokołda, the Styr and the Seret. *Sokoł-*, *Seret* and *Kuźnic-* are graded B on these grounds.

**9365, 3 August, to the military mission in Paris.** *Na tamt. nr 56/m, {nr} 3{18}07/2: {Mor}stin i {Zal}esk{i} łącznikowi przy Fochu, do w[…] wojskow[…] […] przy […]. Z posłem {stał}y kont[akt] {utrzymyw}ać.*

"To your no. 56/m, [our] no. 31807/2: Morstin and Zaleski [are] liaison officers with Foch, for […] military […] with […]. Keep in constant touch with the envoy." The number 31807 is the tape number of 9363.

# 4. New values

`values.tsv` lists 58 new values (16 A, 26 B, 16 S; one of the B is the punch-hole group), 42 values from companion readings or from agp1p7, 23 grade-C key entries accepted here, and 10 conjectures that are not counted. Those most useful for other telegrams: *parowoz* 0472, *uzyskać* 7166, *przewiez* 0891, *kierunek* 1575, *bardzo* 1240, *amunicj* 9696, *wkrótce* 8175, *następnie* 8248, *propozycj* 2999, *natomiast* 7791, *serdeczn* 7089, *oficerami* 3807, *możliw* 3885, *przerwani* 1859, *popłoch* 4329, *baterj* 4316, *przeszło* 5270, *naszym* 9926 (the key's grade-C *linji* does not fit its uses), *kami* 2670, *żąda* 1704 (proposed with grade C by agp1p7; it fits in several independent places), *mor* 5482 (*Mor-st-in* also in a kodst1920b sheet), *Seret* 4684, *Sokoł-* 5057, *Kuźnic-* 6638. 8248 *następnie* could also be *później*; the sense is the same.

# 5. Search for earlier work

Checked on 28 December 2026, 09:07–09:58 UTC and again before publication, 10:10–10:24 UTC: CypherSolver at commits f16da9e and 361f4c7 (all files, by register and Sz. numbers and by runs of cipher groups; the `kodst1920` key and texts did not change between them), its issues and pull requests; the repositories of D. Oranchak, OrjanLax345, prinz-ai, KubaFracek, y22t19053 and NoAutopilot/cipher-lab; Zenodo (searches by register numbers, *Kod St*, the shelfmark, Bredov, Morstin, Rozwadowski); the AI Decipherment Register (full JSON); the Piłsudski Institute of America archives, fonds 701, by register and Sz. numbers; and web searches. The only earlier trace is CypherSolver's own OCR look-ups of the 13 December audit. Related telegrams already read in `kodst1920b` (on the Bredov transit) are other dispatches.

**Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich* II (1961) and III (1964); *Bitwa warszawska 13–28 VIII 1920. Dokumenty operacyjne* (1995–96); the repositories of a few other contributors. One of them may print a telegram or its draft.

# 6. Data and credits

The transcriptions, values and `check.py`, which recounts every figure above and re-runs the fit test, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926). The value 6184 *linja* and the first proposal of 1704 *żąda* are by agp1p7 (`research/kodst1920_key_proposals_2026-12`, pull request 3597). The values marked "companion reading" in `values.tsv` come from the author's other readings of this code in December 2026; the batch is given for each.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 5 (scan published by Wojskowe Biuro Historyczne, 2020).
* CypherSolver, targets `kodst1920`, `kodst1920b` and `research/audit_2026-12-13_kodst`, <https://github.com/dbourdeau/cyphersolver>.
* Piłsudski Institute of America, New York, archives, fonds 701, files 701-002-025-007 and 701-002-025-036 (Bucharest, 21 and 29 June 1920), <https://archiwa.pilsudski.org>.
* Pomarański, S. (ed.), *Pierwsza wojna polska (1918–1920)*, Warszawa: Główna Księgarnia Wojskowa, 1920, communiqués nos. 605–609 (24–28 July 1920); Jagiellonian Digital Library, <https://jbc.bj.uj.edu.pl/Content/367791>.
* Prizmic, M. V., five Polish General Staff cipher telegrams of 3–6 August 1920 (Kod St I), 2026 (companion reading of the same volume, pp. 89–106).
