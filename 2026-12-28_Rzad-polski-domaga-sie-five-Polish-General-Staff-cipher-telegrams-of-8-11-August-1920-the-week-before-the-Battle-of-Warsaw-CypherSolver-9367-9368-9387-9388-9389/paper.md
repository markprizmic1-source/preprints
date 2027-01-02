---
title: "„Rząd polski domaga się …”: five Polish General Staff cipher telegrams of 8–11 August 1920, the week before the Battle of Warsaw, read with a known key (CAW-WBH I.301.8.640, part 5, pp. 107–123; withdrawn CypherSolver nos. 9367, 9368, 9387, 9388, 9389)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Five outgoing telegrams of the Polish Supreme Command (Naczelne Dowództwo WP, Oddział II), sent between 8 and 11 August 1920, survive as typed office copies (one with its Hughes tape) in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 5, PDF pp. 107–123). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). The digit order of each sheet was re-derived from the code's vocabulary alone and checked against random orders. Read with the published table and with values supported by parallels, the texts give:

* **34271** (8 Aug, circular to eighteen posts): the Polish government has sent Moscow a note which, stating that the Soviets are trying to prolong the war, agrees to simultaneous talks on peace and an armistice in Minsk, demands that offensive action stop on both sides once negotiations begin, and rejects any discussion aimed at interfering in Poland's internal affairs.
* **34290** (8 Aug, to London, Brussels, Washington and Paris): volunteer units raised under the instruction Ew.2 no. 31148/II are reinforcements formed at Poland's expense and must not be identified with planned Allied aid; report the result and when the first units will be ready.
* **35160** (10 Aug, circular): Bolshevik cavalry has taken a town (probably Przasnysz); hard fighting around Małkinia; in the centre our units are leaving the Bug line for the ordered regrouping; fighting favourable to us on the Seret and Strypa.
* **34298** (11 Aug, to Paris and Stockholm): Colonel Respaldiza is to travel from Stockholm via Paris and await orders to take over urgently as deputy in the purchasing mission.
* **34456** (9 Aug, to Captain Morstin in Paris, read in part): "We are working in the closest understanding with General Weygand"; the Bolsheviks are beginning to wear out; send Pol here at once.

Of 387 code units, 292 (75.5%) read with grade A or B values of the published key; 374 (96.6%) read when supported values are added. By words, four of the five telegrams read to 92.5–100%; 34456 reads to 75.0% (89.3% with conjectures).

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:37 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9367 (28 December, 14:03 UTC). For 9368, 9388 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication for 9388. For 9387, 9389 they give no date.

**Status.** These are not first decipherments: the key is Vander Galien's, and CypherSolver has shown rough machine lookups of these pages since 13 December 2026 (its audit of 13 December 2026, file `fits.tsv`), when the five were withdrawn from its catalogue (old nos. 9367, 9368, 9387, 9388, 9389). As far as checked (CypherSolver catalogue, targets, research files, issues and pull requests to commit 361f4c7; Zenodo; the AI Decipherment Register; repositories of other solvers; web searches; the Piłsudski Institute of America, fonds 701), no reading of any of the five was found. **Not checked:** *Dokumenty i materiały do historii stosunków polsko-radzieckich* vol. III (1964) and *Bitwa warszawska 1920. Dokumenty operacyjne* (1995–96), which print staff telegrams of these days; 34271 and 34456 should be looked up there.

# The documents

| Reg. (docket) | Old no. | Date | To | PDF p. | Ind. | Units | Order |
|---|---|---|---|---|---:|---:|---|
| 34271 (34461/II) | 9387 | 8 Aug | 18 posts | 109–111 | 1194 | 106 | 6714852903 |
| 34290 (34464/II) | 9388 | 8 Aug | 4 posts | 112 | 1123 | 108 | 6714852903 |
| 34456 (34456/II) | 9367 | 9 Aug | Morstin, Paris | 107 | 4076 | 59 | 5476130829 |
| 35160 (35252/II) | 9389 | 10 Aug | 18 posts | 118–119 | 1194 | 65 | 4829375061 |
| 34298 (35293/II) | 9368 | 11 Aug | Paris; Stockholm | 122; 123 | 4075; 6084 | 25; 24 | 2416370859; 2197840635 |

18 posts = Paris, London, Washington, Rome, Vienna, Berne, Brussels, Belgrade, Bucharest, Budapest, Stockholm, Copenhagen and Gdańsk by Hughes; Constantinople, Helsinki, Riga, Reval and Sevastopol by radio. 4 posts = London, Brussels, Washington, Paris. Order = cipher digits 0–9 mapped to the frame digits of the key. Each page was transcribed twice from the scan. The three copies of 34271 (pp. 109, 110 office copies, p. 111 the Hughes tape to Gdańsk) agree; so do the two copies of 35160. 34298 was enciphered twice, once for each addressee, with different wording. In 34290 one figure is struck over (group 12, read 1969 = *poda-*). The indicator 4075 of 34298 is not text (the audit's draft read it as *kozak*).

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored against the code's unit frequencies with `fit.py` of the CypherSolver target, without plaintext. All six pass the target's rule (margin ≥ 12 and ≥ 15 above the best of ten in-group digit shuffles): margins 29.5–185.6. For each, 2,000 random orders were also decoded: none reaches the number of key A/B values that the real order gives (real 16–85; random maxima 9–30).

**Counting.** A unit is *key* if its value in `key.tsv` is grade A or B and not corrected; *supported* if its key value is grade C and fits here, or if the data file gives it a value of tier A (makes sense in two or more independent places), B (one place, fixed by grammar, by a printed source or by an archive document), or O (proposed by others, credited). Tier C values are conjectures and are never counted. A word counts by its weakest unit. The *strict* count leaves out all tier B values.

| Text | Units | Key A/B | + supported | Words | Key | + supported | + conjectures | Strict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 34271 | 106 | 72.6% | 99.1% | 56 | 57.1% | **98.2%** | 100% | 82.1% |
| 34290 | 108 | 77.8% | 96.3% | 53 | 69.8% | **92.5%** | 92.5% | 81.1% |
| 35160 | 65 | 84.6% | 98.5% | 34 | 76.5% | **97.1%** | 100% | 91.2% |
| 34298 Paris | 25 | 76.0% | 100% | 15 | 60.0% | **100%** | 100% | 93.3% |
| 34298 Stockholm | 24 | 66.7% | 100% | 14 | 57.1% | **100%** | 100% | 92.9% |
| 34456 | 59 | 69.5% | 88.1% | 28 | 46.4% | 75.0% | 89.3% | 60.7% |

New values (all listed with evidence in `values.tsv`) include 9434 *stwierdz-*, 6890 *przedłuż-*, 7099 *obrad-*, 8430 *przerw-*, 7870 *nakaz-* (seven parallels: "odwrót na nakazane pozycje"), 7153 *zastęp-*, 8607 *oczekiwać*, 7574 *Sztokholm*, 9273 *Paryż*, 2561 *dzi*, 3016 *wyraź-*, 1938 *ża*, 8671 *przedsięwz-* (with the 1964 print of telegram 6442) and 9473 = *dotyczące*, which replaces the key's conjecture *następując*. Unit 3491 is the number 31, not the key's 15 (grade C): telegram 34290 cites "Ew/2 nr 31 14 8 / 2", the instruction Ew.2/Nr.31148/II of 7 August 1920 on foreign volunteers, recorded by the Supreme Command on 13 August 1920 (Piłsudski Institute of America, 701/2/59, p. 96). Unit 1487 = *porozumieniu* follows a correction by another reader of this code (several parallels). Values found by other readers working on the same corpus on the same day are marked O.

# Texts

Square brackets: unread or conjectured; round brackets in the English: supplied words.

**34271, 8 August 1920.** *Rząd polski wysłał do Moskwy depeszę, w której, stwierdzając, iż Sowiety usiłują przedłużyć stan wojny, wyraża swoją zgodę na równoczesne obrady nad pokojem i zawieszeniem broni w Mińsku. Rząd polski domaga się, aby z chwilą rozpoczęcia pertraktacji obustronna akcja zaczepna była przerwana. Rząd polski [zastrzega] się przed dyskusją zmierzającą do wmieszania się w sprawy wewnętrzne polskie.*
"The Polish government has sent Moscow a telegram in which, stating that the Soviets are trying to prolong the state of war, it agrees to simultaneous talks on peace and an armistice in Minsk. The Polish government demands that offensive action on both sides be stopped from the moment negotiations begin. The Polish government [reserves itself] against any discussion aimed at interfering in Poland's internal affairs."
This summarizes Foreign Minister Sapieha's radio telegram to Chicherin of 5 August 1920, printed in the press on 7 August (*Ilustrowany Kurier Codzienny*), which uses "usiłuje przedłużyć stan wojenny", "równoczesnych obrad nad", "obustronnego przerwania … akcji zaczepnej" and "wmieszanie się". The telegram is a summary, not a copy; the printed note helped to set five values (tier B).

**34290, 8 August 1920.** *Wystawienie oddziałów ochotniczych w sile podanej tutejszem Ew/2 nrem 31148/2 nie może być […]ie zidentyfikowane z akcją planowej pomocy koalicyjnej. Siła ta dotyczy li tylko […] ochotniczych uzupełnień, (ad) hoc na koszt Polski tworzonych. Należy to zaznaczyć. Depeszować o wyniku przedsięwziętych kroków. Kiedy spodziewać się, proszę, że pierwsze oddziały będą gotowe? […]y na […]u.*
"The raising of volunteer units in the strength given in our Ew/2 no. 31148/2 must not be […] identified with planned Allied aid. That strength concerns only […] volunteer reinforcements formed (ad) hoc at Poland's expense. This is to be made clear. Wire the result of the steps taken. When, please, may we expect the first units to be ready? […]"
On 29 July the attaché in Paris had reported French officers and NCOs offering to serve and asked whether to accept them and at whose cost (Piłsudski Institute 701/2/59, pp. 97–99); the instruction of 7 August settled the question.

**35160, 10 August 1920.** *Jazda bolszewicka zajęła [Przasnysz]. W rejonie Małkin(i) zacięte walki. W centrum w związku z nakazanem przegrupowaniem oddziały nasze opuszczają linję Bugu i wycof(ują) się na zachód. Pomyślne dla nas walki na Serecie i Strypie.*
"Bolshevik cavalry has taken [Przasnysz]. Fierce fighting around Małkinia. In the centre, in connection with the regrouping that has been ordered, our units are leaving the Bug line and withdrawing west. Fighting favourable to us on the Seret and Strypa."
The press communiqués of 8–10 August match in content, not wording: on 8 August enemy cavalry "zajęły Przasnysz" and fighting between the Strypa and Seret had "ogólnie pomyślnym dla nas charakter"; on 9 and 10 August a "planowe przegrupowanie" east of Siedlce (Pomarański 1920). The place unit (5568) occurs only once elsewhere, so *Przasnysz* stays a conjecture. The telegram tells the posts abroad what the communiqués did not: that the Bug line was being given up.

**34298, 11 August 1920.** Paris: *Pułkownik Respaldica wyjeżdża ze Sztokholmu i ma oczekiwać rozkazów pilnego objęcia zastępstwa w misji (za)kupów.* Stockholm: *Pułkownik Respaldiza: jechać przez Paryż i oczekiwać rozkazów pilnego objęcia zastępstwa w misji (za)kupów.*
"Colonel Respaldiza is leaving Stockholm and is to await orders to take over urgently as deputy in the purchasing mission" / "Colonel Respaldiza: travel via Paris and await orders …". The name is spelled in syllables (*res-paldi-ca/za*); the officer is not identified. The mission is presumably the Polish Military Purchasing Mission in Paris.

**34456, 9 August 1920** (read in part). *Pracujemy […] w najlepszym porozumieniu z generałem Weygand. Naogół […] […]ejsza. Bolszewicy zaczynają się wy[czerp]ać i przechodzić [mas]owo do nas. Przyślijcie Pola tu natychmiast, 18-go [ślu]b jego [brat]a.*
"We are working […] in the closest understanding with General Weygand. On the whole […]. The Bolsheviks are beginning to [wear themselves out] and to come over to us [in masses]. Send Pol here at once; on the 18th is his [brother's wedding]."
It answers Morstin's telegram no. 275 of 7 August, which reported that rumours of disagreement between the Polish Supreme Command and the French missions had made a bad impression in Paris and asked for a denial (Piłsudski Institute 701/2/59, p. 91). Three units occur nowhere else; the last sentence rests on conjectures and is given only as a reading of the code.

# Limits

Thirteen units stay unread or conjectural in the counted texts; four in 34290 and three in 34456 have no parallel in the 325 published texts of the code or in about 440 machine-read stretches of files 640/3–7 and 652/1–2 that pass the fit test. Tier B values rest on one place; the strict column shows the shares without them. No clear-text draft of any of the five was found in the Piłsudski Institute file 701/2/59.

# References

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 5 (official WBH scan, archived by the Internet Archive, 3 July 2020), PDF pp. 107–123.
* CypherSolver, target `kodst1920`: Kod St I key, `fit.py` (Craig Vander Galien and contributors; PR #1926 and later); `research/audit_2026-12-13_kodst`; `research/kodst1920_key_proposals_2026-12` (agp1p7). https://github.com/dbourdeau/cyphersolver, commit 361f4c7.
* Piłsudski Institute of America, fonds 701/2 (Adiutantura Generalna Naczelnego Wodza), folder 59, pp. 90–100. https://archiwa.pilsudski.org/teczka.php?nrar=701&nrzesp=2&sygn=59.
* "Rząd polski domaga się …", *Ilustrowany Kurier Codzienny*, 7 August 1920. https://1920.muzhp.pl/polityka/90/rzad-polski-domaga-sie.html.
* S. Pomarański, *Pierwsza wojna polska (1918–1920)*, Warszawa 1920, communiqués nos. 619–621. https://jbc.bj.uj.edu.pl/Content/367791.
* Prizmic, M. V. (2026). "Komendant Piłsudski będzie 26.I" … (CypherSolver catalogue 6743). Zenodo. https://doi.org/10.5281/zenodo.25707728.

*Data:* transcriptions, the table of values with evidence, and `check.py`, which repeats every count above, are in the data file of this record.
