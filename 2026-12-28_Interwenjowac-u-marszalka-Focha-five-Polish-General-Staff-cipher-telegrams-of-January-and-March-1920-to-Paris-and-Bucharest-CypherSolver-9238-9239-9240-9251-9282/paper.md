---
title: "„Interwenjować … u marszałka Focha”: five Polish General Staff cipher telegrams of January and March 1920 to Paris and Bucharest, read with a known key (CAW-WBH I.301.8.652/1, pp. 27–52; CypherSolver audit nos. 9238, 9239, 9240, 9251, 9282)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 4"
---

# Summary

Five outgoing cipher telegrams of the Polish Supreme Command and the Ministry of Military Affairs survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 1, PDF pp. 27–32 and 51–52). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table, and with further values fixed by parallels in other telegrams, they say:

* **9240** (147/kol pf., 15 January 1920, to General Rozwadowski in Paris): Poland faces a coal emergency; ask Marshal Foch to have coal transports from Silesia started at once, with 4,000 coal wagons and 100 locomotives; the government is writing to the Supreme Council of the Allies.
* **9282** (Sz. 318A/II, 17 January, to the military attaché in Bucharest): repeats the last sentence of telegram 318/II, on how to ask for the disposition of the Romanian army. The digit key changes in the middle of the telegram.
* **9238** (Ew/2 79/II, 18 January, to Rozwadowski): take part in the commission for marking out the Polish-German border and Danzig; a military expert can be sent.
* **9239** (89/II, 18 January, to Rozwadowski): on the agreement about the Polish-German border; because maps from Berlin are late, the troops occupy the line already drawn for now, so as not to delay the occupation, and the line agreed in Paris later.
* **9251** (M.S.W. IV szt. 128t., 18 March, to General Pomiankowski in Paris): stop buying Mannlichers and do not finance them until further orders.

Of 447 code units, 317 (70.9%) read with values of grade A or B in the published key, and 430 (96.2%) when values supported by parallels or forced by the word are added. Every telegram is read to at least 93.4%. Without the 16 units whose value rests on these telegrams alone, the total is 92.6% and 9240 falls to 91.6%.

**Changes in version 2.** One word of 9240 is withdrawn. Version 1 read "thousand *tons* a day" of coal, with *ton* (unit 3885) forced by the sense. In three telegrams read since, the same unit is *możliw-*, "possible" (*zawarcie rozejmu możliwe*, 9381; *mało możliwe*, 8986; 7027). *Ton* is therefore only a conjecture here and is no longer counted; "if possible, daily" cannot be excluded. Ten units that were open are now read from other telegrams. They give the *endangered* movement of military transports, the *allocation* (*przydzielenie*) of four thousand coal wagons and a hundred *locomotives* (*parowozów*), and the *Supreme Council* (*Najwyższej Rady*) of the Allies in 9240; the commission for the *marking out* (*wyznaczenia*) of the border in 9238; the first word, *umowa* ("agreement"), of 9239; and parts of a telegram number in 9282. One key value is corrected: 5716 is *-ej* (key: *-e*). The digit orders and transcriptions are unchanged.

**Change in version 4.** The note on priority is corrected. Version 3 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Changes in version 3.** Code unit 0903 is *techniczn-* ("technical"), not *związan-*: 9239 speaks of technical difficulties in obtaining the maps.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 09:57 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9238 (28 December, 11:44 UTC). For 9240, 9251, 9282 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication. For 9239 they give no date. The source of each value used here is named in the values file.

**Status.** These are not first decipherments: the key is not ours, and CypherSolver has shown rough machine look-ups of these pages, made from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`). The editors of the key had 9239 in hand: their note to unit 8235 (*odpowiedni*) quotes a phrase from "652/1 p. 29". As far as checked, no full text of any of the five was found. The numbers are those of the CypherSolver audit; the entries are no longer in its catalogue.

# The documents

| No. | Register | Date (1920) | To | PDF pp. | Indicator | Units |
|------|----------------|--------|----------------------|------|------|----:|
| 9238 | Ew/2 79/II | 18 Jan | Gen. Rozwadowski, Paris | 27–28 | 1174 | 76 |
| 9239 | 89/II | 18 Jan | Gen. Rozwadowski, Paris | 29–30 | 2476 | 115 |
| 9240 | 147/kol pf. | 15 Jan | Gen. Rozwadowski, Paris | 32 | 1132 | 131 |
| 9251 | M.S.W. IV szt. 128t. | 18 Mar | Gen. Pomiankowski, Paris | 31 | 4875 | 27 |
| 9282 | Sz. 318A/II | 17 Jan | military attaché, Bucharest | 51–52 | 1776; 6095 | 98 |

Four telegrams also have the telegraph tape of the message (on the back, or for 9251 on the sheet), which was compared with the typed groups. 9240 is a single copy marked "Kopja", sent by radio-telegraph; it was read twice. No group is illegible.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each text all 3,628,800 permutations were scored against the unit frequencies with `fit.py` of the CypherSolver target, without using any plaintext. The target's acceptance rule is a margin of at least 12 over the next different permutation and at least 15 above the best of ten shuffled controls. As a further control 2,000 random orders were decoded for each text.

| Text | Digit order | Margin | Above null | Key A/B hits | Random: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9238 | 2069735148 | 108.9 | 179.9 | 54 of 76 | 24 (0/2000) |
| 9239 | 7513092846 | 206.8 | 322.1 | 82 of 115 | 36 (0/2000) |
| 9240 | 1650938724 | 229.2 | 362.8 | 94 of 131 | 37 (0/2000) |
| 9251 | 8302769154 | 37.0 | 28.0 | 20 of 27 | 10 (0/2000) |
| 9282 (1) | 8632715904 | 93.4 | 159.9 | 46 of 64 | 18 (0/2000) |
| 9282 (2) | 0869345712 | 32.6 | 62.4 | 24 of 34 | 13 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9.) The hit counts include three units that the next table does not count under the key: *kont* in 9238, explained below, and unit 5716 in 9240 and 9282, whose value is corrected.

**Counting.** A unit counts as read if its key value is grade A or B; if it has a value that also makes sense in at least one independent telegram (P); if its key value is grade C and fits here (C); or if the value is known only from the telegrams read here but is forced by the word (S). A length sign after an unread entry counts as unread. A value listed in `values.tsv` goes before the key's.

| Text | Units | Key A/B | + C | + P | + S | Read | % | % without S |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 9238 | 76 | 53 | 5 | 12 | 1 | 71 | 93.4 | 92.1 |
| 9239 | 115 | 82 | 16 | 9 | 3 | 110 | 95.7 | 93.0 |
| 9240 | 131 | 93 | 10 | 17 | 6 | 126 | 96.2 | 91.6 |
| 9251 | 27 | 20 | 2 | 3 | 2 | 27 | 100.0 | 92.6 |
| 9282 | 98 | 69 | 10 | 13 | 4 | 96 | 98.0 | 93.9 |
| All | 447 | 317 | 43 | 54 | 16 | 430 | 96.2 | 92.6 |

A unit that is read is not always certain: the share in the column "Key A/B" is the part that rests on the published key alone.

# Texts

Square brackets mark unread or doubtful units, round brackets supplied letters or words. Inflected endings that the code leaves out are supplied without a mark.

**9240.** *Wskutek wzmożonego przewozu wojsk i wysyłki węgla do […]a, brak dowozu z Górnego Śląska i […]y grozi Polsce […]a węglowa. Przewóz transportów wojskowych zagrożony. Koniecznem jest zarządzenie w Berlinie i Śląsku, by rozpoczęto natychmiast transporty węgla do Polski, a to […] tysięcy [ton] dziennie, i przydzielenie czterech tysięcy węglarek i sto parowozów. Interwenjować ze swej strony u marszałka Focha. Szczegółowe pismo dzisiaj kurjerem. Rząd wysyła dziś depeszę do Najwyższej Rady koalicji.*

"Because of the heavier movement of troops and the shipping of coal to […], and with no supply from Upper Silesia and […], Poland faces a coal […]. The movement of military transports is endangered. It is necessary that Berlin and Silesia be ordered to start coal transports to Poland at once, […] thousand [tons] a day, and to allocate four thousand coal wagons and a hundred locomotives. Intervene on your side with Marshal Foch. A detailed letter goes by courier today. The government is sending a telegram today to the Supreme Council of the Allies."

The unread word before *węglowa* can be guessed (*katastrofa* or *klęska*), but nothing decides between them. *Parowozów* is spelled *paro-woz-ów*: *paro* (5736) also begins the key word *paros* in 9313, and the unit after it (6764) is forced. *Zagrożony* is built like *nie zagrożona* in 6509, where the stem (2952) is followed by the length sign 2700, *żo* and the ending; here the second unit is 2750 (*not*) and not 2700, one figure off, which we take as a slip of the clerk's. The word *tons* is a conjecture (see "Changes in version 2"), and the number before it, unit 2403, is unread. The machine draft suggested a threat to Upper Silesia; the subject is coal.

**9282.** *Na depeszę z dnia 13/1: powtórzenie tutejszej depeszy nr 7[…]86/I wysłało Naczdow jako osobną […] depeszę. Ostatnie zdanie depeszy Ew./2 [sic] nr 318/2 brzmi: Paris* [new key] *Przy prośbie o dyslokację wojsk rumuńskich należy powołać się na to, iż rumuński attaché w Warszawie otrzymuje polską bez żadnych trudności.*

"To your telegram of 13 January: the Supreme Command has sent the repeat of our telegram no. 7[…]86/I as a separate […] telegram. The last sentence of telegram Ew./2 [sic] no. 318/2 reads: Paris. When you ask for the disposition of the Romanian army, point out that the Romanian attaché in Warsaw receives the Polish one without any difficulty."

After "p-a-r-i-s" come the cipher groups 9999 6095 and then text in a second digit order. We take 9999 as the sign of a key change and 6095 as the new indicator; similar signs (77777, 88888) are known from 6256 and 6291 (agp1p7, CypherSolver PR 3285). Why *Paris* stands there is not clear. Telegram 318/II is CypherSolver 6734 (`kodst1920no318`, published in part). Its last sentence is the same, with *dyspozycję* and *że* for *dyslokację* and *iż*, so the two copies fix *prośb-*, *powołać*, *otrzymuj-*, *bez* and *ża-dnych*, and the published English of that sentence can now be completed. The docket of 6734 is Ew/4, not Ew/2. The key gives unit 5006 as "2" (grade B); either the clerk slipped or the unit is "4".

**9238.** *W posiedzeniach komisji do wyznaczenia granic polsko-niemieckiej, Gdańska i polsko-[…]j, dnia 19 stycznia proszę wziąć udział; o ile udający się do Paryża zastępca rządowy pan […]ewski uzna na miejscu za potrzebną obecność specjalnego eksperta wojskowego, [mógł]by takowy być na telegraficzne […] stąd wysłanym.*

"Please take part on 19 January in the sittings of the commission for marking out the Polish-German border, that of Danzig and the Polish-[…] border. If the government's deputy who is travelling to Paris, Mr […]ewski, finds on the spot that a special military expert is needed, one could be sent from here on a telegraphic […]."

*Wyznacz-* (8131) also stands in *został wyznaczony* (9468), *posłów wyznaczonych* (27375) and *wyznaczać odpowiedni tabor* (9245). The deputy's name ends in *-ewski*; the two units before it are unread and we do not identify him. For *mógł* the sheet and tape have 6976, which gives *kont(akt)*; 6975 would give *mógł*. We take this as a clerk's slip and count the unit as unread. *Paryż* (unit 2464) is inferred from this telegram and 9239.

**9239.** *Umowa o […]j granicy polsko-niemieckiej przes(łano?) dnia 15-go stycznia. Wobec trudności technicznych z otrzymaniem map z Berlina, […]aniem do oddziałów i wydaniem nowych, a odwołaniem […]ch rozkazów, Naczdow z[…]ało na razie […] obsadzić linję już wykreśloną, aby nie odwlekać z tego powodu okupacji. Po otrzymaniu map wojska nasze zajmą umow(io)ną w Paryżu linję. Pan generał zawiadomi o tem odpowiednie władze koalicyjne i niemieckie.*

"The agreement on the […] Polish-German border [was sent?] on 15 January. In view of the technical difficulties of obtaining maps from Berlin, […]ing them to the units, issuing new orders and recalling the […] ones, the Supreme Command has […] for the time being […] to occupy the line already drawn, so that the occupation is not delayed for this reason. When the maps arrive our troops will take the line agreed in Paris. You will inform the proper Allied and German authorities of this."

The takeover of the lands given to Poland by the Treaty of Versailles had just begun: Leszno was entered on 17 January. B. Polak describes the *linia wytyczna*, a guide line on the maps of the operation, which the troops held where the treaty named only places, until a commission marked the border (Polak, "Wojskowe aspekty rewindykacji Leszna", pp. 119–120). The "line already drawn" may be this one; the telegram does not say so.

**9251.** *Na 712: proszę kup(no) Manlicherów wstrzymać i nie finansować aż do dalszych rozporządzeń.*

"To no. 712: please stop the purchase of Mannlichers and do not finance it until further orders." The word is built as *man* + unit 8113 + *e* + *row*. *Man-* is the start of *mandat* (unit 3151), which also stands in 6291 ("Polska … [3151] obrony wojskowej"). Unit 8113 occurs nowhere else, so *-lich-* is forced by the word and not proved. General Pomiankowski headed the Polish military purchasing mission in Paris.

# New values

The data file `values.tsv` lists 67 entries with their evidence, one of them (*ton*) a conjecture that is not counted. Those most useful for other telegrams: *posiedzeni-* 7482, *komisj-* 7668, *proszę* 9132, *zastęp-* 7153, *uzna-* 0827, *by* 3301, *techniczn-* 0903 (versions 1 and 2: *związan-*), *otrzyman-* 2436, *obsadz-* 4711, *linję* 3726, *okupac-* 7887, *zajmow-* 8675, *mandat* 3151, *wstrzym-* 3097, *rzą* 5844, *wzmożon-* 3786, *dowoz* 3256, *gór-* 9455, *żo* 7063, *dzienn-* 3133, *interwenjować* 7477, *dzisiaj* 8276, *dziś* 6558, *koalicj-* 0498, *prośb-* 6517, *powołać* 7559, *iż* 9528, *otrzymują* 0211, *bez* 9215, *ża* 1938, *wyznacz-* 8131, *umowa* 1835, *przydzielenie* 4856, *najwyższ-* 9707, *zagroż-* 2952, *paro* 5736. Unit 5631 is a separator. Unit 8565, given in the key as *icze* (grade C), is *ce*: *wal-ce*, *opie-ce*, *Pols-ce*. The values *wziąć* 1475 and *ek* 2166 were proposed earlier by agp1p7 (CypherSolver PR 3597). Some parallels come from OCR rows of the CypherSolver audit, which are noisy; these are marked *ocr*.

# Search for earlier work

Checked on 28 December 2026 (and the CypherSolver, GitHub, solver-repository, Register, Zenodo and web parts again on 29 December, CypherSolver at commit 7b7478d5; nothing on these five telegrams was found): CypherSolver at commit 8c5f252 (all files, by register number and opening groups), its issues and pull requests; public repositories of other solvers; Zenodo; the AI Decipherment Register; web searches; and, in B. Polak (ed.), *Rewindykacja Pomorza i Wielkopolski 1920 r.* (Koszalin 1999), the contents list for December 1919 to 23 January 1920, which has no telegram to Rozwadowski. Not checked: *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; the literature on the purchasing mission; the online files of the Piłsudski Institute of America (fonds 701), which hold clear copies of some other telegrams of this series. A clear copy or an earlier print may therefore exist.

# Data and credits

The transcriptions, values and `check.py`, which recounts every figure above, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926); 6734 and 112 other telegrams used as parallels were read by agp1p7. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.652, part 1.
* Polak, B. (ed.), *Rewindykacja Pomorza i Wielkopolski 1920 r. Wybór dokumentów wojskowych*, Koszalin 1999.
* Polak, B., "Wojskowe aspekty rewindykacji Leszna w styczniu 1920 roku", <https://rocznik.mbpleszno.pl/artykuly_pliki/rl-22-23-art_912c833.pdf>.
* Prizmic, M. V., version 1 of this paper, 28 December 2026, doi:10.5281/zenodo.25712820.
* Prizmic, M. V., four Polish General Staff cipher telegrams of March 1920, 2026, doi:10.5281/zenodo.25708345.
