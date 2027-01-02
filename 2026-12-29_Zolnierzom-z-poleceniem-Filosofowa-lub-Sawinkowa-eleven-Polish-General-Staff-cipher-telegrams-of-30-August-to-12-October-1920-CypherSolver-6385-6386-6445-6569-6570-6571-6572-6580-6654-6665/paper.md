---
title: '"Żołnierzom z poleceniem Filosofowa lub Sawinkowa": eleven Polish General Staff cipher telegrams of 30 August – 12 October 1920 to Belgrade, Bucharest, Reval, Budapest, Washington, Paris and Brussels (Kod St I; CAW-WBH I.301.8.640)'
author: 'Mark Vladimir Prizmic (ORCID 0009-0005-7729-3029)'
date: "1 January 2027 · working paper, version 2"
geometry: margin=2.3cm
fontsize: 11pt
mainfont: DejaVu Serif
---

# Summary

Eleven outgoing cipher telegrams of the Polish General Staff, sent to military attachés in the six weeks before the armistice of Riga, are read here in the staff code *Kod St I*. The table of the code was rebuilt by Craig Vander Galien and others on CypherSolver (target `kodst1920`). The sheets are in file I.301.8.640, parts 3, 6 and 7, of the Central Military Archive in Warsaw (CAW-WBH). The numbers are those of the CypherSolver catalogue; 6386p, the Paris text sent under the same dispatch number as 6386, is not in it.

- **6569, 6572** (30 August and 1 September, Belgrade). Visas for Poland are to be given to Russian soldiers who carry an order from Filosofov or Savinkov; the signature is to be checked. Two days later the attaché is referred back to this telegram.
- **6570** (30 August, Bucharest). There are no Bolshevik units north of the Dniester.
- **6571** (30 August, Reval). A man of "B.W., Department 2" is coming to Reval as a merchant and needs help with the Estonian mission in Warsaw.
- **6580** (3 September, Budapest; partial). The regiments of the "Siberian legions" and their moves to Nitra and Topoľčany.
- **6654** (14 September, Washington; partial). American newspaper rumours about the removal of General Haller are to be denied firmly.
- **6665** (17 September, Budapest). A report on one Zastkowski is confirmed.
- **6445** (10 October, Paris). Why do radiograms for Washington go to Paris and on by post?
- **6386, 6386p** (10 October, Brussels and Paris). War material is to be bought urgently in Belgium, in close agreement with General Pomiankowski in Paris, who is to help with credits.
- **6385** (12 October, Brussels). The Belgian staff is to be asked where the German troops from the Rhineland have gone.

Of 477 code units, **454 are read (95.2%)**: 65.6% from the published key's grade A/B values alone, 87.0% with values from other contributors and from earlier papers, and the rest with new values (7.8% supported by two or more places or by an outside text, 0.4% fixed at one place). By words: **244 of 264 (92.4%)**. Two telegrams are read in full and seven others to 90–97% of their words. **6654 (88.2%) and 6580 (86.1%) are partial readings.** Square brackets mark holes and guesses; words with either are not counted as read.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks listed below did not cover that site. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`), his readings of the following went online on 28 December 2026 at 14:03 UTC, before they appeared here; **the first published readings are therefore his**: 6385: /m/1519; 6386: /m/1520, /m/1572; 6445: /m/1571. For the following his lists do not date the reading, so **which came first is not known**: 6569: /m/1852; 6570: /m/1853; 6571: /m/1854; 6572: /m/1855; 6580: /m/1874; 6654: /m/1902; 6665: /m/1916. The source of each value used here is named in the values file.

**Status.** These are not first decipherments: the code was broken by others. As far as checked on 29 December 2026 (CypherSolver at commit `b493608da0` and its issues and pull requests; GitHub code search for the opening groups; eight other solvers' repositories; Zenodo; the AI Decipherment Register; the Piłsudski Institute's fonds 701 by dispatch number; web searches), no reading of these telegrams was found. This paper gives full texts. **Not searched:** *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III, and other printed collections.

# The documents

| No. | Dispatch | Sz. no. | Date (1920) | To | Part: PDF p. | Units read | Words read |
|-----|---------|----------|--------|--------------------|-------|-------:|-------:|
| 6569 | 39189a | 38921/II | 30 Aug | Belgrade | 6:92 | 44/46 | 22/24 |
| 6570 | 38902a | 38922/II | 30 Aug | Bucharest | 6:93 | 13/14 | 10/11 |
| 6571 | 37380 | 38924/II | 30 Aug | Reval; Capt. Bogusławski | 6:94 | 51/54 | 25/27 |
| 6572 | 39701a | 38926/II | 1 Sep | Belgrade | 6:95 | 32/32 | 20/20 |
| 6580 | 38968 | 38982/II | 3 Sep | Budapest | 6:117 | 55/61 | 31/36 |
| 6654 | 41100 | 41744/II | 14 Sep | Washington | 7:27 | 35/38 | 15/17 |
| 6665 | 42523 | 41785/II | 17 Sep | Budapest | 7:44 | 18/19 | 9/10 |
| 6445 | 44125 | 45875/II | 10 Oct | Paris | 3:81 | 19/19 | 11/11 |
| 6386 | 42496 | 45877/II | 10 Oct | Brussels | 3:17 | 74/77 | 35/38 |
| 6386p | 42496 | 45877/II | 10 Oct | Paris | 3:82 | 55/58 | 36/39 |
| 6385 | 46303 | 45859/II | 12 Oct | Brussels | 3:16 | 58/59 | 30/31 |

The number in the column "Dispatch" is the one typed in the message; "Sz. no." is the register number of the Cipher Bureau. A twelfth sheet of the same weeks, 6567 (39055, Riga, 30 August, 640/6:86), was tested and does not fit the code: its best score is no better than that of texts with shuffled digits.

# Method

On each sheet the ten digits are replaced by a permutation (Vander Galien's model). The first five-figure group is an indicator; the others are joined and cut again in fours. For each telegram all 3,628,800 permutations were scored as in the target's `fit.py` against the code's unit frequencies, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled texts. As a second control 2,000 random orders were decoded.

| No. | Digit order | Units | Margin | Above null | Key units: real / best random |
|---|---|---:|---:|---:|---:|
| 6569 | 6350974128 | 46 | 62.0 | 89.4 | 31 / 14 |
| 6570 | 3417268095 | 15 | 12.6 | 10.3 | 11 / 7 |
| 6571 | 4570218369 | 55 | 88.4 | 130.5 | 39 / 17 |
| 6572 | 3914780526 | 32 | 53.0 | 63.2 | 22 / 12 |
| 6580 | 8346719052 | 61 | 74.1 | 126.3 | 30 / 18 |
| 6654 | 8702413569 | 38 | 54.4 | 89.2 | 24 / 14 |
| 6665 | 1672348590 | 20 | 18.4 | 17.5 | 11 / 10 |
| 6445 | 5471632089 | 20 | 7.1 | 26.0 | 16 / 9 |
| 6386 | 2804361759 | 77 | 153.7 | 206.3 | 53 / 21 |
| 6386p | 5260748139 | 58 | 103.3 | 137.4 | 40 / 19 |
| 6385 | 9507613842 | 60 | 91.8 | 145.4 | 38 / 19 |

**Two telegrams, 6445 and 6570, miss the rule**, with 20 and 15 units. 6445 has a margin of only 7.1, because some figures hardly occur in it; 6570 is 10.3 above the shuffled texts instead of 15. Their digit orders are still the best of all permutations, no random order comes near their count of key units, and both texts read through, 6445 without a gap.

**Counting.** A unit counts as read if its key value is grade A or B (P); if its value comes from other contributors or from the author's earlier papers on this code (X); or if it is new here and rests on two or more telegrams or on an outside text (N), or on one place where a name leaves no choice (S). Conjectures (C) and open units (U) do not count. A word counts only if all of it is read. In 6385, 6445, 6570, 6571 and 6665 the digits exactly fill the last five-figure group and the last unit makes no sense: it is filler and is left out (`emendations.tsv`). All groups were read twice by eye from the scans; no figure changed.

**Which readings lean on little.** 6665 stands at exactly 90%: with one word fewer it would be 80%. Its number 513 needs 8325 = 13, and its name needs 9423 = *zasad*. In 6569 the number 305 needs 0992 = 5, which rests on the grammar of two other telegrams.

# New values

`values.tsv` has all of them with the evidence. Those most useful for other telegrams:

- Places: 5249 *Waszyngton*, 6076 *Belgj-*, 0895 *Bruksel-*, 3898 *rew-* (Rewel).
- Words: 6493 *tylko*, 6624 *dokąd*, 2035 *głąb*, 0109 *ułatwi*, 7185 *stanowczo*, 5720 *legjon*, 6449 *bataljon*, 5542 *pułku*, 3309 *pół*, 0632 *nowemu*.
- Parts of words: 6589 *-om*, 7962 *rz*, 0815 *ści*, 3526 *-cja*, 1936 *-emu, mu*.
- Numbers: 8325 = 13 and 6164 = 39. The first is fixed by a received clear copy of the telegram with catalogue no. 9403 ("13 dywizyj"; Piłsudski Institute of America, 701-003-002-013, p. 42), the second by 6572, which cites dispatch 39189 of 30 August, that is 6569.

**Two corrections.** 0012 is *upoważnienia* ("authorisation"), not *inicjatywy* as in the author's paper on 9362. It fits *podpisu upoważnienia* here, "z upoważnienia Lloyd George'a" (6660), "z upoważnienia Anglji" (9362) and "zezwala na wydanie upoważnienia" (6428); *inicjatywy* fits neither the first nor the last. 7109 is *-yjsk-*, not the key's *syjs* (grade C): *artyler-yjsk-ej* (6400), *kawaler-yjsk-ich* (6507).

# Notes on the texts

**6569, 6572.** Boris Savinkov led the Russian Political Committee in Warsaw in 1920, and Dmitri Filosofov was his deputy. Both names are spelled in pieces: *fil-oso-fo-wa*, *saw-inko-wa*. 6572 answers the attaché's no. 305 a second time and cites "39189/2 of 30 August", which is 6569. The start of the last sentence of 6569 is *[…]ości podpisu*: "genuineness" is meant, but *autentyczności*, *prawdziwości* and *wiarygodności* all fit.

**6571.** "B.W." is probably *Biuro Wywiadowcze*, the intelligence bureau of the staff's Department II. The man's name is spelled in five units, two of them open, and is not restored.

**6580.** The sheet has "7., 8-go, 9. pułk" and "0-go bataljon", odd as they stand. The places show that the troops are in Slovakia, so these may be Czechoslovak units back from Siberia. That is an inference; the word after *Syberja-* is not fully read.

**6654.** After General Haller's name come two more nouns that are not read. What was said to have happened to "Polish society" therefore stays open.

**6386, 6386p.** One dispatch number covers two different texts, to the attaché in Brussels and to Paris. The "General" addressed in Paris is probably Pomiankowski; the sheet does not name him. Two reference numbers in 6386 lack their last figures.

**6385** supplements dispatch 46303 of 7 October to the same post (catalogue no. 9425), published earlier by the author. The sheet has "7/1" for the date, evidently 7/10.

# Credits and data

The Kod St I table, the permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver, among them agp1p7. The data file has the transcriptions, digit orders, filler units, values with evidence, texts, and `check.py`, which re-derives every order, runs both controls and recounts every number here; `check_output.txt` is its output. The scans are on the archive's site and are not redistributed.

# Texts

Names and some endings are given as sent; (x) is a figure that the sender left out; a word in brackets with a question mark is a guess.

## 6569, 30 Aug 1920, Belgrade, 640/6:92

*Polish.* Na tamt. nr 305. Zezwolenie na wjazd […]anowski udzielić. Żołnierzom z poleceniem Filosofowa lub Sawinkowa udzielać wizy do Polski. [autentyczn?]ości podpisu upoważnienia dokładnie stwierdzać.

*English.* On your no. 305. Grant […]anowski the entry permit. Give visas for Poland to soldiers with an order from Filosofov or Savinkov. Establish exactly the [genuineness] of the signature on the authorisation.

## 6570, 30 Aug 1920, Bucharest, 640/6:93

*Polish.* Na tamt. nr 17[…]. Na północ od Dniestru oddziałów bolszewickich niema.

*English.* On your no. 17[…]. North of the Dniester there are no Bolshevik units.

## 6571, 30 Aug 1920, Reval; Capt. Bogusławski, 640/6:94

*Polish.* Do Rewla jedzie od B. W., oddziału 2, Świ[…]nik[…]m w charakterze handlowca. Niezbędna interwencja z Rewla do misji estońskiej w Warszawie o udzielenie mu [wizy?] na przejazd.

*English.* Świ[…]nik[…] of the B.W., Department 2, is travelling to Reval as a merchant. Reval must intervene with the Estonian mission in Warsaw so that he is given [a visa] for the journey.

## 6572, 1 Sep 1920, Belgrade, 640/6:95

*Polish.* Na tamt. nr 305 z 29 sierpnia. Wysyłka Rosjan do Polski została uregulowana tutejszym numerem 39189/2 z dnia 30 sierpnia.

*English.* On your no. 305 of 29 August. The sending of Russians to Poland has been settled by our number 39189/2 of 30 August.

## 6580, 3 Sep 1920, Budapest, 640/6:117

*Polish.* 7., 8-go, 9. pułk legjonów syberyjskich są prawdopodobnie nowo utworzoną 3-go dywizją Syberja[…]yjską z dowództwem w […]. Stwierdz[ono?], że 0-go bataljon 7-a pułku wysłany do Nitry i pół […]u 7 szwadronu do Topolczan w […]ie sierpnia.

*English.* The 7th, 8th and 9th regiments of the Siberian legions are probably the newly formed 3rd Siberian[…] division, with headquarters at […]. It is established(?) that battalion 0 [sic] of the 7th regiment was sent to Nitra, and half a […] of the 7th squadron to Topoľčany, in […] August.

## 6654, 14 Sep 1920, Washington, 640/7:27

*Polish.* Zaprzeczyć stanowczo pogłoskom szerzonym przez tamt. gazety o usunięciu generała Hallera i […]a i […]iu społeczeństwa polskiego.

*English.* Deny firmly the rumours spread by the newspapers there about the removal of General Haller and […] and the […] of Polish society.

## 6665, 17 Sep 1920, Budapest, 640/7:44

*Polish.* Na nr 513 z 11 września stwierdza się […]ntyczność Zastkowski.

*English.* On no. 513 of 11 September: the [identity or genuineness] of Zastkowski is confirmed.

## 6445, 10 Oct 1920, Paris, 640/3:81

*Polish.* Dlaczego radja do Waszyngtonu są doręczane panu i idą dalej pocztą?

*English.* Why are radiograms for Washington delivered to you, and go on by post?

## 6386, 10 Oct 1920, Brussels, 640/3:17

*Polish.* Na tam. nr 11[…] z 7/9 i 11[…] z 27/8. Zechce pan major przeprowadzać pilną akcję kupu materjałów wojennych w Belgji w ścisłem porozumieniu z generałem Pomiankowskim w Paryżu, który ułatwi […]ie trudności otrzymania kredytów. Generał Pomiankowski powiadomion.

*English.* On your nos. 11[…] of 7 September and 11[…] of 27 August. Please, Major, carry on the urgent buying of war material in Belgium in close agreement with General Pomiankowski in Paris, who will help in [overcoming] the difficulties of obtaining credits. General Pomiankowski has been told.

## 6386p, 10 Oct 1920, Paris, 640/3:82

*Polish.* W porozumieniu z ministerstwem wojska Naczdow prosi o [umożliwienie?] nowemu attaché w Brukseli otrzymanie kredytów na pilne kupienie broni w Belgji, o możliwościach czego attaché […] […]. Attaché otrzymał rozkaz działania li tylko w ścisłem porozumieniu z panem generałem.

*English.* In agreement with the War Ministry the Supreme Command asks you to [enable] the new attaché in Brussels to obtain credits for the urgent purchase of arms in Belgium, on the possibilities of which the attaché […] […]. The attaché has orders to act only in close agreement with you, General.

## 6385, 12 Oct 1920, Brussels, 640/3:16

*Polish.* W uzupełnieniu tutejsz. nr 46303/2 z 7/1(0). Zapytać w sztabie belgijskim szczegółowo, dokąd […]ły wojska niemieckie z Nadreni. Paryż dementuje ich wymarsz ku granicy polskiej. Miały odejść tylko w głąb Niemiec.

*English.* Supplementing our no. 46303/2 of 7 (October). Ask the Belgian staff in detail where the German troops from the Rhineland have [gone]. Paris denies that they marched towards the Polish frontier. They are said to have left only for the interior of Germany.
