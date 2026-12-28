---
title: "„Staram się falę odwrotową …”: five Polish Supreme Command cipher telegrams of 17–23 July 1920, from the loss of Wilno to the request for an armistice, read with a known key (CAW-WBH I.301.8.640/5, pp. 25–45; CypherSolver audit nos. 9362, 9372, 9373, 9374, 9375)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "28 December 2026 · working paper, version 1"
---

# Summary

Five outgoing cipher telegrams of the Polish Supreme Command (Naczelne Dowództwo WP) from the week of 17–23 July 1920 survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 5, PDF pp. 25–26, 29–31, 37, 41–42, 44 and 45). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Four are circulars on the war situation, sent to eighteen posts from Paris to Sevastopol; the fifth goes from General Rozwadowski to the Polish military mission in Paris. They say:

* **9372** (17 July): the Supreme Command had proposed that Lithuanian troops take over Wilno, but the Lithuanians entered the city together with the Bolsheviks; the Council of National Defence has agreed to Lloyd George's intervention for peace.
* **9373** (19 July): attacks on four armies beaten off, the Zbrucz line held, fighting around Dubno.
* **9374** (21 July): Lida lost; fighting east of Nowogródek, Baranowicze and the Ogiński Canal; the Soviet answer is awaited.
* **9375** (22 July): Grodno lost and the Niemen crossed; withdrawal from Dubno towards Brody; a regiment of Don Cossacks has come over; all parties agree to a government of national defence.
* **9362** (23 July, Rozwadowski): I took over as chief of staff on 22 July and am trying to stem the retreat by counter-attacks; on England's initiative we had to ask the Soviets for an armistice, with a reply by 3 a.m. on 25 July.

Of 619 code units, 471 (76.1%) read with values of grade A or B in the published key, and 600 (96.9%) when values supported by parallels or forced by the word are added. Every telegram is read to at least 94.3%. Without the 15 places whose value rests on these telegrams alone the total is 94.5%, and no telegram falls below 91.9%.

**Status.** These are not first decipherments: the key is not ours, and CypherSolver has shown rough machine look-ups of these pages, made from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`). As far as checked, no full text of any of the five has been published, but the main printed collection, *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III (1964), was not seen, and a print or a clear copy may exist. The numbers are those of the CypherSolver audit; the entries are no longer in its catalogue.

# The documents

| No. | Dispatch | Register | Date (1920) | To | PDF pp. | Indicators | Units |
|----|-----|-------|------|----------------|-----|------|---:|
| 9372 | 30230 | 30432/II | 17 July | circular, 18 posts | 25–26 | 1194; 2222 | 149 |
| 9373 | 30246 | 30464/II | 19 July | circular, 18 posts | 29–31 | 1193 | 83 |
| 9374 | 30832 | 31137/II | 21 July | circular, 18 posts | 37, 45 | 1128 | 89 |
| 9375 | 30869 | 31162/II | 22 July | circular, 18 posts | 41–42 | 1150; 0000 | 175 |
| 9362 | 31178 | 31178/II | 23 July | military mission, Paris | 44 | 4073; 1111 | 123 |

The circulars survive in two typed sheets each, one with the list of addressees and one for General Borowski in Gdańsk; the sheets agree group for group wherever both are legible. For 9373 and 9374 the telegraph tape is preserved as well. Page 45, the Gdańsk sheet of 9374, carries the docket number 31178/II, which belongs to 9362. 9362 is a single copy, signed for Rozwadowski; it was read twice. No group is lost. The number of groups agrees with the counts pencilled on the sheets.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and the ten digits are replaced by a permutation (Vander Galien's model). For each part all 3,628,800 permutations were scored against the unit frequencies with `fit.py` of the CypherSolver target, without using any plaintext. The target's acceptance rule is a margin of at least 12 over the next different permutation and at least 15 above the best of ten shuffled controls. As a further control 2,000 random orders were decoded for each part.

| Part | Digit order | Margin | Above null | Key A/B hits | Random: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9372 (1) | 5243179680 | 105.6 | 165.2 | 50 of 72 | 24 (0/2000) |
| 9372 (2) | 2019546378 | 123.3 | 192.4 | 62 of 77 | 21 (0/2000) |
| 9373 | 9214807536 | 144.7 | 227.7 | 67 of 83 | 26 (0/2000) |
| 9374 | 2856930147 | 103.2 | 218.8 | 70 of 89 | 26 (0/2000) |
| 9375 (1) | 8279503146 | 123.5 | 204.4 | 66 of 84 | 23 (0/2000) |
| 9375 (2) | 6714852903 | 136.1 | 216.2 | 69 of 91 | 34 (0/2000) |
| 9362 (1) | 7540381269 | 138.4 | 196.4 | 57 of 73 | 21 (0/2000) |
| 9362 (2) | 2416370859 | 56.9 | 87.4 | 31 of 50 | 14 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9.)

**A change of key inside the telegram.** Three of the five change their digit order part-way, after 73 to 85 groups, at a group of four equal figures (2222, 0000, 1111) that serves as the new indicator. Decoded with the order of the other part, each half gives only chance hits (8 to 11). Such changes are known from other telegrams of the series (6256, 6291). In all three cases the last units before the change spell a word that has nothing to do with the message: *pi-ta-gor-as*, *v-ir-tu-s*, *n-bu-la* (Pitagoras, Virtus, Nebula). On p. 25 the clerk has pencilled a stroke exactly where *Pitagoras* begins and a box around 2222. We take these words as filler. The published readings of other telegrams have words such as *Villa*, *Concordia*, *Femina*, *Lotos* and *Talus* at similar places. The *Paris* that stands before the key change in 9282, whose meaning we left open in an earlier paper, may be another.

**Counting.** A unit counts as read if its key value is grade A or B; if it has a value that also makes sense in at least one independent telegram (P); if its key value is grade C and fits here (C); or if the value is known only from the telegrams read here but is forced by the word (S). A length sign after an unread entry counts as unread. Filler units are counted like the others.

| Text | Units | Key A/B | + C | + P | + S | Read | % | % without S |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 9372 | 149 | 111 | 11 | 19 | 4 | 145 | 97.3 | 94.6 |
| 9373 | 83 | 67 | 6 | 8 | 1 | 82 | 98.8 | 97.6 |
| 9374 | 89 | 70 | 4 | 10 | 3 | 87 | 97.8 | 94.4 |
| 9375 | 175 | 135 | 10 | 21 | 4 | 170 | 97.1 | 94.9 |
| 9362 | 123 | 88 | 10 | 15 | 3 | 116 | 94.3 | 91.9 |
| All | 619 | 471 | 41 | 73 | 15 | 600 | 96.9 | 94.5 |

The column "Key A/B" is the part that rests on the published key alone. Some of the parallels behind P are OCR rows of the CypherSolver audit, which are noisy; the data file marks them *ocr*.

# Texts

Square brackets mark unread or doubtful units, round brackets supplied letters; ‖ is the change of key, with the filler word left out. Inflected endings that the code leaves out are supplied without a mark. *Naczdow* is the Supreme Command.

**9372**, 17 July. *Pomimo że Naczdow, mając na [względzie] bezpieczeństwo miasta, zwróciło się do dow(ództwa) litewskiego z propozycją zajęcia Wilna przez wojska litewskie, Li(twini) wkroczyli do miasta razem z bolszewikami. Po zaciętych […]ch walkach oddziały nasze opuściły Wilno. ‖ 15 lipca Li(twini) zaatakowali nas w kierunku po Orany. Ataki odparto. Pokój Litwy z Sowietami jest faktem dokonanym. Na reszcie frontu wszystkie ataki bolszewików zostały odparte. Odwrót trwa dalej. Rada Obrony Państwa zgodziła się na interwencję Lloyd George'a w sprawie pokoju z bolszewikami.*

"Although the Supreme Command, having [regard to] the safety of the city, had turned to the Lithuanian command with the proposal that Lithuanian troops should occupy Wilno, the Lithuanians entered the city together with the Bolsheviks. After stubborn […] fighting our units left Wilno. On 15 July the Lithuanians attacked us in the direction of Orany. The attacks were beaten off. Peace between Lithuania and the Soviets is an accomplished fact. On the rest of the front all attacks of the Bolsheviks were beaten off. The retreat goes on. The Council of National Defence has agreed to Lloyd George's intervention in the matter of peace with the Bolsheviks."

This is the Polish command's account for its own attachés. The press of the time tells a similar story: the *Kurjer Lwowski*, as reprinted in the *Goniec Częstochowski* of 29 July 1920, has Lithuanian and Bolshevik units entering from two sides at almost the same time, with street fighting, and both holding Orany. The unread adjective before *walkach* may therefore be *ulicznych* ("street"), but nothing in the code proves it. The abbreviation *Li.* is written as the syllable *li* with a full stop; at the second place it is *li* followed by a unit the key gives as *ich*, which we cannot explain.

**9373**, 19 July. *Na […] 6-go, 2, 3 i 4 armji wszystkie ataki bolszewików zostaną odparte. Linja rzeki Zbrucza całkowicie utrzymana. W rejonie Dubna (zajętego przez nas) walki, pomyślne dla […]. 1-go armja w dalszym odwrocie. W kraju werbunek do armji ochotniczej postępuje nadal.*

"On the […] of the 6th, 2nd, 3rd and 4th armies all attacks of the Bolsheviks [have been] beaten off. The line of the river Zbrucz is fully held. In the region of Dubno (occupied by us) fighting, favourable to […]. The 1st Army is still retreating. At home recruiting for the Volunteer Army goes on."

The opening is spelled *n-a-cką*, which the key reads but which is no word; "front" or "sector" would suit the sense. The code has *zostaną* ("will be"), where the sense wants *zostały* ("were"). A Polish communiqué of 18 July, carried by Reuter, also reports Dubno retaken.

**9374**, 21 July. *Armja nasza na północnym odcinku frontu w dalszym odwrocie. Bolszewicy zajęli Lidę. W centrum walki na wschód od Nowogródka, Baranowicz i kanału Ogińskiego. Na południu sforsowaliśmy linję [Ikwy]. Bolszewicy bezskutecznie starają się przekraczać Zbrucz. Rząd i […], w oczekiwaniu odpowiedzi od Sowietów, czynią wszystkie dalsze kroki, by fronty wzmocnić.*

"Our army on the northern sector of the front is still retreating. The Bolsheviks have taken Lida. In the centre, fighting to the east of Nowogródek, Baranowicze and the Ogiński Canal. In the south we have forced the line of the [Ikwa]. The Bolsheviks are trying without success to cross the Zbrucz. The government and […], while awaiting the answer of the Soviets, are taking every further step to strengthen the fronts." The river in the south is a guess; *Styr* would also fit.

**9375**, 22 July. *Bolszewicy zajęli Grodno i przeprawili się przez Niemen. Kontrakcja w toku. Nieprzyjaciel po zajęciu Grodna atakuje w kierunku na […]. W rejonie Dziatłowicz odrzuc[ono atakują]cego nieprzyjaciela. Na Styrze zacięte walki, wszystkie ataki odparto. W rejonie […] przesze(dł) do nas pułk kozaków dońskich. ‖ Pod naporem przeważających sił bolszewickich oddziały nasze wycofały się z rejonu Dubna w kierunku na Brody. Brygada jazdy, która przekroczyła Zbrucz, została z ciężkiemi stratami odrzuconą za linję. Wszystkie stronnictwa [wraz] z P.P.S. zgodziły się na utworzenie rządu koalicyjnego w charakterze rządu obrony narodowej. Nowy rząd rozpocz(nie) rokowania z rządem Sowietów.*

"The Bolsheviks have taken Grodno and crossed the Niemen. A counter-attack is under way. The enemy, having taken Grodno, is attacking in the direction of […]. In the region of Dziatłowicze the attacking enemy was thrown back. On the Styr stubborn fighting, all attacks beaten off. In the region of […] a regiment of Don Cossacks came over to us. Under the pressure of superior Bolshevik forces our units withdrew from the region of Dubno in the direction of Brody. A cavalry brigade which had crossed the Zbrucz was thrown back behind the line with heavy losses. All parties, [including] the P.P.S., have agreed to the formation of a coalition government with the character of a government of national defence. The new government will begin negotiations with the government of the Soviets."

The government of Wincenty Witos was appointed on 24 July. *Dziatłowicze* rests on one syllable of tier S; the printed communiqués mention an attack beaten off at Dziatłowicze station on the river Cna (seen in an extract only).

**9362**, 23 July. *[Zameldować] natychmiast marszałkowi Foch'owi i generałowi Pomiankowskiemu, że objąłem 22 lipca szefostwo sztabu armji. Rozwadowski. Staram się falę odwrotową [wstrzymać silne]mi kontratakami na linji Niemna, Szczary i Styru lub Stochodu, a dalej Zbrucza. ‖ Musieliśmy z inicjatywy Anglji zwrócić się do Sowietów o rozejm, zażądaliśmy odpowiedzi do 25 lipca trzecia rano. Wy […] zostajecie w Paryżu jako […] łącznikow(y) z marszałkiem […] do […] dyspozycji.*

"[Report] at once to Marshal Foch and General Pomiankowski that on 22 July I took over as chief of the staff of the army. Rozwadowski. I am trying to [stop] the wave of retreat by [strong] counter-attacks on the line of the Niemen, the Szczara and the Styr or Stochód, and further the Zbrucz. On the initiative of England we had to turn to the Soviets for an armistice; we have demanded an answer by three in the morning on 25 July. You […] remain in Paris as […] liaison […] with the Marshal […] at […] disposal."

Two facts outside the code confirm this reading. Rozwadowski was appointed on 22 July 1920. And his radiotelegram of 22 July to the Soviet command, printed in the *Kurjer Lwowski* of 29 July, proposes an armistice and asks for the answer by the 25th at 3 a.m. That print fixes the numerals and the words *rano* and *trzecia*. The new chief of staff tells the Paris mission that the step was taken because England wished it.

# New values

The data file `values.tsv` lists 81 entries with their evidence. Those most useful for other telegrams: *nieprzyjaciel* 9164 and 9393, *rządem* 4850, *odrzuc-* 7495, *ciężki-* 9745, *strat-* 5379, *przeważając-* 3224, *napor* 5906, *skuteczn-* 5969, *czyn-* 0429, *oczekiwa-* 8607, *któr-* 0226, *propozyc-* 9854, *interwen-* 3490, *fakt* 6952, *reszt-* 0861, *miast-* 6591, *litew-* 4971, *narod-* 1817, *rozpocz-* 5696, *musi* 9887, *inicjatywy* 0012, *Pomia(n-kowski)* 7147, *Rozwa(-dow-ski)* 1940, *Stochód* 5685, *Dubno* 1977, *Nowogródek* 4655.

One value of the key should be changed. Unit 0896, given as *oświadcz* (grade C), is *żąda*: "żądanie odrzucono" (6421), "proszę żądać od Sowietów" (6289), "żądać demobilizacji" (6291), "zażądała" (6837), and here "zażądaliśmy odpowiedzi". The values *krocz* 9036 and *linja* 6184 were proposed earlier by agp1p7 (CypherSolver PR 3597).

# Search for earlier work

Checked on 28 December 2026: CypherSolver at commit 86d997c (all files, by number and by opening groups), its issues and pull requests; public repositories of other solvers; Zenodo; the AI Decipherment Register; web searches by content and register number. Not checked: *Dokumenty i materiały*, vols. II–III; *Bitwa warszawska. Dokumenty operacyjne*; the daily communiqués of 17–23 July 1920 in full; the files of the Piłsudski Institute of America (fonds 701), which hold clear copies of some other telegrams of this series.

# Data and credits

The transcriptions, values and `check.py`, which recounts every figure in the tables, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926); 113 other telegrams used as parallels were read by agp1p7. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 5 (official scan, archived by the Internet Archive, 3 July 2020).
* *Goniec Częstochowski*, no. 170, 29 July 1920. <https://sbc.org.pl/Content/236094/PDF/Goniec_Czestochowski_Nr_170_1920.pdf>
* *Kurjer Lwowski*, no. 184, 29 July 1920. <https://jbc.bj.uj.edu.pl/Content/110375>
* "The Polish War" (Reuter), *Dominion*, 21 July 1920. <https://paperspast.natlib.govt.nz/newspapers/DOM19200721.2.47>
* "100 lat temu gen. Tadeusz Rozwadowski został szefem Sztabu Generalnego", dzieje.pl, 2020.
* *Pierwsza wojna polska (1918–1920). Zbiór wojennych komunikatów prasowych Sztabu Generalnego*, Warsaw 1920.
* Prizmic, M. V., four Polish General Staff cipher telegrams of March 1920, 2026, doi:10.5281/zenodo.25708345.
* Prizmic, M. V., "Komendant Piłsudski będzie 26.I", 2026, doi:10.5281/zenodo.25707728.
* Prizmic, M. V., "Interwenjować … u marszałka Focha": five Polish General Staff cipher telegrams of January and March 1920 (with 9282), 2026, <https://github.com/markprizmic1-source/preprints>.
