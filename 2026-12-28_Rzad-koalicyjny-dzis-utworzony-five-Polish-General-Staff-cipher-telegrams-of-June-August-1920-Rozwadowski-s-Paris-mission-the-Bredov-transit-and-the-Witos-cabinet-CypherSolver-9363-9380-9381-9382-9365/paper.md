---
title: "\"Rząd koalicyjny dziś utworzony\": five Polish General Staff cipher telegrams of June–August 1920 to Paris, Bucharest and the military attachés (the end of Rozwadowski's Paris mission, the Bredov transit through Romania, the Witos cabinet and the front), read with a known key (CAW-WBH I.301.8.640/5, pp. 53–88; old CypherSolver catalogue 9363, 9380, 9382, 9381, 9365)"
author: "Mark Vladimir Prizmic"
date: "1 January 2027 · working paper, version 4"
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

The five cipher telegrams studied here were sent by the Polish Supreme Command (Naczelne Dowództwo WP, Sztab Generalny) between 28 June and 3 August 1920. The typed office copies are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.640, part 5, PDF pp. 53–88). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`).

* **9382** (tape 27307, Sz. 26363/II, 28 June, to the military attaché in Bucharest): with Lieutenant Han, find out whether Romania will lend rolling stock to carry General Bredov's men from the frontier to the port; failing trains, 4 locomotives to Galați; failing that, the Poles will carry them by their own means; the first train can leave for the frontier on 5 July; arrange with Wrangel that his ships meet the trains; an answer on men, arms and ammunition will follow.
* **9363** (31807, Sz. 31737/II, 24 July, to the Polish military mission in Paris): General Rozwadowski, two days after becoming chief of the General Staff, winds up the mission; military-political business in France passes for now to Captain Dow[…], "strictly according to the legation's instructions", while Captain Morstin and Lieutenant Zaleski stay on as liaison officers with Marshal Foch.
* **9380** (30898, Sz. 31748/II, 26 July, to Paris, 17 posts and Gdańsk): the war report of 24–26 July (Susk taken, the Bolshevik 131st brigade routed, the front broken on the Niemen); the Soviet government has accepted the armistice proposal; "Rząd koalicyjny dziś utworzony": Witos premier, Daszyński deputy, Skulski, Sapieha for foreign affairs, Grabski.
* **9381** (31842, Sz. 31781/II, 27 July, to Paris, 17 posts and Gdańsk): the Bolsheviks take Kuźnica, Sokółka and Pińsk, cross the Zbrucz near Podwołoczyska and [cross] the "Clemenceau line"; the front from the Sokołda through Świsłocz, Nowy Dwór and the Jasiołda to the Styr and the Seret; an armistice is possible, proposed by the Reds for 30 July.
* **9365** (31832, Sz. 33520/II, 3 August, to the mission in Paris): refers back to 9363 ("nr 31807/2"): Morstin and Zaleski liaison with Foch; keep in constant touch with the envoy.

Of 577 code units in the five texts, 409 (70.9%) read with values of grade A or B in the published key. With values from the author's companion readings of the same code and with grade-C key entries that fit every use here, 479 (83.0%); with the new values of grades A and B set out here, 543 (94.1%); and with new values that rest on one place only but are fixed by the word or by a known name (grade S), 559 (96.9%). By text, in the last column: 9363 97.5%, 9380 96.8%, 9382 97.4%, 9381 97.2%, 9365 93.0%. `check.py` recounts every figure.

**Changes in version 2.** Values settled in telegrams read since version 1 correct five words and fill sixteen open places. In 9381 the armistice is *proponowane przez czerwonych* ("proposed by the Reds"), not *żądane* ("asked for"): unit 1704 is *proponowa-*, as *za-proponowa-li* in 9463 and *za-proponowa-n* in 9235 show. In 9380 the Soviet unit west of Dubno is a division (*dywizji*, 5755), not a corps. In 9382 the 4 locomotives are to be obtained (*uzyskanie*, 0583; version 1: *wydostanie*), the opening words are *w porozumieniu z* ("in agreement with", 1487; key: *związku*), Bredov's men are carried by our *own* means (*własnemi*, 5937; version 1: *naszemi*), and the first train is dated: 5 July (2308). Newly read are *bezpośrednio* and the end of *Rozwadowskiego* in 9363, *ofiarowania*, *następnie*, *-dniowych* in 9382, *Sokółkę*, *Pińsk*, *zajmując* in 9381, *delegac-* in 9365. The word *spraw*, which version 1 said was missing before *zagranicznych*, is there: unit 1562 is the whole phrase *spraw zagranicznych*. In 9381 the verb before "the Clemenceau line" is now read *przekroczyli* ("crossed"); version 1 had [*osiągnęli?*]. The digit orders and transcriptions are unchanged.

**Change in version 4.** The note on priority is corrected. Version 3 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 3.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:50 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9363 (28 December, 14:03 UTC). For 9365, 9380 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication. For 9381, 9382 they give no date.

**Status.** These are not first decipherments. The key is not mine, and CypherSolver has shown rough machine look-ups of these pages, made from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`). Those look-ups fit one digit order to each page; three of the five telegrams change order part-way, so they read only the first stretch. The war news in 9380 and 9381 is in print: the daily press communiqués of 24–28 July 1920 report the same events, partly in the same words (Pomarański 1920, nos. 605–609). As far as checked, no full text of these cipher telegrams was found. The claim is only that: **full texts of the five telegrams, read with a known key.**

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

**Counting.** A unit counts as read, column by column: (1) if its key value is grade A or B; (2) also if it has a value from a companion reading of this code, a value proposed by agp1p7, or a key value of grade C that fits every use here; (3) also if it has a new value that makes sense in at least two independent places (A) or in one other place, or is fixed by a crib (B; the cribs are the Bucharest replies and the printed communiqués described below); (4) also if it has a new value that rests on this text only but is forced by the word or a known fact (S: *Dasz*-yński, *Sku*-lski, *Sap*-ieha, *Mor*-stin, *Foch*). Where a value listed in `values.tsv` differs from the key's (1487 *porozumieniu*, key *związku*; 5716 *-ej*, key *-e*), the listed value is used and counted under (3). The one punch-hole group of 9365 (326? = code 201x) is counted with B: of the ten candidates only 2010, the key's *i*, fits (*Zalesk-i*). Conjectures are shown in the texts but never counted.

| Text | Units | Key A/B | + companion, key C | + new A/B | + new S | Unread |
|---|---:|---:|---:|---:|---:|---:|
| 9363 | 79 | 53 (67.1%) | 66 (83.5%) | 73 (92.4%) | 77 (97.5%) | 2 |
| 9380 | 154 | 113 (73.4%) | 132 (85.7%) | 144 (93.5%) | 149 (96.8%) | 5 |
| 9382 | 195 | 147 (75.4%) | 162 (83.1%) | 186 (95.4%) | 190 (97.4%) | 5 |
| 9381 | 106 | 71 (67.0%) | 87 (82.1%) | 100 (94.3%) | 103 (97.2%) | 3 |
| 9365 | 43 | 25 (58.1%) | 32 (74.4%) | 40 (93.0%) | 40 (93.0%) | 3 |
| All | 577 | 409 (70.9%) | 479 (83.0%) | 543 (94.1%) | 559 (96.9%) | 18 |

Only the column "Key A/B" rests on values already published by others; the rest are proposals and are listed with their evidence in `values.tsv`.

# 3. Texts

{ } = value new here; […] = unread; [x?] = conjecture, not counted; ‖ = key change. Values from the published key, from companion readings and accepted grade-C entries are not marked (`check.py` prints the basis of every unit). Endings that the code leaves out are supplied without a mark.

**9382, 28 June, to Bucharest.** *W {porozumieniu} z porucznikiem […] Hanem wspólnie zbadać, czy Rumunja nie będzie {skłonn}ą do {ofiar}owania [przynajmniej?] pewnej części potrzebnego taboru dla transportu Bredowców od granicy do portu. Byłoby {bardzo} pożądane. ‖ Jeżeli w żaden sposób nie {da} się {uzyskać} odpowiednich pociągów, wówczas konieczne jest {uzysk}anie 4 {parowoz}ów od granicy do {Galac}u, w terminach, które będą wskazane {następnie}. W razie niemożliwości {uzyska}nia pociągów Bredow{cy} {przewiez}ieni będą środ{kami} {własne}mi. ‖ {Pierwsz}y pociąg […] może {5}-go lipca, {kierując} się do granicy względnie do portu; {następnie} odchodzić będą w [odstęp]ach d[wu]{dniow}ych. Proszę porozumi{eć} się z W{ran}glem celem korespondencji {statk}ów z pociągami. W sprawie sił i broni i {amunicj}i odpowiedź wysłana będzie {wkrótce}.*

"In agreement with Lieutenant […] Han, find out together whether Romania would be willing to offer [at least] part of the rolling stock needed to carry Bredov's men from the frontier to the port. Very desirable. If suitable trains cannot be had at all, 4 locomotives must be obtained [to run] from the frontier to Galați, on dates to be given later. If trains cannot be had, Bredov's men will be carried by our own means. The first train can [leave] on 5 July, heading for the frontier or on to the port; after that they will leave at [two]-day [intervals]. Please arrange with Wrangel that the ships connect with the trains. On men, arms and ammunition an answer will be sent shortly."

Two documents in the Piłsudski Institute of America confirm the context and served as cribs. On 21 June the Polish minister in Bucharest reported that Romania agreed to the transit of 10,000 of Bredov's men from Poland to Galați and that arms and ammunition could travel separately (file 701-002-025-007). On 29 June the attaché, Major Gorka, answered "Nr. 27307/II z dn. 28/VI", that is this telegram, which he found partly unclear: Lieutenant Han had not arrived, locomotives were hard to get, the connection of trains with ships was already arranged, and Bredov's men would board General Wrangel's ships at Galați (file 701-002-025-036). The values *parowoz*, *Galac*, *statk* and *amunicj* are graded on these grounds. (Gorka's answer speaks of *wydostanie parowozów*; the unit itself, 0583, is *uzysk-*, as in *w razie niemożliwości uzyskania zgody*, 10112/II.) The day of the first train is unit 2308: it is 5 in 9296, where it numbers the fifth of eight points, and in 9461, "with its 5th division".

**9363, 24 July, to the military mission in Paris.** *Zwijając [moją?] misję, dziękuję {serdecz}nie generałowi za zastępstwo i proszę, aby zechciał zarzą{dzić}: wszystkie sprawy wojskowo-polityczne we Francji załatw{iać} ma na razie kapitan Do-w[…] ściśle {według} wskazań posel[stwa]; {natomiast} kapitan {Mor}stin i porucznik Zaleski zostają nadal {oficerami} łącznik{owymi} {bezpośrednio} przy marszałku {Foch}u. Rozwadow{owco}.*

"Winding up [my] mission, I thank the General warmly for standing in and ask him to order: all military-political matters in France are for now to be handled by Captain Dow[…] strictly according to the instructions of the legation; Captain Morstin and Lieutenant Zaleski, however, stay on as liaison officers directly with Marshal Foch. Rozwadowski."

Rozwadowski had headed the Polish military mission in Paris and became chief of the General Staff on 22 July 1920. The unit after *Do-w* (6865, also in 9365) is unread; *do w[…]* "for […]" is also possible. The signature ends with unit 7994, *owco*, which stands in the same place after *Rozwadow-* in another telegram (7038); it is an ending the code borrows for the name.

**9380, 26 July, to Paris, the posts and Gdańsk.** *Ataki na linji Zbrucza odparto. Akcja nasza na zachód od Dubna doprowadziła do [rozbic?]ia części […]-go {dywizj}i sowieckiej i 14 dywizji jazdy. Wypadem zajęliśmy {Sus}k, rozbija{jąc} 131 brygadę bolszewicką. Zdobyto {baterj}ę, tabory, {przeszło} 20 k.m., […]ję i jeńców. ‖ Nieprzyjaciel cofa się w {popłoch}u. Ataki bolszewickie na linji kanału Ogińskiego odparto. Na linji Niemna {przerwani}e naszego frontu. Rząd sowietów zgodził się na {propozycj}ę rozejmu. Rząd koalicyjny dziś utworzony: premjer Witos, zastępca {Dasz}yński, {Sku}lski, {spraw zagranicznych} {Sap}ieha {i} Grabski. […]e oddziały armji ochotniczej od{chodz}ą na front. […]ar ochot. postępuje.*

"Attacks on the Zbrucz line were repulsed. Our action west of Dubno led to the [destruction?] of part of the Soviet […]th division and the 14th Cavalry Division. In a raid we took Susk, routing the Bolshevik 131st brigade. A battery, wagons, over 20 machine guns, […] and prisoners were captured. The enemy is falling back in panic. Bolshevik attacks on the line of the Ogiński canal were repulsed. On the Niemen line our front has been broken. The Soviet government has accepted the proposal of an armistice. A coalition government was formed today: Witos premier, Daszyński deputy, Skulski, for foreign affairs Sapieha, and Grabski. […] units of the volunteer army are leaving for the front. [Volunteer recruiting?] goes on."

The first part follows the communiqué of 24 July (no. 605) closely: Susk, the 131st brigade, the battery, "przeszło 20 karabinów maszynowych", the enemy falling back "w popłochu". The Witos cabinet was formed on 24 July 1920.

**9381, 27 July, to Paris, the posts and Gdańsk.** *Na północy bolszewicy po {naszym} od{wro}cie zajęli {Sokółk}ę, {Kuźnic}ę, {Pińsk}. Na południu pod Ka[…] i Podwołoczyskami przekroczyli Zbrucz. {Zajmu}jąc Sokółkę, bo[lszewicy] {przekroczyli} linję Clemenceau. ‖ Obecna linja frontu od północy: rzeki {Sokoł}da i [6324]{praw}a, m. Świ{sło}cz, m. Nowy Dwór, rz. {Jasi}ołda do […]ula – Nobel – Styr – {Seret}. Zawarcie rozejmu {możliw}e, {proponowa}ne przez czerwonych na 30 lipca.*

"In the north, after our withdrawal, the Bolsheviks took Sokółka, Kuźnica and Pińsk. In the south they crossed the Zbrucz near Ka[…] and Podwołoczyska. Occupying Sokółka, the Bolsheviks crossed the Clemenceau line. The present front from the north: the rivers Sokołda and […], Świsłocz, Nowy Dwór, the river Jasiołda to […] – Nobel – Styr – Seret. The conclusion of an armistice is possible; it is proposed by the Reds for 30 July."

Sokółka stands twice in the text, first as a unit of its own (5941) and then spelled *so-koł-kę*. The "Clemenceau line" is the Allied line of 8 December 1919, the basis of the "Curzon line" of July 1920. The communiqués of 25–28 July (nos. 606–609) give the same events: Kuźnica taken by the enemy, the Zbrucz crossed, fighting on the Sokołda, the Styr and the Seret. *Sokoł-*, *Seret* and *Kuźnic-* are graded B on these grounds. The verb *przekroczyli* (4873) also fits the telegram of 8 September 1920 (9296: the Lithuanians crossed the border "in arms") and that of 15 December (8988: the Bolsheviks and the state border); *obsadzili* ("occupied") is not excluded, and with it the sense would be that they had taken the line.

**9365, 3 August, to the military mission in Paris.** *Na tamt. nr 56/m, {nr} 3{18}07/2: {Mor}stin i {Zal}esk{i} łącznikowi przy Fochu, do w[…] wojskow[ej] {delegac}[ji] […] przy […]. Z posłem {stał}y kont[akt] {utrzymyw}ać.*

"To your no. 56/m, [our] no. 31807/2: Morstin and Zaleski [are] liaison officers with Foch, for […] military delegation […] with […]. Keep in constant touch with the envoy." The number 31807 is the tape number of 9363.

# 4. New values

`values.tsv` lists 78 new values (36 A, 26 B, 16 S; one of the B is the punch-hole group; 22 of them were added or changed in version 2 and are marked so), 40 values from companion readings or from agp1p7, 23 grade-C key entries accepted here, and 5 conjectures that are not counted. Value 9586 (*lot*, key *t*) concerns only the key word *lot-o-s* before 8888 in 9382. Those most useful for other telegrams: *parowoz* 0472, *uzyskać* 7166, *przewiez* 0891, *kierunek* 1575, *bardzo* 1240, *amunicj* 9696, *wkrótce* 8175, *następnie* 8248, *propozycj* 2999, *natomiast* 7791, *serdeczn* 7089, *oficerami* 3807, *możliw* 3885, *przerwani* 1859, *popłoch* 4329, *baterj* 4316, *przeszło* 5270, *naszym* 9926 (the key's grade-C *linji* does not fit its uses), *kami* 2670, *proponowa-* 1704 (agp1p7 had proposed *żąda*), *dywizj-* 5755, *spraw zagranicznych* 1562, *bezpośrednio* 2049, *uzysk-* 0583, *ofiar-* 9749, *Pińsk* 7084, *Sokółk-* 5941, *własne* 5937, *mor* 5482 (*Mor-st-in* also in a kodst1920b sheet), *Seret* 4684, *Sokoł-* 5057, *Kuźnic-* 6638. 8248 *następnie* could also be *później*; the sense is the same.

# 5. Search for earlier work

Checked on 28 December 2026, 09:07–09:58 UTC and again before publication, 10:10–10:24 UTC: CypherSolver at commits f16da9e and 361f4c7 (all files, by register and Sz. numbers and by runs of cipher groups; the `kodst1920` key and texts did not change between them), its issues and pull requests; the repositories of D. Oranchak, OrjanLax345, prinz-ai, KubaFracek, y22t19053 and NoAutopilot/cipher-lab; Zenodo (searches by register numbers, *Kod St*, the shelfmark, Bredov, Morstin, Rozwadowski); the AI Decipherment Register (full JSON); the Piłsudski Institute of America archives, fonds 701, by register and Sz. numbers; and web searches. The CypherSolver (commit 7b7478d5), GitHub code, solver-repository, Register, Zenodo and web searches were repeated on 29 December 2026 for version 2, with the same result. The only earlier trace is CypherSolver's own OCR look-ups of the 13 December audit. Related telegrams already read in `kodst1920b` (on the Bredov transit) are other dispatches.

**Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich* II (1961) and III (1964); *Bitwa warszawska 13–28 VIII 1920. Dokumenty operacyjne* (1995–96); the repositories of a few other contributors. One of them may print a telegram or its draft.

# 6. Data and credits

The transcriptions, values and `check.py`, which recounts every figure above and re-runs the fit test, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926). The value 6184 *linja* is by agp1p7 (`research/kodst1920_key_proposals_2026-12`, pull request 3597). The values marked "companion reading" in `values.tsv` come from the author's other readings of this code in December 2026; the batch is given for each.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 5 (scan published by Wojskowe Biuro Historyczne, 2020).
* CypherSolver, targets `kodst1920`, `kodst1920b` and `research/audit_2026-12-13_kodst`, <https://github.com/dbourdeau/cyphersolver>.
* Piłsudski Institute of America, New York, archives, fonds 701, files 701-002-025-007 and 701-002-025-036 (Bucharest, 21 and 29 June 1920), <https://archiwa.pilsudski.org>.
* Pomarański, S. (ed.), *Pierwsza wojna polska (1918–1920)*, Warszawa: Główna Księgarnia Wojskowa, 1920, communiqués nos. 605–609 (24–28 July 1920); Jagiellonian Digital Library, <https://jbc.bj.uj.edu.pl/Content/367791>.
* Prizmic, M. V., version 1 of this paper, 28 December 2026, doi:10.5281/zenodo.25714172.
* Prizmic, M. V., five Polish General Staff cipher telegrams of 3–6 August 1920 (Kod St I), 2026 (companion reading of the same volume, pp. 89–106).
