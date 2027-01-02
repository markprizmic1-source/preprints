---
title: "„Dotychczas 7 dywizji bolszewickich rozbitych”: five Polish General Staff cipher telegrams of 15–19 August 1920 to Gdańsk, Paris and London, from the Battle of Warsaw, read with a known key (CAW-WBH I.301.8.640/6, pp. 4–18; old CypherSolver catalogue 9325, 9326, 9331, 9332, 9333)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Five cipher telegrams sent by the Polish Supreme Command (Naczelne Dowództwo WP) between 15 and 19 August 1920, during and just after the Battle of Warsaw, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 6, PDF pp. 4–18). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table, and with values fixed by parallels in other telegrams, they give:

* **9325** (15 August, circular to 18 posts): attacks at Zegrze and another place beaten off, local counter-attacks going well; the southern front line; the peace delegation has left for Minsk, with Dąbski and, for the military, General Listowski.
* **9326** (16 August, to Captain Morstin, Paris): a military mission is independent of the purchasing mission.
* **9331** (18 August, to Morstin): denies a report that infantry, cavalry and artillery had left for the Wrangel front.
* **9332** (19 August, to the military attaché, Paris): seven Bolshevik divisions broken up so far; the number of prisoners is over […] thousand.
* **9333** (19 August, to the military plenipotentiary, London): no concrete data on an agreement between Germany and the Bolsheviks, but a German order on air traffic between the German military authorities and the Bolsheviks is in Polish hands.

Of 320 code units, 226 (70.6%) have a value of grade A or B in the published key. With supported values added, 289 (90.3%) are read; eleven more are conjectures, marked as such and not counted; twenty are open. Two texts are read to 90% or more (9325: 91.4%, 9326: 95.7%); the other three stop at 88.2–89.9%.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Changes in version 2.** Code unit 0218 is a sign, "drop the last letter of the entry before it" (shown in 10.5281/zenodo.25752907): *przekracza* in 6414 and in 9332 is *przekraczan-* (2277) without its last letter, not two word parts. Text and counts do not change. The readings by George Lasry are credited.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 09:40 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9325 (28 December, 14:03 UTC). They give the day but not the time for 9331: 28 December. For 9333 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication. For 9326, 9332 they give no date.

**Status.** These are not first decipherments of the code, and CypherSolver has carried rough machine look-ups of these pages, from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst`). As far as checked (CypherSolver files, issues and pull requests to commit 86d997c; Zenodo; the AI Decipherment Register; web searches; 28 December 2026), no full reading was found. The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III (1964), and *Bitwa warszawska. Dokumenty operacyjne* (1995–96) have **not** been searched, nor have the communiqués of 14–19 August. A clear text of the circular 9325 in particular may exist there, so no priority is claimed for it.

# The documents

| Cat. | Dispatch | Register | Date | To | Page | Ind. | Units |
|-----|-------|--------|------|-------------------------|---:|---:|---:|
| 9325 | 35986 | 35394/II | 15 Aug | Gen. Borowski, Gdańsk, and 17 other posts | 4, 5 | 1192 | 105 |
| 9326 | 34269 | 35396/II | 16 Aug | Capt. Morstin, Paris | 6 | 4064 | 23 |
| 9331 | 36913 | 36614/II | 18 Aug | Capt. Morstin, Paris | 14 | 4072 | 69 |
| 9332 | 36955 | 36616/II | 19 Aug | military attaché, Paris | 17 | 4038 | 34 |
| 9333 | 35386a | 36617/II | 19 Aug | military plenipotentiary, London | 18 | 4730 | 89 |

Page = PDF page of part 6; Ind. = indicator group. The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026.

Page 5 is the file copy of 9325, with the distribution: by Hughes to Paris, London, Vienna, Rome, Washington, Copenhagen, Stockholm, Berne, Belgrade, Bucharest, Budapest, Brussels and Gdańsk; by radio to Constantinople, Reval, Sevastopol, Riga and Helsinki. The two typings agree in all 106 groups. Every sheet was transcribed twice, from the whole page and from enlarged crops. Two notes: the 30th group of 9332 is overtyped (2543 or 2343; neither has a value), and 9333 carries the count "89" but has 90 groups with the indicator.

# Method

*Kod St I* is a four-figure code; on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each text.

| Text | Digit order | Margin | Above null | Key A/B hits (real) | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9325 | 1650938724 | 161.6 | 247.1 | 75 | 29 (0/2000) |
| 9326 | 3192584067 | 32.9 | 36.4 | 17 | 10 (0/2000) |
| 9331 | 9547610382 | 129.5 | 197.5 | 50 | 21 (0/2000) |
| 9332 | 9546713028 | 31.6 | 37.2 | 21 | 14 (0/2000) |
| 9333 | 5148209736 | 152.2 | 238.7 | 63 | 27 (0/2000) |

All five pass, and all five orders are those of CypherSolver's audit of 13 December.

**Counting.** The unit counted is the code unit, not the word. A unit is read if its key value is grade A or B (*Key*); if its key value is grade C and fits here (*C*); if its value was supplied by earlier work (*E*: four values proposed in CypherSolver by the contributor agp1p7, PR #3597, and two units, used three times, from Prizmic 2026a, 2026b); if at least two independent places support it (*P*); or if one other place, the form of the word or a known fact fixes it (*S*). Conjectures (*J*) and open units are not counted as read.

| Text | Units | Key | C | E | P | S | **Read** | **%** | J | Open | % with J |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9325 | 105 | 75 | 5 | 4 | 8 | 4 | **96** | **91.4** | 3 | 6 | 94.3 |
| 9326 | 23 | 17 | 3 | 1 | 1 | 0 | **22** | **95.7** | 0 | 1 | 95.7 |
| 9331 | 69 | 50 | 4 | 0 | 5 | 3 | **62** | **89.9** | 2 | 5 | 92.8 |
| 9332 | 34 | 21 | 2 | 1 | 5 | 1 | **30** | **88.2** | 2 | 2 | 94.1 |
| 9333 | 89 | 63 | 9 | 1 | 6 | 0 | **79** | **88.8** | 4 | 6 | 93.3 |
| All | 320 | 226 | 23 | 7 | 25 | 8 | **289** | **90.3** | 11 | 20 | 93.8 |

**New values.** All are in `values.py` with their evidence. The main ones: 3339 *dotychczas* ("[3339] nie przyjechał", 6496; "[3339]owe stanowisko", 6357); 2209 *sierpnia* (always after a day number, and only in telegrams of August 1920); 0148 *rzeka* ("[0148] Berezyna", 6755); 9977 *powod-* ("z tego [9977]u", 6259); 8626 *wyjech-* ("czy [8626]a z Rygi do Moskwy", 6744); 6291 *rozbit-* ("[6291]ków bolszewickich", 6564); 5386 *artyler-*; 4965 *-owane*; 9501 *Niemc-*; 1008 *ruch* ("zdatnych do [1008]u", 6360); 7123 *sposób*; 3163 *wywiad* ("[3163] bolszewicki oraz stosunki litewsko-bolszewickie", 6682); and 2277 *przekraczan-* with the sign 0218, which drops its last letter: *przekracza*, from 6414, "jako [2277 0218]jącą kompetencję".

**Two proposed corrections to the published key.** Unit 5716 is given as *e*; *ej* fits better ("r-[5716]-onie", 6308; "według zawart[5716] umowy", 6324; "w chwili obecn[5716]", 6405). Unit 9586 is given as *t*; *lot* gives "major pi[lot] Fauntleroy" (6395) and here "ruch [lot]niczy", but two other places, where *o* and *s* follow, are not explained by it. Both units are counted under *Key* above.

# Texts

‹…› = open unit; square brackets = conjecture; round brackets = ending supplied. Case endings that the code leaves out are filled in silently in the Polish.

**9325.** *Bolszewicy [podesz]li pod ‹…› Warszaw(ę). Dotychczasowe ataki [na] ‹…› i Zegrze z powodzeniem odparto. Lokalne kontrataki oddziałów naszych rozwijają się pomyślnie. Zajęliśmy ‹…› i ‹…›. Wzięto jeńców i duży materjał. Na południu linja frontu biegnie: rzeka Strypa, ‹…›, ‹…›ów, rzeka Bug. 14 sierpnia rano wyjechała do Mińska delegacja pokojowa. [Przewodnicz]y Dąbski; wojskowość reprezentuje generał Listowski.*

"The Bolsheviks have [come up] to ‹…› Warsaw. The attacks so far [on] ‹…› and Zegrze have been beaten off successfully. Local counter-attacks by our units are going well. We have taken ‹…› and ‹…›. Prisoners and much material were captured. In the south the front line runs: the river Strypa, ‹…›, ‹…›ów, the river Bug. On the morning of 14 August the peace delegation left for Minsk. Dąbski [presides]; General Listowski represents the military side."

The open units are mostly place names. The place attacked together with Zegrze could be Modlin or Radzymin, among others; the code gives no way to choose.

**9326.** *Na tamtejszy nr 293/a. ‹…› misja wojskowa jest niezależna od misji kupów.*

"To your no. 293/a. The ‹…› military mission is independent of the purchasing mission."

**9331.** *Na tamt. nr 2‹…› z 15 sierpnia. Wiadomość o odejściu ‹…› pułków piechoty i ‹…› szwadronów jazdy z artylerją na front Wrangla jest z gruntu [fałszyw]ą. Żadne siły nie są z frontu polskiego zdejmowane, ‹…› nowe oddziały [nadchodz]ą, odpowiednio ‹…›wać.*

"To your no. 2‹.› of 15 August. The news that ‹.› infantry regiments and ‹.› cavalry squadrons with artillery have left for the Wrangel front is entirely [false]. No forces are being withdrawn from the Polish front; ‹…› new units are [arriving]. ‹…› accordingly."

The forces meant appear to be the Soviet ones: telegram 6516 of 13 August (CypherSolver `kodst1920`, read in part) also speaks of Bolshevik forces, the Polish front and the Wrangel front. The two numbers are single code units known to be numerals, but not which. The last verb ends in *-wać*, an instruction such as "treat" or "deny".

**9332.** *Armje nasze [postęp]ują planowo i bardzo szybko. Dotychczas 7 dywizji bolszewickich rozbitych, zdobycz [wojenn]a, siła jeńców przekracza ‹…› ‹…› tysięcy.*

"Our armies are [advancing] as planned and very fast. So far 7 Bolshevik divisions broken up, [war] booty, the number of prisoners exceeds ‹…› ‹…› thousand."

**9333.** *Na tamtejszy nr 19/10. Konkretnych danych o zawarciu [przymierz]a Naczdow nie posiada, ‹…› z zachowania się Niemców należy ‹…›ć, że takowe [istnie]je. [Jesteśmy] w posiadaniu rozkazu niemieckiego, ‹…›ującego ruch lotniczy wojskowych władz niemieckich z bolszewikami, ‹…›ając w ‹…› sposób wywiad bolszewicki. [Odnośn]y rozkaz tam wysłany.*

"To your no. 19/10. The Supreme Command has no concrete data on the conclusion of an [alliance]; ‹…› from the behaviour of the Germans one must ‹…› that one [exists]. [We are] in possession of a German order ‹…›ing air traffic between the German military authorities and the Bolsheviks, ‹…›ing Bolshevik intelligence in a ‹…› way. The [relevant] order has been sent to you."

The open word before *-ującego* keeps five letters of its stem. *Regul-* (regulating), *obejm-* (covering) and *zakaz-* (forbidding) all fit, so the telegram as read does not show whether the order allowed the flights or banned them. It records what Warsaw told London; whether such an order existed has not been checked.

# Context and limits

Jan Dąbski headed the Polish delegation at Minsk (Drozdowski 2024), and Witos's memoirs name General Listowski among its members (quoted in Goclon 2017, p. 111). There the delegation is to leave on the morning after the decision of 14 August; the telegram has it leave on the morning of the 14th. The communiqué of 13 August, reprinted at sierpien1920.pl, has the enemy making for the Modlin–Zegrze sector and fighting on the Seret and the Strypa, which agrees with 9325. The names *Dąbski*, *Listowski* and *Mińsk* rest in part on this context: units 4115, 0162 and 5835 supply only *dąb-*, *listo-* and *mińs-*.

The parallels marked "ocr" in the data file come from CypherSolver's machine transcriptions and are noisy; they were used only as support. The telegrams answered here (Paris nos. 293/a and 2‹.›, London no. 19/10) were not found. They, the communiqués of 14–19 August and the two printed collections named above are the likeliest sources for the open units.

# References

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 6 (official WBH scan, archived by the Internet Archive, 4 July 2020), PDF pp. 4–18.
* CypherSolver, targets `kodst1920` and `kodst1920b`: Kod St I key, `fit.py`, texts (Craig Vander Galien, agp1p7 and other contributors; PRs #1926, #3323, #3597). https://github.com/dbourdeau/cyphersolver, commit 86d997c.
* Drozdowski, M. (2024). "Jan Dąbski – przewodniczący polskich delegacji w Mińsku i Rydze. Próba reinterpretacji postaci". *Dzieje Najnowsze* 56 (3). https://doi.org/10.12775/DN.2024.3.02.
* Goclon, J. (2017). "Rola „rządu obrony narodowej” Wincentego Witosa w ustalaniu postanowień traktatu pokojowego z Rosją w 1921 r." *Scripta Historica* 23, pp. 109–160.
* "Obrona Warszawy (15 sierpnia 1920 r.)". http://sierpien1920.pl/relacje-i-teksty-zrodlowe/doniesienia-prasowe/obrona-warszawy-15-sierpnia-1920-r/
* Prizmic, M. V. (2026a). "Komendant Piłsudski będzie 26.I" … (CypherSolver catalogue 6743). Zenodo. https://doi.org/10.5281/zenodo.25707728.
* Prizmic, M. V. (2026b). "Ukraińska grupa powstańcza kapitana Jaraszczuka" … (CypherSolver catalogue 6832, 6833, 6834, 6839). Zenodo. https://doi.org/10.5281/zenodo.25708345.

*Data:* transcriptions, the table of values with evidence, and `check.py`, which repeats every count above, are in the data file of this record.
