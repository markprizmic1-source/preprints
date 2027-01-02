---
title: "„Niemcy ładują broń i amunicję dla Sowieców”: five Polish General Staff cipher telegrams of 11–13 July 1920, the week of the Spa Conference, read with a known key (CAW-WBH I.301.8.640/4, pp. 111–126; CypherSolver audit nos. 9405, 9406, 9408, 9409, 9410)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Five outgoing cipher telegrams of the Polish Supreme Command, dated 11 to 13 July 1920, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 4, PDF pp. 111–126). Two are circular war reports; three went only to General Tadeusz Rozwadowski, who was with the Polish delegation at the Spa Conference. They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table, and with further values fixed by parallels in other telegrams, they say:

* **9405** (28790, 11 July, circular): a planned retreat on the whole front, with the railways destroyed behind the army; volunteers are coming forward in large numbers.
* **9406** (29106, 11 July, to Rozwadowski): a report, "not yet fully checked", that the Germans are massing troops along the whole Polish border, to reach 200,000 men.
* **9408** (29169, 12 July, circular): Sarny lost; Równe held for a time and emptied of war material; retreat to the Minsk fortifications; a "people's war" proclaimed at home; the Polish Socialist Party joins the recruiting.
* **9409** (28600a, 13 July, to Rozwadowski): according to the attaché in Stockholm, the Germans are loading arms and ammunition for the Soviets at Hamburg and Stettin.
* **9410** (29176, 12 July, to Rozwadowski): no report of the sessions has been received; prompt bulletins are wanted.

Of 388 code units, 282 (72.7%) read with values of grade A or B in the published key, and 371 (95.6%) when fitting key values of grade C and values supported by parallels are added. Each telegram is read to at least 94.2%. Without the values that rest on one place only the total is 93.8%, and 9410, the shortest, is the weakest (90.9%).

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:59 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9408 (28 December, 14:03 UTC). For 9405, 9406, 9410 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication for 9405, 9410. For 9409 they give no date.

**Status.** These are not first decipherments. The key is not ours, CypherSolver has shown rough machine look-ups of these pages since 13 December 2026 (`research/audit_2026-12-13_kodst/fits.tsv`), and the notes in its key quote phrases from pp. 111, 113 and 115, so its editors had read part of 9405. As far as checked, no full text of any of the five was found. Much of the war news in 9405 and 9408 was public at the time in other words (see "Comparison").

# The documents

| No. | Telegram (docket) | Date (1920) | To | PDF pp. | Indicators | Units |
|-----|-----------------|-------|--------------------|--------|-----------|------:|
| 9405 | 28790 (28599/II) | 11 Jul | Rozwadowski, Spa; Borowski, Danzig; 17 posts | 111–115 | 1162, 4659 | 112 |
| 9406 | 29106 (28808/II) | 11 Jul | Rozwadowski | 116 | 4678 | 52 |
| 9408 | 29169 (28836/II) | 12 Jul | as 9405 | 121–123 | 4629, 1147 | 137 |
| 9409 | 28600a (28837/II) | 13 Jul | Rozwadowski | 124 | 4637 | 65 |
| 9410 | 29176 (28842/II) | 12 Jul | Rozwadowski | 126 | 4696 | 22 |

Both circulars were enciphered twice, once for Spa and once for Danzig and the other posts, with different digit orders. In each pair the two cipher texts give the same code units from beginning to end, which checks both the transcription and the digit orders. Pages 111–113 carry the same groups, as do 122 and 123; page 114 is the address list. No group is illegible.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each stretch of text all 3,628,800 permutations were scored against the unit frequencies with `fit.py` of the CypherSolver target, without using any plaintext. The target's acceptance rule is a margin of at least 12 over the next different permutation and at least 15 above the best of ten shuffled controls. Every stretch passes.

**Key changes.** 9408 changes its digit order twice in each version. Each change is announced by a padding word spelled in syllables and a group of one repeated digit; the words that can be read are *misericordia* and *na-x-os*. The group after the marker is already text: in both versions it gives the same unit. Padding and markers are not counted.

| Stretch | Groups | Digit order | Margin | Above null | Key A/B | Random max |
|----------------------|-------:|-------------|-------:|---------:|--------:|------------:|
| 9405, p. 111 | 112 | 7906348512 | 180.6 | 270.0 | 91 | 31 (0/2000) |
| 9405, p. 115 | 112 | 2197354086 | 180.6 | 270.0 | 91 | 30 (0/2000) |
| 9406, p. 116 | 52 | 2197354086 | 81.2 | 110.2 | 32 | 18 (0/2000) |
| 9408, p. 122, part 1 | 42 | 5638412097 | 58.2 | 77.2 | 34 | 15 (0/2000) |
| 9408, p. 122, part 2 | 57 | 2179058346 | 74.4 | 117.1 | 41 | 18 (0/2000) |
| 9408, p. 122, part 3 | 38 | 5680491732 | 32.6 | 52.9 | 26 | 13 (0/2000) |
| 9408, p. 121, part 1 | 42 | 9685107432 | 58.2 | 77.2 | 34 | 14 (0/2000) |
| 9408, p. 121, part 2 | 57 | 5806239714 | 74.4 | 117.1 | 41 | 18 (0/2000) |
| 9408, p. 121, part 3 | 38 | 1406789532 | 32.6 | 52.9 | 26 | 13 (0/2000) |
| 9409, p. 124 | 65 | 0257389146 | 132.6 | 172.0 | 46 | 19 (0/2000) |
| 9410, p. 126 | 22 | 9685107432 | 24.8 | 29.4 | 14 | 11 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9. "Key A/B" counts the groups that hit a unit of grade A or B; "Random max" is the best of 2,000 random orders, with the number that reach the real count.)

**Counting.** A unit counts as read if its key value is grade A or B; if its key value is grade C and fits here (K); if it was proposed in the author's companion readings of the same series and fits here (X); or if it is new here, either supported by another telegram or a clear 1920 copy (P) or resting on one place, forced by the word or by a known fact (S). Conjectures and open units are not read.

| Text | Units | Key A/B | + K, X | + P | + S = read | Conj. | Open |
|---|---:|---:|---:|---:|---:|---:|---:|
| 9405 | 112 | 91 (81.2%) | 99 (88.4%) | 107 (95.5%) | 108 (96.4%) | 2 | 2 |
| 9406 | 52 | 32 (61.5%) | 42 (80.8%) | 49 (94.2%) | 49 (94.2%) | 1 | 2 |
| 9408 | 137 | 99 (72.3%) | 116 (84.7%) | 127 (92.7%) | 131 (95.6%) | 5 | 1 |
| 9409 | 65 | 46 (70.8%) | 54 (83.1%) | 61 (93.8%) | 62 (95.4%) | 3 | 0 |
| 9410 | 22 | 14 (63.6%) | 19 (86.4%) | 20 (90.9%) | 21 (95.5%) | 1 | 0 |
| All | 388 | 282 (72.7%) | 330 (85.1%) | 364 (93.8%) | 371 (95.6%) | 12 | 5 |

A unit that is read is not always certain: the column "Key A/B" is the part that rests on the published key alone.

# Texts

Square brackets mark unread units […] or conjectures [word]; round brackets mark endings that the code leaves out, where the supply matters.

**9405.** *Na całym froncie wojska nasze w [stał]ym kontakcie z nieprzyjacielem przeprowadzają planowy odwrót na wskazane pozycje, niszcząc za sobą wszystkie obiekty kolejowe. Podczas ostatnich walk nieprzyjaciel poniósł bardzo ciężkie straty. Zaciąg do armji ochotniczej odbywa się bardzo pomyślnie. Całe organizacje i zrzeszenia zgłaszają się gremjalnie do służby wojskowej. W ciągu 2 dni n(a) teren(ie) […] za[pisa]ło się około […] tysięcy ochotników.*

"Along the whole front our troops, in [constant] contact with the enemy, are carrying out a planned retreat to the positions assigned, destroying all railway installations behind them. In the latest fighting the enemy suffered very heavy losses. Recruiting for the Volunteer Army is going very well. Whole organisations and associations are coming forward in a body for military service. In 2 days about […] thousand volunteers [enrolled] in the area of […]."

The adjective before "contact" may also be *ścisłym* ("close"). The place and the number of thousands are open.

**9406.** *Według jeszcze niezupełnie sprawdzonych wiadomości […]etów, na całym pograniczu polskim koncentrują Niemcy wojska, których sił(a) dojść ma do 200 tysięcy ludzi. W okolice Flatak i Glogau przybyły większe oddziały […].*

"According to reports from […], not yet fully checked, the Germans are concentrating troops along the whole Polish border, whose strength is to reach 200,000 men. Larger units of […] have arrived in the area of Flatak and Glogau."

"Flatak" is spelled *fl-a-ta-k*; Flatow (Złotów), on the border, is probably meant. The last word should be an arm, cavalry or artillery. The telegram passes on a report that its senders had not verified, and nothing here shows that the report was true.

**9408.** *Na całym froncie planowy odwrót na wskazane pozycje. Na północy odzyskaliśmy stacje Nowo-Święcian(y). Oddziały nasze cofają się na linję umocnień Mińska. Bolszewicy zajęli Sarny. Po skutecznym atak(u) zajęliśmy przejściowo Równo, ewakuując z miasta wszystek materjał wojenny. W walkach pod Równem armja konna Budiennego poniosła [ciężkie] straty i […]owo została rozproszona. W kraju Pols[ka …]a [proklam]uje wojnę ludową w imię niepodległości Polsk(i). P.P.S. [zgłasz]a się do akcji werbunkowej.*

"A planned retreat to the positions assigned along the whole front. In the north we have retaken the station(s) of Nowo-Święciany. Our units are falling back on the fortified line of Minsk. The Bolsheviks have taken Sarny. After a successful attack we held Równe for a time and evacuated all war material from the town. In the fighting near Równe Budyonny's Cavalry Army suffered [heavy] losses and was […] scattered. At home the Pol[ish …] [proclaims] a people's war in the name of Poland's independence. The P.P.S. [is joining] the recruiting drive."

P.P.S. is the Polish Socialist Party. Who proclaims the "people's war" is not settled: the subject is a feminine noun after *Polska*, perhaps a party or "the Left". "All" (*wszystek*) is taken from the public communiqué quoted below and counted as S.

**9409.** *W uzupełnieniu tutejszego nru 27861/II z 9.VII. Komunikuje się, że według [późniejsz]ej wiadomości, otrzymanej od attaché ze Sztokholmu, Niemcy ładują broń i amunicję dla Sowieców w Hamburgu, Szczecinie. Okręty [wkrótce odchodzą]. Nazwy ich nieznane.*

"Further to our no. 27861/II of 9 July: it is reported that, according to a [later] message from the attaché in Stockholm, the Germans are loading arms and ammunition for the Soviets at Hamburg and Stettin. The ships [leave soon]. Their names are not known."

No. 27861/II is CypherSolver audit no. 9404. A clear received copy is in the Piłsudski Institute of America (file 701-003-002-013, PDF p. 45): it reports 400,000 rifles and 200 million rounds bought in Germany for Soviet Russia, to be loaded at Hamburg or Lübeck. Its content is also cited by Szczepański (2011, note 14). Telegram 9409 is its sequel, and that clear copy supports six of the values used here.

**9410.** *Dotychczas nie otrzyman(o) żadnego sprawozdania z posiedzeń. Pożądane [codzienn]e, niezwłoczne komunikaty.*

"So far no report of the sessions has been received. [Daily,] prompt bulletins are wanted."

The sessions are presumably those of the Spa Conference (5–16 July 1920). *Sprawozdania* is counted as S; *doniesienia* would mean nearly the same.

# Comparison with the public communiqués

The daily press communiqués of the General Staff were collected by Pomarański in 1920. Nos. 588 to 593 (7–12 July) were compared. No. 591 (10 July) says that Sarny was occupied by the enemy and that Gen. Raszewski's army held Równe "przejściowo" and carried off all the war material there. No. 592 (11 July) reports very heavy losses of Budyonny's cavalry near Równe, and fighting on the fortifications covering Minsk. So the military news of 9408, and in general terms that of 9405, was public. The recruiting, the P.P.S., the "people's war", and the subjects of 9406, 9409 and 9410 are not in those six communiqués.

# Search for earlier work

Checked on 28 December 2026 (08:56–10:12 UTC): CypherSolver, last at commit 91c49c6c4 (by audit, telegram and docket number and by runs of cipher groups), its issues and pull requests; public repositories of other solvers; a GitHub code search for docket 28836/II; Zenodo; the AI Decipherment Register; web searches; file 701-003-002-013 of the Piłsudski Institute of America, which holds clear copies of other telegrams of this series; and 168 further files of that institute by telegram number. Clear copies there can carry garbled numbers (telegram 28335 is headed "28885/II"), so a copy of one of the five may have been missed. Not checked: the files of the attaché in Brussels, who also received 9405 and 9408; *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III; *Bitwa warszawska. Dokumenty operacyjne*; newspapers of 10–13 July 1920.

# Data and credits

The transcriptions, values and `check.py`, which recounts the figures above and re-derives the digit orders, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and the later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926); the telegrams of `kodst1920b`, used as parallels, were read by agp1p7. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.640, part 4.
* Piłsudski Institute of America, New York, fonds 701, file 701-003-002-013. <https://archiwa.pilsudski.org>
* Pomarański, S. (ed.), *Pierwsza wojna polska (1918–1920). Zbiór wojennych komunikatów prasowych Sztabu Generalnego*, Warsaw 1920. <https://jbc.bj.uj.edu.pl/Content/367791>
* Szczepański, J., in *Res Historica* 31 (2011), note 14.
* CypherSolver, targets `kodst1920`, `kodst1920b`; `research/audit_2026-12-13_kodst` (accessed 28 December 2026).
* Prizmic, M. V., "Przystąpiliśmy do ewakuacji Kijowa": five Polish General Staff cipher telegrams of 14–24 June 1920, 2026, doi:10.5281/zenodo.25713049.
* Prizmic, M. V., "Zarządziło opuszczenie Wilna": six Polish General Staff cipher telegrams of 13–16 July 1920, 2026, doi:10.5281/zenodo.25712975.
* Prizmic, M. V., "Staram się falę odwrotową …": five Polish Supreme Command cipher telegrams of 17–23 July 1920, 2026, doi:10.5281/zenodo.25712871.
