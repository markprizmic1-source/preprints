---
title: "\"Delegacja nasza wraca z Baranowicz\": five Polish General Staff cipher telegrams of 3–6 August 1920 to Gdańsk, Paris and the military attachés, on the front before the Battle of Warsaw and the failed armistice talks, read with a known key (CAW-WBH I.301.8.640/5, pp. 89–106; old CypherSolver catalogue 9383, 9366, 9384, 9385, 9386)"
author: "Mark Vladimir Prizmic"
date: "1 January 2027 · working paper, version 3"
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

Between 3 and 6 August 1920 the Polish Supreme Command (Naczelne Dowództwo WP, Sztab Generalny) sent the cipher telegrams studied here. Four went to General Borowski at Gdańsk and to the Polish military attachés in Europe, and one to Captain Morstin in Paris. The typed office copies, the Gdańsk copies and two Hughes tapes are in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.640, part 5, PDF pp. 89–106). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`).

* **9383** (33389, Sz. 33561/II, 3 August, 18 posts): the front line from Nowogród on the Narew through Siemiatycze, Niemirów, north of Brześć, the Ryta, Uhrynowicze, the Stochód and the Styr through Łuck to the Seret. The peace delegation is returning from Baranowicze, "because the Bolsheviks demanded the immediate conclusion of peace and do not agree to an armistice".
* **9366** (32576/II, 3 August, to Captain Morstin, Paris): to his no. …/M of 19 July, the Ministry of Military Affairs does not permit the offer from […].
* **9384** (33772, Sz. 33593/II, 4 August): Mikulińce taken near Brody; the centre falls back to the line Kodeń–Kowel–Łuck; two Bolshevik regiments routed near Wizna, 500 prisoners and 6 guns; Ostrołęka holds. The talks came to nothing; Soviet Russia [proposes] armistice and peace talks at Minsk.
* **9385** (33788, Sz. 34401/II, 6 August): Brody taken; fighting near Mikulińce; machine guns and an armoured [train] captured; hard fighting on the Bug; Ostrołęka and Śniadowo given up.
* **9386** (33796, Sz. 34407/II, 6 August): withdrawal to the Bug, Kowel given up; fighting from Brześć to Brok, near Pratulin, Janów and Sarnaki; Ostrów lost. The government is debating the Bolshevik proposal for peace talks.

Of 453 code units in the five office copies, 344 (75.9%) read with values of grade A or B in the published key. With values from the author's companion readings of the same code the total is 357 (78.8%); with the 39 new values set out here, 406 (89.6%); and with key entries of grade C that fit every use and three punch-hole groups, 434 (95.8%). By text, on firm values (key A/B, companion readings, new values): 9383 93.0%, 9384 90.4%, 9386 90.5%, 9385 86.4%, 9366 77.4%. With the last column every text is above 90% (92.4–97.1%). `check.py` recounts every figure.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 11:27 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9386 (28 December, 14:03 UTC). For 9366, 9384 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication for 9366. For 9383, 9385 they give no date.

**Status.** These are not first decipherments. The key is not mine, and CypherSolver has shown rough machine look-ups of these pages, made from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`). The war news itself is in print: the daily press communiqués of the General Staff for 1–7 August 1920 report the same events in other words (Pomarański 1920, nos. 612–618). As far as checked, no full text of these cipher telegrams was found. The claim is only that: **texts of the five telegrams, read with a known key.**

# 1. The documents

| No. | Register (tape / Sz.) | Date (1920) | To | PDF pp. | Indicator | Units |
|----|--------|-----|----------------|----------|------|---:|
| 9383 | 33389 / 33561/II | 3 Aug | 18 posts (Paris, London, Washington …) | 89 (office), 90 (Gdańsk) | 1164; 4497 | 115 |
| 9366 | 32576/II | 3 Aug | Capt. Morstin, Paris | 94 | 4069 | 31 |
| 9384 | 33772 / 33593/II | 4 Aug | the same posts | 95 (office), 97 (Gdańsk), 98 (tape) | 1184; 4487 | 136 |
| 9385 | 33788 / 34401/II | 6 Aug | Gen. Borowski, Gdańsk | 102 (with tape), 103 | 1138 | 66 |
| 9386 | 33796 / 34407/II | 6 Aug | Gdańsk and the posts | 106 (office), 105 (Gdańsk) | 1147 | 105 |

Each page was transcribed from the scan at full size. Where two copies exist, the second copy in another digit order served as the second reading; the Hughes tapes of pp. 98 and 102 agree with the typed groups. The copies differ in six places (listed at the end of `transcriptions.txt`): two typing slips in 9383 are read from the other copy, and the extra group in p. 90 and the *kontr-* of p. 95 are left as they are. Three groups on p. 94 have lost their first figure to a punch hole. No archive image is reproduced.

**Key changes.** Each long telegram changes its digit order part-way. The clerk spells a word in the old order and then types a group of one repeated figure: VE-LO-CI-TA-S 4444 (p. 89), JO-V-IS 5555 (p. 90), MEL-PO-ME-NE 1111 (p. 95), U-R-S-U-S 3333 (p. 97). The text after the group fits another order. The spelled word and the repeated group are left out of every count.

# 2. Method and controls

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten figures are replaced by a permutation (Vander Galien's model). For each stretch all 3,628,800 permutations were scored with `fit.py` of the CypherSolver target, without plaintext. The target's rule asks for a margin of at least 12 over the next different order and a score at least 15 above the best of ten copies with the figures shuffled inside each group. As a second control, 2,000 random orders were applied and the units with a grade A/B value counted.

| Stretch | Groups | Digit order | Margin | Above null | Key A/B hits | Random orders: max of 2,000 |
|---|---:|---|---:|---:|---:|---:|
| 9383, p. 89 (1) | 69 | 0689413752 | 97.0 | 150.3 | 52 | 22 |
| 9383, p. 89 (2) | 46 | 1650938724 | 57.5 | 103.1 | 38 | 16 |
| 9383, p. 90 (1) | 70 | 1590367842 | 91.2 | 145.2 | 52 | 30 |
| 9383, p. 90 (2) | 46 | 8054172936 | 57.5 | 97.1 | 38 | 19 |
| 9366, p. 94 | 28 | 7802391564 | 51.6 | 49.8 | 19 | 11 |
| 9384, p. 95 (1) | 58 | 1359674280 | 80.2 | 116.3 | 48 | 19 |
| 9384, p. 95 (2) | 78 | 8039271654 | 121.5 | 198.9 | 58 | 22 |
| 9384, p. 97 (1) | 57 | 3492817056 | 79.6 | 115.9 | 46 | 17 |
| 9384, p. 97 (2) | 79 | 0178495326 | 122.7 | 194.9 | 58 | 21 |
| 9385, p. 102 | 66 | 3641807259 | 85.2 | 139.7 | 49 | 20 |
| 9386, p. 106 | 105 | 3641807259 | 150.8 | 259.3 | 79 | 27 |

(Order: the code figure for cipher 0, 1, … 9.) The orders of pp. 102 and 106 are the same, as their dates and indicators lead one to expect.

**Counting.** A unit counts as read if its key value is grade A or B; if it has a value from a companion reading of this code; if it has a new value that makes sense in at least one independent place (A, B), or is forced by the word (S); or, in the last column only, if its key value is grade C and fits every use, or it is one of the three punch-hole groups for which exactly one of the ten possible first figures gives a value that fits (*19* VII, *ofer-te*, nr 18*11*/II).

| Text | Units | Key A/B | + companion | + this paper | + key C / holes | Unread |
|---|---:|---:|---:|---:|---:|---:|
| 9383 | 115 | 91 (79.1%) | 97 (84.3%) | 107 (93.0%) | 110 (95.7%) | 5 |
| 9366 | 31 | 19 (61.3%) | 20 (64.5%) | 24 (77.4%) | 29 (93.5%) | 2 |
| 9384 | 136 | 106 (77.9%) | 110 (80.9%) | 123 (90.4%) | 132 (97.1%) | 4 |
| 9385 | 66 | 49 (74.2%) | 49 (74.2%) | 57 (86.4%) | 61 (92.4%) | 5 |
| 9386 | 105 | 79 (75.2%) | 81 (77.1%) | 95 (90.5%) | 102 (97.1%) | 3 |
| All | 453 | 344 (75.9%) | 357 (78.8%) | 406 (89.6%) | 434 (95.8%) | 19 |

The second copies give 92.2% (p. 90) and 89.0% (p. 97) on the same basis. Only the column "Key A/B" rests on values already published; the rest are proposals and are marked as such in the texts.

# 3. Texts

{ } = value new here or from a companion reading; ( ) = key grade C or punch-hole group; […] = unread. Endings that the code leaves out are supplied without a mark.

**9383, 3 August.** *{Linja} frontu od północy: {Nowogród}, wzdłuż […]·, {Sie}mia{tycz}e, Niemirów, północ[nie od] {Brześcia}, {rz.} Ryta, Uhryno{wicze}, {Stochód} – Styr przez {Łuck} – […]rów – wzdłuż {Seret}u. Wszystkie ataki bolszewików na {skrzydł}ach frontu: na […], na Narwi i {Seret}u odparto. Akcja na {Brody} w toku. Delegacja {nas}za na {cze}le z (generał)em […] wraca z Baranowicz, gdyż bolszewicy {żąda}li zawarcia natychmiastowego pokoju, a nie zgadzają się na rozejm.*

"Front line from the north: Nowogród, along the […], Siemiatycze, Niemirów, north of Brześć, the river Ryta, Uhrynowicze, the Stochód – the Styr through Łuck – […]rów – along the Seret. All Bolshevik attacks on the wings of the front, at […], on the Narew and the Seret, were repulsed. The action on Brody is in progress. Our delegation, led by General […], is returning from Baranowicze, because the Bolsheviks demanded the immediate conclusion of peace and do not agree to an armistice."

The river after Nowogród is probably the Liza (communiqué of 1 August: "linję rzeki Lizy przez Siemiatycze"), but the unit is not proved. The general's name (two units) is unread; the delegation of 30 July–2 August was was led by Władysław Wróblewski, with General Antoni Listowski.

**9366, 3 August, to Captain Morstin.** *Na tamt. nr […](/)(M) z dnia (19) {VII}. M.S.Wojsk. nie {zezwala} na ofer(t)ę z […]a. {Ministerstw}o Spraw Wojskowych nr 18(11){/II}.*

"To your no. […]/M of 19 July: the Ministry of Military Affairs does not permit the offer from […]. Ministry of Military Affairs, no. 1811/II." The number of Morstin's telegram and the place of the offer are unread.

**9384, 4 August (office copy).** *Na linji {Seret}u {spokój}. Kontrakcja nasza w r(ej)onie {Brodów} rozwija się pomyślnie; zajęliśmy {Mikulin}{ce}. W centrum nieprzyjaciel zaatak{ował}; oddziały nasze cofają się na linję Kodeń – {Kowel} – {Łuck}, {linj}a Bugu utrzymana. W walka(ch) w rejonie Wiz(n)y {rozbi}liśmy 2 pułki bolszewickie, {bior}ąc {500} jeńców i (6) dział. Ataki na {Ostrołękę} odparto. Delegacja {nas}za {dziś} […] do Warszawy. Rokowania do (skutk)u nie doprowadz(ił)y. Rosja sowiecka […]uje rozpoczę(cie) […] {rokowań} rozejmowych i pokojowy(ch) w dniu (4) {sierpnia} w Mińsku.*

"Quiet on the Seret line. Our counter-attack near Brody is going well; we have taken Mikulińce. In the centre the enemy attacked; our units are falling back to the line Kodeń–Kowel–Łuck; the Bug line is held. In the fighting near Wizna we routed 2 Bolshevik regiments, taking 500 prisoners and 6 guns. Attacks on Ostrołęka were repulsed. Our delegation today […] to Warsaw. The talks came to nothing. Soviet Russia […] the opening of […] armistice and peace talks at Minsk on 4 August."

The communiqué of 3 August has the same figures for the routing of the Soviet 18th Division south-west of Łomża ("wzięły 500 jeńców, 6 armat"), and that of 4 August the capture of Mikulińce. The verb after *Rosja sowiecka* (two units + *-uje*) is probably *proponuje*, but is not counted.

**9385, 6 August.** *Zajęliśmy {Brody}. W rejonie Mi{kul}iniec {rozbi}liśmy […] (pułku) sowieckie(j). Zdobyto […] karabiny maszynowe i […] pancerny. Na Bugu {zacięt}e walki o posiadanie linji {rzeki}. {Opuśc}[…] {Ostrołęk}ę i Śniadowo. Ataki na […]· {odpar}te.*

"We took Brody. Near Mikulińce we routed […] of the Soviet […]. […] machine guns and an armoured [train] were captured. On the Bug hard fighting for the river line. Ostrołęka and Śniadowo were given up. Attacks on […] repulsed." The unit before *pancerny* is *pociąg* or *samochód*; the number of machine guns is unread.

**9386, 6 August.** *Na linji Seretu {spokój}. W centrum wojska nasze wycofały się na {planow}aną linję Bugu {bez} {nacisku} {nieprzyjaciela}; {Kowel} opuszczono. Wzdłuż Bugu od {Brześc}(ia) do Broku trwają zacięte walki o posiadanie linji {rzeki}, {przybier}ając w r(ej)onie {Pra}{tuli}na, {Jan}owa i {Sar}naków {korzystn}y dla nas […]. Po silnych […] nieprzyjaciel zajął (Ost)rów. Rząd {obrad}uje (nad) bolszewicką {propozyc}ją (pertraktacji) pokojowy(ch).*

"Quiet on the Seret line. In the centre our troops withdrew to the planned Bug line without enemy pressure; Kowel was given up. Along the Bug from Brześć to Brok hard fighting goes on for the river line, taking a favourable […] for us near Pratulin, Janów and Sarnaki. After heavy […] the enemy took Ostrów. The government is debating the Bolshevik proposal for peace talks."

# 4. New values

`values.tsv` lists 39 new values (17 A, 15 B, 7 S) with their evidence. Those most useful for other telegrams: *sie* 5002 (the key's grade-C *niesie* is wrong: *prze-nie-sie-nia* in 6390, *Sie-nia-wa* in 6418, *Stara-sie-nia-wa* in three OCR rows), *tycz* 2861 (P-tycz, Siemia-tycz-e), *brześc* 1724, *seret* 4684, *skrzydł* 2920, *ostrołęk* 9713, *korzystn* 1789, *rozbi* 3635, *rokowa(ń)* 2470, *propozyc* 9854, *planow* 7870, *nacisk* 5906, *nieprzyjaciel* 9393, *rzek* 6479, *ministerstw* 4607, *VII* 4530, *II* (register suffix) 9627, *Łuck* 9117, *Kowel* 0346, *Brody* 0446. Values fixed only by the communiqué of the same day are graded B. Three units have near-synonyms in other readings: 7870 (*nakaz-* or *planow-*), 1789 (*pomyśln-* or *korzystn-*), 5906 (*napor* or *nacisk*); the sense is the same either way.

# 5. Search for earlier work

Checked on 28 December 2026, 08:59–09:45 UTC: CypherSolver at commits f16da9e11 and 86d997c60 (all files, by register numbers and by runs of three cipher groups from every page), its issues and pull requests; the repositories of D. Oranchak, NoAutopilot/cipher-lab, OrjanLax345, KubaFracek, prinz-ai and y22t19053; Zenodo (25 queries); the AI Decipherment Register (full JSON); web searches. The only earlier trace is CypherSolver's own: the OCR look-ups of the 13 December audit and the sweep notes `research/sweep_2026-12-12_earlyaugust` and `research/hunt_2026-12-22/wbh_b`, which list the openings and say "no interlinear decipherment".

**Not searched:** the Piłsudski Institute archives (fonds 701) by register number; *Dokumenty i materiały do historii stosunków polsko-radzieckich* II (1961) and III (1964); *Bitwa warszawska 13–28 VIII 1920. Dokumenty operacyjne* (1995–96). One of them may print a telegram or its draft.

# 6. Data and credits

The transcriptions, values and `check.py`, which recounts every figure above, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926). The value 6184 *linja* was proposed by agp1p7 (pull request 3597). The values marked "companion reading" in `values.tsv` come from the author's other readings of this code in December 2026.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 5 (scan published by Wojskowe Biuro Historyczne, 2020).
* CypherSolver, targets `kodst1920`, `kodst1920b` and `research/audit_2026-12-13_kodst`, <https://github.com/dbourdeau/cyphersolver>.
* Pomarański, S. (ed.), *Pierwsza wojna polska (1918–1920)*, Warszawa: Główna Księgarnia Wojskowa, 1920, communiqués nos. 612–618 (1–7 August 1920); Jagiellonian Digital Library, <https://jbc.bj.uj.edu.pl/Content/367791>.
* Prizmic, M. V., five Polish General Staff cipher telegrams of 15–19 August 1920 (Kod St I), 2026, doi:10.5281/zenodo.25712596.
