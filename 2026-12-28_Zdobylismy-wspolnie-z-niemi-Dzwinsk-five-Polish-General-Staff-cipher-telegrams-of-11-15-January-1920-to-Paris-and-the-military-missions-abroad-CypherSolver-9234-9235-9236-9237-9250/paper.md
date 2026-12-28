---
title: "„Zdobyliśmy wspólnie z niemi Dźwińsk”: five Polish General Staff cipher telegrams of 11–15 January 1920 to Paris and the military missions abroad, read with a known key (CAW-WBH I.301.8.652/1, pp. 7–23; CypherSolver audit nos. 9234, 9235, 9236, 9237, 9250)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "28 December 2026 · working paper, version 1"
---

# Summary

Five outgoing cipher telegrams of the Polish Supreme Command (Naczelne Dowództwo WP, Sztab Generalny) of 11–15 January 1920 survive as typed office copies, four of them with the Hughes tape on the back, in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 1, PDF pp. 7–17 and 22–23). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table, and with further values fixed by parallels in other telegrams, they say:

* **9250** (Ew/9 22/II, 11 January, to General Karnicki at Denikin's headquarters and the eleven Polish military posts in Europe): on 3 January, to make direct contact with the Latvians, Polish troops took Dźwińsk (Daugavpils) together with them, with large booty, and hold a line from the river Dubna through Wyszki; the rest of the front is quiet; the Lithuanian front runs 13–20 km west of the line Grodno – Wilno – Dźwińsk.
* **9234** (Ew/2 27/II, 12 January, to General Rozwadowski in Paris): report which Allied troops will occupy Silesia, the name of their commander and when they arrive; rumours here about a lieutenant or rittmeister: send his first name and posting.
* **9235** (Ew/7 30/II, 13 January, to Rozwadowski): report whether the changes the Supreme Command demanded in the agreement, that the Polish troops in Siberia be taken over by the French government, [were accepted], and the further fate of the agreement; report also whether the mission of […] and General Baranowski has left for Irkutsk at full strength.
* **9236** (Ew/8 61/II, 15 January, to Rozwadowski): when a common anti-Bolshevik front is discussed, neither the Czechoslovaks nor the Lithuanians are to be included in it.
* **9237** (Ew/7 63/II, 15 January, to Rozwadowski): a Bolshevik radio message of 13 January claims that Bolshevik troops have taken the Polish 5th Division prisoner at a station some versts from Krasnoyarsk; check this through General Janin in Irkutsk and report the result at once.

Of 385 code units, 275 (71.4%) read with values of grade A or B in the published key, and 351 (91.2%) when key values of grade C that fit every use, values supported by parallels in other telegrams, earlier proposals by agp1p7, and values forced by the word are added. Four telegrams are read to 90.3–94.4%; 9234 to 89.5%. Without the 9 units whose value rests on these telegrams alone, the total is 88.8%.

**Status.** These are not first decipherments: the key is not ours, and CypherSolver has shown rough machine look-ups of these pages, made from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`). The editors of the key had 9250 in hand: their note to unit 9347 (*sza*) quotes *Ło-ty-sza-mi* from "652/1 p. 8". As far as checked, no full text of any of the five has been published. The numbers are those of the CypherSolver audit; the entries are no longer in its catalogue.

# The documents

| No. | Register | Date | To | PDF pp. | Ind. | Units |
|------|------------|--------|--------------------------------|----------|------|------:|
| 9250 | Ew/9 22/II | 11 Jan | Karnicki and 11 posts | 7-10 | 1184 | 125 |
| 9234 | Ew/2 27/II | 12 Jan | Rozwadowski, Paris | 11-12 | 2415 | 76 |
| 9235 | Ew/7 30/II | 13 Jan | Rozwadowski, Paris | 13-14 | 2486 | 76 |
| 9236 | Ew/8 61/II | 15 Jan | Rozwadowski, Paris | 16-17 | 2486 | 36 |
| 9237 | Ew/7 63/II | 15 Jan | Rozwadowski, Paris | 22-23 | 1128 | 72 |

Each text was transcribed twice, from the office copy and from the telegraph tape (for 9250 the tape is p. 10). The two agree group for group; one doubtful figure on p. 8 is settled by the tape. For 9250, PDF p. 7 is the copy for General Karnicki in five-figure groups; it fails the *Kod St I* fit at every offset and is in another cipher, so it is not read here. PDF p. 9 is the address tape.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each text all 3,628,800 permutations were scored against the unit frequencies with `fit.py` of the CypherSolver target, without using any plaintext. The target's acceptance rule is a margin of at least 12 over the next different permutation and at least 15 above the best of ten shuffled controls. As a further control, 2,000 random orders were decoded for each text.

| Text | Digit order | Margin | Above null | Key A/B hits | Random: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9250 | 7906348512 | 211.5 | 301.7 | 92 of 125 | 34 (0/2000) |
| 9234 | 7163082954 | 125.1 | 160.3 | 53 of 76 | 27 (0/2000) |
| 9235 | 5467130829 | 126.3 | 216.4 | 57 of 76 | 23 (0/2000) |
| 9236 | 7549280613 | 44.6 | 66.6 | 25 of 36 | 13 (0/2000) |
| 9237 | 1650938724 | 122.7 | 171.7 | 48 of 72 | 21 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9.) The orders are those found by the 13 December audit from OCR; the fit on our transcriptions gives the same orders.

**Counting.** A unit counts as read if its key value is grade A or B; if its key value is grade C and fits every use (K); if it has a value that also makes sense in at least one independent telegram (P); if agp1p7 proposed the value earlier (X); or if the value is known only from the telegrams read here but is forced by the word (S). Conjectures (C) are shown in the texts but count as unread. The key's grade C value *nr* for unit 5772 is rejected: in four other telegrams it is a single digit ("z [..] lipca", "na [..]0 tysięcy").

| Text | Units | Key A/B | + K | + P | + X | + S | Read | % | % without S |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9250 | 125 | 92 | 5 | 14 | 2 | 0 | 113 | 90.4 | 90.4 |
| 9234 | 76 | 53 | 1 | 11 | 0 | 3 | 68 | 89.5 | 85.5 |
| 9235 | 76 | 57 | 6 | 5 | 1 | 2 | 71 | 93.4 | 90.8 |
| 9236 | 36 | 25 | 3 | 4 | 0 | 2 | 34 | 94.4 | 88.9 |
| 9237 | 72 | 48 | 6 | 8 | 1 | 2 | 65 | 90.3 | 87.5 |
| All | 385 | 275 | 21 | 42 | 4 | 9 | 351 | 91.2 | 88.8 |

A unit that is read is not always certain. The column "Key A/B" is the part that rests on the published key alone.

# Texts

Square brackets mark unread units or conjectures; round brackets mark supplied letters. Inflected endings that the code leaves out are supplied without a mark.

**9250.** *Celem nawiązania bezpośredniego kontaktu z Łotyszami 3-go stycznia zdobyliśmy wspólnie z niemi Dźwińsk. Wzięta duża zdobycz. […] z Ło[…]ich zajęliśmy linję: rz. Dubna – Wyszki – […]now[…]ska – […]icznki – […]ka. Pozostała linja frontu – spokój. Front litewski: 13 do 20 kilometrów na zachód od linji Grodno – Wilno – Dźwińsk, od Me-ry-za do […]i i wzdłuż […], na wschód od […] i na północ od […].*

"To make direct contact with the Latvians, on 3 January we took Dźwińsk together with them. Large booty was taken. [...] we occupied the line: river Dubna – Wyszki – [...] – [...] – [...]. Rest of the front: quiet. Lithuanian front: 13 to 20 kilometres west of the line Grodno – Wilno – Dźwińsk, from Me-ry-za to [...], along [...], east of [...] and north of [...]."

*Z niemi* is the 1920 spelling of *z nimi*, written as the key's *niemiec* cut by the length sign ^5. *Kontakt* (unit 4065) is the sense in all five places where the unit occurs; the word may be *łączność*. Unit 0148 is *rzeka* (rz. Ryta, rz. Siniucha, rz. Berezyna in other telegrams), and the Dubna and Wyszki fit the record of the operation: its aim was the line Krasław – river Dubna, and its right column was to reach the Dubna at Wyszki (Jēkabsons). The General Staff communiqué of 11 January, printed in *Gazeta Lwowska* of 13 January, reports a Bolshevik attack "wzdłuż rzeki Dubny" that broke down. The remaining open units are place names on the Latgale and Lithuanian lines; *Me-ry-za* is not identified.

**9234.** *Proszę zawiadomić telegraficznie: 1) jakie wojska koalicyjne będą [obsadz]ać Śląsk; 2) nazwisko [komender]ującego; 3) termin, kiedy te wojska przybędą. Są tu pogłoski o […]j [śmierci?] i porucznika lub rotmistrza […]i ([…] […] […] […] […]ka). Proszę o dalsze wiadomości telegraficznie szyfrem co do imienia i przydziału.*

"Please report by telegraph: 1) which Allied troops will [occupy] Silesia; 2) the name of [their commander]; 3) when these troops will arrive. There are rumours here about [...] [death?] and [that of?] a lieutenant or rittmeister [...] (five units, probably a name or description). Please send further news by telegraph in cipher about his first name and posting."

*Śląsk* (unit 9274) also stands in 6837 ("Na [Śląsk]u … trwają. Komisja koalicyjna …"). *Imie-* (unit 3389) is fixed by 6395, "7-go eskadry [imie]nia Kościuszki". The request fits a man whose rank is not even known.

**9235.** *Należy niezwłocznie za[telegraf]ować, czy zmian[…]y zażądane przez Naczdow w umowie, następujące: wojska polskie na Syberji zostaną przyjęte przez rząd francuski, oraz dalsze losy tej umowy. [Nadto] donieść, czy misja […]a [Targow]skiego i generała Baranowskiego wyjechała do Irkucka w pełnym składzie.*

"Report at once whether the changes in the agreement demanded by the Supreme Command, namely that the Polish troops in Siberia be taken over by the French government, [were accepted], and the further fate of this agreement. [Also] report whether the mission of [...] [Targow]ski and General Baranowski has left for Irkutsk at full strength."

*Bar-ano-w-ski*: unit 2348 is the impersonal ending *-ano* in two other telegrams. A Polish mission headed by Baranowski reached the Far East from Poland in February 1920 (article in *Acta Universitatis Lodziensis. Folia Historica*, <https://czasopisma.uni.lodz.pl/historica/article/download/4525/3979/13142>). *Targow-* (Józef Targowski) is a conjecture. Unit 7612 stands here inside *zmian[…]y* and in 9237 in *Jan-in*; one of the two is wrong.

**9236.** *Przy [om]awianiu wspólnego antybolszewickiego frontu nie należy włączać do onego frontu ani Czechosłowaków, ani Litwinów.*

"When a common anti-Bolshevik front is discussed, neither the Czechoslovaks nor the Lithuanians are to be included in that front."

*Ant-y-bolszewickiego* is forced by the split (unit 3045). *Czechosłowa-ków* assumes that unit 4681 is a length sign keeping eleven letters; this is not counted.

**9237.** *Według radjodepeszy bolszewickiej z dnia 13 stycznia wojska bolszewickie wzięły do niewoli piątą dywizję polską [otocz]oną w […] [eszelon]ach na stacji Ba[…] w […] wiorstach od [Krasno]jar[s]ka. Należy sprawdzić tę wiadomość za pośrednictwem generała Jan[in]a w Irkucku i o rezultacie natychmiast donieść.*

"According to a Bolshevik radio message of 13 January, Bolshevik troops have taken prisoner the fifth Polish division, [surrounded] in [...] [echelons] at the station Ba[...], [...] versts from [Krasno]yarsk. Check this through General Janin in Irkutsk and report the result at once."

*Piąt-ą* is the key's unit for *piątek* ("w najbliższy piątek", 6845) cut to four letters; *stacj-* is fixed by 7167 ("władze rumuńskie na stacji granicznej"); *wio-r-sta-ch* by 6691 ("za-ła-t-wio-ne"); *jar* by 6293 ("Jar-mo-lińce"). The Polish 5th Siberian Rifle Division capitulated at Klukvennaya station east of Krasnoyarsk on 10 January 1920, and was moving in some fifty echelons. The station's name, the number of versts and two other units are unread. *Irkuck* is counted as forced: it stands in 9235 and 9237, and General Janin, Allied commander in Siberia, was at Irkutsk in mid-January.

# New values

The data file `values.tsv` lists 78 entries with their evidence and tier. Those most useful for other telegrams (tier P): *rzeka* 0148, *linj-* 3726, *-icz* 2357, *oraz* 5944, *-zie* 1063, *-liś-* 5474, *wiadom-* 6869, *przyjęt-* 6816, *wspólne* 8813, *wspólnie* 7172, *pośrednictw-* 3365, *rezultat* 4611, *wyjech-* 8626, *spokój* 9289, *stacj-* 6099, *koalic-* 0498, *rotmistrz* 8533, *pogłos-* 5743, *przydział* 2883, *imie-* 3389, *Śląsk* 9274, *piątek* 9452, *wio* 8032, *jar* 9755, *wysz* 9009, *-ano* 2348, *włącz-* 8490, *Litw-* 9091, *Dubn-* 1977, *-ęły* 9585, *ść* 1845, *ry* 6230. Some parallels come from OCR rows of the CypherSolver audit, which are noisy; these are marked *OCR*. Values taken from other readers are marked with their source: *wziąć* 1475, *żąda* 1704 and *nawiązan* 2015 were proposed by agp1p7 (CypherSolver PR 3597), and *czechosłowac* 0910, *telegraficznie* 9732, the colon 8884 and the bracket 5210 were set in my readings of other telegrams of this series (doi:10.5281/zenodo.25707728, doi:10.5281/zenodo.25708345, and unpublished notes).

# Search for earlier work

Checked on 28 December 2026, 09:00–09:40 UTC: CypherSolver at commits 8c5f252 and 86d997c (all files, by register number, opening groups and three-group runs); its issues and pull requests; the AI Decipherment Register; Zenodo (catalogue numbers, shelfmark, names, *Kod St I*); web searches. Not checked: *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III (1961, 1964); the online files of the Piłsudski Institute of America item by item (fonds 701, and fonds 003, the Rozwadowski papers of 1920–1921, which hold reports of the Polish Military Mission in Paris). A clear copy or an earlier print may therefore exist.

# Data and credits

The transcriptions, values and `check.py`, which recounts every figure above, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926); the 113 kodst1920b telegrams used as parallels were transcribed and read by agp1p7. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.652, part 1.
* *Gazeta Lwowska*, no. 9, 13 January 1920 ("Z frontów", communiqué of 11 January), Jagiellonian Digital Library, <https://jbc.bj.uj.edu.pl/Content/30151>.
* Jēkabsons, Ē., "Operacja „Zima”. Współpraca polsko-łotewska w wyzwoleniu Łatgalii", Instytut Pamięci Narodowej, <https://ipn.gov.pl/pl/historia-z-ipn/129872>.
* *Acta Universitatis Lodziensis. Folia Historica*, article on the battalion of the 5th Division that returned to Poland from the Far East, <https://czasopisma.uni.lodz.pl/historica/article/download/4525/3979/13142>.
* "Ewakuacja Koleją Transsyberyjską 5. Dywizji Strzelców Polskich. Walki odwrotowe (1919–1920) i kapitulacja dywizji", *Acta Universitatis Lodziensis. Folia Historica*, <https://czasopisma.uni.lodz.pl/historica/article/view/3227>.
* Prizmic, M. V., "Komendant Piłsudski będzie 26.I", 2026, doi:10.5281/zenodo.25707728.
* Prizmic, M. V., four Polish General Staff cipher telegrams of March 1920, 2026, doi:10.5281/zenodo.25708345.
