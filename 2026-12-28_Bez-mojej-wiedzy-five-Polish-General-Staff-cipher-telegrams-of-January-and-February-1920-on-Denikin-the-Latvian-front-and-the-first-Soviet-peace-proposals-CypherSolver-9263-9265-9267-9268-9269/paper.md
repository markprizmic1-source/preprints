---
title: "„Bez mojej wiedzy”: five Polish General Staff cipher telegrams of January and February 1920 on Denikin, the Latvian front and the first Soviet peace proposals, read with a known key (CAW-WBH I.301.8.652/2, pp. 9–38; CypherSolver audit nos. 9263, 9265, 9267, 9268, 9269)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 4"
---

# Summary

Five telegrams of the Polish Supreme Command (Naczelne Dowództwo WP, Oddział II) survive as cipher sheets in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 2). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table and with further values fixed by parallels in other telegrams, they say:

* **9268** (Ew/8 6893/II, 13 February 1920, to General Rozwadowski in Paris): General Stanisław Haller, acting Chief of the General Staff, writes that a telegram was sent by Section II "without my knowledge" and could lead Rozwadowski or Marshal Foch to think that Poland is preparing an armistice with Soviet Russia, "which is impossible at the moment".
* **9265** (6044/II, 10 February, to twelve posts, with a longer version for Riga): Polish and Latvian troops hold the final line of their joint offensive; Denikin has reportedly left for Constantinople and Wrangel taken his place; Lithuania has an understanding with the Germans.
* **9267** (6266/II, 13 February, to the same posts): Polish troops reached the sea on 10 February; a commission at the Ministry of Foreign Affairs is preparing peace terms; the rumours about Denikin are false.
* **9269** (Ew. 7317/II, 16 February, to twelve posts): the government has begun to study the Bolshevik peace proposal.
* **9263** (4002/II, 23 January, to General Karnicki at Denikin's headquarters): cipher instructions, among them that long telegrams are to be enciphered "changing the word several times".

Taking the fullest copy of each, 605 of 646 code units are read (93.7%); 438 (67.8%) read with grade A or B values of the published key alone, and 559 (86.5%) without the new values that rest on one place or one parallel. Each text is read to at least 93.0%.

**Version 2** (29 December 2026) corrects one conjecture. Unit 6200 is *należy*, not *ane*: 9263 has "długie depesze szyfrow(ać) należy", long telegrams should be enciphered. The sense is the same; the unit now counts as read. The evidence is in `values.tsv`.

**Change in version 4.** The note on priority is corrected. Version 3 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 3.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:27 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9267 (28 December, 11:44 UTC). For 9265, 9268 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication. For 9263, 9269 they give no date.

**Status.** These are not first decipherments. The key is the work of others, and CypherSolver has shown rough machine lookups of OCR groups from these pages since 13 December 2026 (`research/audit_2026-12-13_kodst`). This paper gives the full texts. The check covered CypherSolver (files, issues, pull requests), Zenodo, the AI Decipherment Register, several solvers' repositories and web searches. It did **not** cover the printed collection *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. II (1961), nor the war communiqués of 10–16 February 1920; either may contain related or identical text.

# The sheets

| No. | Register | Date | To | PDF page | Indicator | Units |
|------|-------------|--------|-----------------------------|------:|-----:|----:|
| 9263 | 4002/II | 23 Jan | Gen. Karnicki, Yekaterinodar | 9 | 3048 | 129 |
| 9265 | 6044/II | 10 Feb | twelve posts (strip, p. 21) | 20 | 1142 | 95 |
| 9265 R | 6044/II | 10 Feb | Capt. Myszkowski, Riga | 22 | 3964 | 248 |
| 9267 | 6266/II | 13 Feb | twelve posts (strip, p. 27) | 26 | 1157 | 152 |
| 9267 R | 6266/II | 13 Feb | the same post in Riga | 28 | 3965 | 152 |
| 9268 | Ew/8 6893/II | 13 Feb | Gen. Rozwadowski, Paris | 35 | 2468 | 68 |
| 9269 | Ew. 7317/II | 16 Feb | twelve posts (strip, p. 38) | 37 | 1154 | 49 |

The numbers are those of a CypherSolver audit list; the entries are no longer in its public catalogue. The sheets are typed and very legible. Where a Hughes strip is pasted on the back, sheet and strip agree in every group that can be read on both; the other sheets were read twice from the scan. The twelve posts are Paris, London, Rome, Vienna, Bern, Brussels, Belgrade, Bucharest, Budapest, Stockholm, Copenhagen and Danzig.

# Method

*Kod St I* is a four-figure code; on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each part of each sheet all 3,628,800 permutations were scored against the code's unit frequencies with `fit.py` of the CypherSolver target, without plaintext. The target's rule is a margin of at least 12 over the next permutation and at least 15 above the best shuffled control. As a further control 5,000 random digit orders were decoded and their hits on key values counted.

| Part | Groups | Digit order | Margin | Above best shuffle | Key A/B hits | Best random |
|---|---:|---|---:|---:|---:|---:|
| 9263, to group 74 | 74 | 3108295467 | 93.9 | 154.9 | 53 | 24 |
| 9263, after 3333 | 55 | 8671329540 | 62.9 | 108.6 | 38 | 17 |
| 9265 | 95 | 4829375061 | 147.8 | 233.0 | 68 | 29 |
| 9265 R, to group 117 | 117 | 3289457160 | 205.3 | 303.7 | 82 | 34 |
| 9265 R, after 4444 | 131 | 5637804192 | 162.9 | 274.0 | 81 | 34 |
| 9267 | 152 | 5187439260 | 240.7 | 388.4 | 104 | 54 |
| 9267 R | 152 | 8792543106 | 250.4 | 386.7 | 104 | 41 |
| 9268 | 68 | 5467130829 | 96.5 | 139.6 | 45 | 23 |
| 9269 | 49 | 9184035726 | 78.0 | 107.9 | 35 | 16 |

**Counting.** A unit counts as read if it has (key) a grade A or B value in the published table; (K) a grade C value there that fits; (E, P) a value from the author's earlier papers or from the proposals of agp1p7 (CypherSolver PR 3597); (S) a slip corrected from the other copy; (A) a new value that makes sense in two or more telegrams; or (B) a new value with one other place, or one place where the split of the word or a known fact forces it. Conjectures, in square brackets below, and units without a value do not count. Every value and its evidence is in `values.tsv`. The percentages are shares of code units, not of words.

| Text | Units | Key A/B | K | E, P | S | New A | New B | Read | % | % without B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9263 | 129 | 91 | 9 | 1 | 0 | 8 | 11 | 120 | 93.0 | 84.5 |
| 9265 | 95 | 68 | 9 | 1 | 1 | 11 | 2 | 92 | 96.8 | 94.7 |
| 9265 R | 248 | 163 | 20 | 5 | 1 | 27 | 15 | 231 | 93.1 | 87.1 |
| 9267 | 152 | 104 | 11 | 3 | 3 | 14 | 9 | 144 | 94.7 | 88.8 |
| 9267 R | 152 | 104 | 11 | 3 | 3 | 14 | 9 | 144 | 94.7 | 88.8 |
| 9268 | 68 | 45 | 3 | 1 | 0 | 6 | 9 | 64 | 94.1 | 80.9 |
| 9269 | 49 | 35 | 3 | 2 | 0 | 4 | 2 | 46 | 93.9 | 89.8 |
| Fullest copies | 646 | 438 | 46 | 12 | 4 | 59 | 46 | 605 | 93.7 | 86.5 |

**Slips.** The two versions of 9265 and of 9267 were enciphered separately, so they check each other. Over 247 shared places they differ in eight: five times by one figure (7181 for 7180, 3040 for 3840), twice by a swap (2564 for 2654, 5628 for 5682), once by the same change in two figures (0078 for 2278). These look like clerks' errors, not separate code entries; a unit that occurs only once and has no value may be one too.

**Some new values.** 5827 *wschodni* ("wiadomości o Galicji [..]ej", 6475; "część powiatu", 6291; "na reszcie frontu [..]ego", three telegrams); 9476 *jowa* (stud-jowa-nie; "zniszczeniu Ki-jowa", 7058); 9854 *propozyc-*; 8690 *warunk-*; 7311 *względn-*; 0849 *dą*; 7207 *urlop*; 3985 *łoż* (przed-łoż-enia; od-łoż-eniem); 1562 *(spraw) zagranicznych*, after "MS" in 6790 and 7164; 2251, a second sign for "keep seven letters" ("komunik|uje", 7170; "wyjeżdż|ie", 9267). 8533 is read *podporucznik*: 9268 has "Haller, generał [8533]", and the sheets are signed "Haller m.p., Generał podporucznik". The author's paper on nos. 9234–9250 (28 December 2026) reads it *rotmistrz*; that fits the other places but cannot follow *generał*. Some of the values listed here (among them 0148, 3726, 5474, 5827, 7172, 7668, 8626, 8675, 9091, 9501) are used in the author's other papers of the same day on this code.

# Texts

Square brackets: conjecture, or [...] for unread units; round brackets: supplied endings and words.

**9263.** *Czytać dokładnie objaśnienie na stronie [...] szyfru 3. Długie depesze szyfrow(ać) należy, zmieniając kilkakrotnie słowo. – Poczta przez [...]kowski(ego) otrzymana. [...]ski. Jeżeli możliwe, Pawłow, Andreewsk(i) niech jadą do Piatigor(s)ka. Konieczna [...] konsulatu [...]icu s Sewastopolu. Zatrzymany [został] z [...]lskim do powrotu [...]tka. [...] uzupełnię w końcu stycznia. Urlop dla generała obiecany z chwilą mego powrotu. Proszę telegrafować potwierdzenie odbioru depeszy i wiadomości.*

"Read carefully the explanation on page [...] of cipher 3. Long telegrams should be enciphered, changing the word several times. – Mail by [...]kowski received. [...]ski. If possible, let Pavlov (and) Andreevsk(i) go to Pyatigorsk. [...] of the consulate [...] Sevastopol is necessary. (He) [has been] kept back with [...]lski until the return of [...]. I shall complete [...] at the end of January. Leave for the General is promised as soon as I return. Please telegraph confirmation that the telegram and the news have been received."

**9265.** *Wojska nasze i łotewskie zaję(ły) końcową linję ofensywy: rzeka Siniucha – jezioro Oswja – Dryssa. Denikin podobno [ustąpi]ł i wyjechał do Konstantynopola. Jego miejsce podobno zajął generał Wrangel. Stwierdzono porozumienie Litwy z Niemcami. Francuski attaché w [...] depeszował do Paryża o wstrzymanie wysłania obiecanych Litwie amunicji i [...]ów.*

"Our troops and the Latvian troops have occupied the final line of the offensive: river Sinyukha – lake Osveya – Dryssa. Denikin has reportedly [resigned] and left for Constantinople. General Wrangel has reportedly taken his place. An understanding between Lithuania and the Germans has been established. The French attaché in [...] has telegraphed to Paris to stop the sending of the ammunition and [...] promised to Lithuania."

**9265 R** adds: *(Powtórzenie): Wspólnie z Łotyszami zajęliśmy linję: [...] rzeka Sarjanka – jezioro [...] – [...]sa – jezioro Pitea – [stacja] Pytałowo. Na reszcie frontu wschodniego nasze lokalne wypady celem [oczyszcz]enia przedpola. Ataki nieprzyjaciela [wszędzie] odparto. Na froncie podolskim naogół niezmienion(e). Na froncie zachodnim planow(e) zajmowanie przyznanych terenów, [...] możliwe, że zostanie wstrzyman(e) do 10 bieżącego na skutek [...]ego opóźnienia w przybyciu wojsk koalicyjnych do Gdańska. 30/1 przybyła do Cieszyn(a) plebiscytowa komisja koalicyjna.*

"(Repeat): Together with the Latvians we have occupied the line: [...] river Saryanka – lake [...] – [...]sa – lake Pitea – Pytalovo [station]. On the rest of the eastern front, local raids of ours to [clear] the foreground. Enemy attacks beaten off [everywhere]. On the Podolian front generally no change. On the western front, planned occupation of the awarded territories; it is [...] possible that it will be halted until the 10th of this month because of a [...] delay in the arrival of the Allied troops at Danzig. On 30 January the Allied plebiscite commission arrived in Cieszyn."

**9267.** *10 lutego oddziały nasze doszły do morza [...]u. Na froncie podolskim kontakt z nieprzyjacielem nawiązany. Na reszcie frontu wschodniego bez zmian. [Narad]y w sprawie rokowań z Sowdepią trwają. Utworzono przy Ministerstw(ie) Spraw Zagranicznych komisję do przygotowania [materja]łów i warunków, celem przedłożenia ich panu ministrowi [Patk]owi. [...] lutego w Moskwie [ratyfik]owano pokój z Estonją. Pogłoski o wyjeździe Denikina do Konstantynopola fałszywe. Denikin znajduje się przy sztabie armji w Tichorzec[k](u). Ofensywę bolszewików na linji jezior(a) Manycz de[niki]nowcy odparli.*

"On 10 February our troops reached the sea [...]. On the Podolian front contact with the enemy has been made. On the rest of the eastern front no change. [Consultations] on negotiations with 'Sovdepia' continue. A commission has been set up at the Ministry of Foreign Affairs to prepare [material] and terms and lay them before the Minister, Mr [Patek]. On [...] February the peace with Estonia was [ratified] in Moscow. The rumours of Denikin's departure for Constantinople are false. Denikin is with the army staff at Tikhoretskaya. Denikin's men have beaten off the Bolshevik offensive on the lake Manych line."

**9268.** *Haller, generał podporucznik. – Depesza nr 67[...] (6 7 [...])/II została wysłana przez Oddział II bez mo(jej) wiedzy i mogłaby wywołać u pana generała względnie u marszałka Focha [...], że Polsk(a) przygotowuje zawarcie rozejmu z Rosją sowiecką, co jest chwilowo niemożliwem.*

"Haller, Generał podporucznik. – Telegram no. 67[...] (6 7 [...])/II was sent by Section II without my knowledge and could give rise, in your mind, General, or in Marshal Foch's, to [...] that Poland is preparing to conclude an armistice with Soviet Russia, which is impossible at the moment."

The code units before "że" are unread; "the (mistaken) impression" is the sense required, not a reading. After the bracket the code has "-go 2", taken here as the office's usual "/II". The last figure or figures of the number are unread. The words *mojej*, *wiedzy*, *mogłaby* and *wysłana* rest on units seen here only or in one other place; the frame of the sentence ("[..] przez Oddział II bez [..]y i mog[..]y wywoła-ć") does not.

**9269.** *Na froncie bolszewickim [wzmacn]ia się nieprzyjaciel [...]. Miejscami [...]y go w większej ilości. W sprawie pokojowej propozycji bolszewików przygotowawcze prace i studjowanie warunków przez rząd rozpoczęte.*

"On the Bolshevik front the enemy is [growing stronger] [...]. In places [...] in larger numbers. On the Bolsheviks' peace proposal, the government has begun preparatory work and the study of the terms."

# Context and checks

* **Dates that fit.** The plebiscite commission took over in Cieszyn on arriving there on 30 January 1920 (Pałys 2021), the day given in 9265. The Polish "wedding to the sea" at Puck took place on 10 February 1920, the day given in 9267; the word *morza* itself was fixed with the help of that date and is no independent proof of it. Soviet Russia ratified the peace with Estonia on 4 February 1920 (Pajur); the day in 9267 is a numeral whose value is open, 3 or 7 by its other uses, so the telegram does not simply repeat that date.
* **A parallel.** 5622/II of 6 February 1920 to Riga (CypherSolver `kodst1920b`, no. 6793, transcription by agp1p7) says that the joint operation ends when the line Siniucha – Oswoja – [2056] is reached; 9265 reports that line as occupied.
* **The rumour about Denikin.** In February 1920 Denikin had neither resigned nor left; Wrangel succeeded him only in April. Section II passed the rumour on as such ("podobno") on 10 February and withdrew it on the 13th.
* **Changing the word.** The instruction in 9263 is followed on the sheet itself, which changes its digit order at the group 3333. The Riga copy of 9265 does the same at 4444. Such groups are known from other telegrams in this code (CypherSolver, `kodst1920`, NOTES). That *słowo* here means the key word behind the digit order is an inference; 6652 has "szyfrowany słowem METUS".
* **What Haller disowned.** The telegram with a number beginning 67 is not among PDF pages 29–39, where its number would fall. It would show what Section II had told Paris about an armistice.

**Limits.** Forty-one of the 646 units are unread or conjectural, many of them in names of people and places. No clear draft was found. The outgoing drafts in CAW I.301.8.629, 630 and 647 were not searched for these numbers.

# References

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.652, part 2 (official WBH scan, archived by the Internet Archive, 6 July 2020), PDF pp. 9–38.
* CypherSolver, targets `kodst1920` and `kodst1920b`: Kod St I key, `fit.py`, sheet keys and transcriptions (Craig Vander Galien, agp1p7 and contributors; PRs 1926, 3323, 3597). https://github.com/dbourdeau/cyphersolver, commit 86d997c60.
* Pajur, A. "The Finale and Epilogue of the Tartu Peace Treaty (February–March of 1920)". *Tuna*, National Archives of Estonia. https://tuna.ra.ee/en/the-finale-and-epilogue-of-the-tartu-peace-treaty-february-march-of-1920/.
* Pałys, P. (2021). "Plebiscyt, którego nie było. Droga do podziału Śląska Cieszyńskiego". *Komunikaty Mazursko-Warmińskie* 312(2), 271–294. https://doi.org/10.51974/kmw-139054 (abstract).
* Prizmic, M. V. (2026). "Komendant Piłsudski będzie 26.I" … (CypherSolver catalogue 6743). Zenodo. https://doi.org/10.5281/zenodo.25707728.
* Prizmic, M. V. (2026). "Ukraińska grupa powstańcza kapitana Jaraszczuka" … (CypherSolver catalogue 6832, 6833, 6834, 6839). Zenodo. https://doi.org/10.5281/zenodo.25708345.
* Prizmic, M. V. (2026). "Zdobyliśmy wspólnie z niemi Dźwińsk" … (audit nos. 9234, 9235, 9236, 9237, 9250). Zenodo. https://doi.org/10.5281/zenodo.25712809.
* Prizmic, M. V. (2026). "Interwenjować … u marszałka Focha" … (audit nos. 9238, 9239, 9240, 9251, 9282). Zenodo. https://doi.org/10.5281/zenodo.25712820.
* Prizmic, M. V. (2026). "Dotychczas 7 dywizji bolszewickich rozbitych" … (audit nos. 9325, 9326, 9331, 9332, 9333). Zenodo. https://doi.org/10.5281/zenodo.25712596.

*Data:* transcriptions, the table of values with evidence, and `check.py`, which repeats every count above, are in the data file of this record.
