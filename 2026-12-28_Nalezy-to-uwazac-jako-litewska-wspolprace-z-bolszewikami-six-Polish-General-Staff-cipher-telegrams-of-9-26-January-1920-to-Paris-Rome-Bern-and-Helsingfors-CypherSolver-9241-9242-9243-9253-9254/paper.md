---
title: "„Należy to uważać jako litewską współpracę z bolszewikami”: six Polish General Staff cipher telegrams of 9–26 January 1920 to Paris, Rome, Bern and Helsingfors, read with a known key (CAW-WBH I.301.8.652/1, pp. 70–91; CypherSolver audit nos. 9241, 9242, 9243, 9253, 9254)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 4"
---

# Summary

Five outgoing cipher telegrams of the Polish Supreme Command, sent between 9 and 26 January 1920, survive as typed office copies with their Hughes telegraph tapes in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 1, PDF pp. 70–91). One of them, 1339/II, went out in two different versions, so there are six texts. All are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table, and with further values fixed by parallels in other telegrams, they say:

* **9242** (Ew/2 1303/II, 9 January, to General Rozwadowski in Paris): with ratification of the peace treaty close, report on the Allied troops meant to occupy the plebiscite areas: when they will arrive, how the French will keep them in contact with Poland, and whether Polish liaison officers could go with them.
* **9241** (Ew/8 1256/II, 15 January, to Rozwadowski): send the Supreme Command by 20 January a proposal, based on a letter of the Ministry of Military Affairs held by General Pomiankowski, on the units of General Haller's former army still in France.
* **9253** (Ew/2 1339/II, 24 January): to Paris and Rome, ask for prompt notice of the transports of Allied troops leaving for the plebiscite areas; to the attaché in Bern, report every train of such troops passing through Switzerland.
* **9254** (Ew/6 1361/II, 25 January, signed by General Stanisław Haller, to the military attaché in Helsingfors): for the information of a Finnish minister, the Polish case on the Polish–Lithuanian demarcation line. It sets out the line held by Polish troops and why it differs from the Foch line (to protect the Wilno–Dźwińsk railway), the agreement of 26 July with the Lithuanian command, and Lithuanian attacks on Polish outposts since 1 January. It ends: "This must be regarded as Lithuanian cooperation with the Bolsheviks and the Germans."
* **9243** (Ew/2 1369/II, 26 January, to Rozwadowski): wire whether the Allied delimitation commission is leaving for Poland, and its composition; answer a letter; a telegram of 20 January was wrongly enciphered.

Of 830 code units, 575 (69.3%) read with values of grade A or B in the published key; 85.4% when values from parallel work and this paper are added; and 92.4% when 32 grade-C values of the key, each checked against every use here, are also counted. Five of the six texts reach 90% on that count (9253 both versions 100%, 9241 95.8%, 9242 94.0%, 9254 91.8%); 9243 reaches 80.7%.

**Version 2** changes only 9254 and the counts. Unit 6471 is *lip-*, not *czerw-* (June); version 1 had it in the value table only. Eight more values are read there, among them *poprzednia* linja demarkacyjna, *ponieważ*, *100 ludzi* and *mieszkańców*.

**Change in version 4.** The note on priority is corrected. Version 3 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 3.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:23 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) give the day but not the time for 9241: 28 December. For 9253, 9254 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication for 9253. For 9242, 9243 they give no date.

**Status.** These are not first decipherments: the key is not ours, and since 13 December 2026 CypherSolver has shown rough machine look-ups of these pages, made from OCR (`research/audit_2026-12-13_kodst/fits.tsv`). As far as checked, no full text of any of them was found. The numbers are those of the CypherSolver audit; the entries are no longer in its catalogue. The printed document collections listed under "Search for earlier work" have not been checked.

# The documents

| No. | Register | Date (1920) | To | PDF pp. | Indicator(s) | Units |
|------|----------------|--------|----------------------|------|------|----:|
| 9242 | Ew/2 1303/II | 9 Jan | Gen. Rozwadowski, Paris | 74–75 | 1184 | 134 |
| 9241 | Ew/8 1256/II | 15 Jan | Gen. Rozwadowski, Paris | 70–71 | 2489 | 72 |
| 9253P | Ew/2 1339/II | 24 Jan | Rozwadowski, Paris; plenipotentiary, Rome | 78–79 | 1155 | 34 |
| 9253B | Ew/2 1339/II | 24 Jan | military attaché, Bern | 80–81 | 1654 | 32 |
| 9254 | Ew/6 1361/II | 25 Jan | military attaché, Helsingfors | 89, 88 | 1980; 1748; 0948; 5438; 7367 | 501 |
| 9243 | Ew/2 1369/II | 26 Jan | Gen. Rozwadowski, Paris | 90–91 | 2495 | 57 |

Each office copy was compared group by group with its tape. They agree, except where the tape misprints (9253P: 6033 for 6063, 9333 for 9386) or the office copy is blotted (9242: the tape gives 1697 and 9129). 9254 is typed on both sides of one leaf, sent by radio-telegraph, and signed "Haller, Generał-podporucznik, p.o. Szefa Sztabu Gen.". Its two halves of 1339/II differ in text and in key, so they are counted as two telegrams.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each text, and for each key segment of 9254, all 3,628,800 permutations were scored against the unit frequencies with `fit.py` of the CypherSolver target, without using any plaintext. The target's acceptance rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled controls. As a further control, 2,000 random orders were decoded for each segment.

| Text | Digit order | Groups | Margin | Above null | Key A/B hits | Random: max (≥ real) |
|---|---|---:|---:|---:|---:|---:|
| 9241 | 7549280613 | 72 | 120.0 | 198.2 | 54 | 21 (0/2000) |
| 9242 | 9148607352 | 134 | 218.0 | 374.5 | 92 | 36 (0/2000) |
| 9253P | 6487203159 | 34 | 28.5 | 44.0 | 22 | 12 (0/2000) |
| 9253B | 6901724538 | 32 | 44.3 | 56.9 | 24 | 12 (0/2000) |
| 9243 | 3160829547 | 57 | 70.3 | 95.7 | 38 | 19 (0/2000) |
| 9254 (1) | 0691785432 | 83 | 144.7 | 199.1 | 56 | 23 (0/2000) |
| 9254 (2) | 0945183726 | 128 | 205.9 | 330.1 | 91 | 34 (0/2000) |
| 9254 (3) | 3670492581 | 145 | 253.3 | 389.9 | 104 | 34 (0/2000) |
| 9254 (4) | 7093645821 | 106 | 136.2 | 249.5 | 69 | 26 (0/2000) |
| 9254 (5) | 8732490615 | 39 | 51.6 | 81.3 | 26 | 16 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9.) In 9254 the key changes four times. Each change comes after a group of four equal digits (7777, 0000, 5555, 3333), and the next group is a new indicator. Neither the marker nor the indicator is counted as text. The same device, with 9999, occurs in telegram 9282 of this series.

**Counting.** A unit counts as read if its key value is grade A or B (column A/B); if its value comes from parallel work on other telegrams of this code, by the author or by others (O, X); if this paper gives it a value that also makes sense in at least one independent telegram (P); if the value is known only from these telegrams but is forced by the word, a sister copy or a known place name (S); or if its key value is grade C and fits every use here (C).

| Text | Units | A/B | O | X | P | S | C | Unread | A/B alone | + O, X | + P, S | + C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9241 | 72 | 53 | 3 | 0 | 8 | 0 | 5 | 3 | 73.6 | 77.8 | 88.9 | 95.8 |
| 9242 | 134 | 92 | 10 | 1 | 6 | 6 | 11 | 8 | 68.7 | 76.9 | 85.8 | 94.0 |
| 9253P | 34 | 22 | 2 | 0 | 2 | 4 | 4 | 0 | 64.7 | 70.6 | 88.2 | 100.0 |
| 9253B | 32 | 24 | 2 | 0 | 2 | 2 | 2 | 0 | 75.0 | 81.2 | 93.8 | 100.0 |
| 9243 | 57 | 38 | 2 | 0 | 0 | 2 | 4 | 11 | 66.7 | 70.2 | 73.7 | 80.7 |
| 9254 | 501 | 346 | 37 | 4 | 26 | 15 | 32 | 41 | 69.1 | 77.2 | 85.4 | 91.8 |
| All | 830 | 575 | 56 | 5 | 44 | 29 | 58 | 63 | 69.3 | 76.6 | 85.4 | 92.4 |

Without the S values the total is 88.9%. A unit counted as read is not always certain; the "A/B alone" column is the part that rests on the published key. 9254 stands at 91.8%; without its S values it falls to 88.8%.

# Texts

Square brackets mark unread or doubtful units, round brackets supplied letters or words. Inflected endings that the code leaves out are supplied without a mark. Place names are given in their 1920 Polish form.

**9242.** *Wobec [bliski]ej ratyfikacji traktatu pokoju prosi się o wysłanie posiadanych informacji o obecnym stanie sprawy wojsk koalicyjnych przeznaczonych do obsadzenia terenów plebiscytowych. Kiedy można się spodziewać ich przyjazdu? Jak jest (z) francuskiem utrzymaniem łączności tych wojsk z Polską po przybyciu na miejsce? Pożądanem byłoby […] polskich oficerów łącznikowych. Sto pro[…]o. Na nr 1.12[…], nr […]/2: „podać dokładną datę ratyfikacji”, wskutek tamtejszej depeszy nr 1.24 z 4/1 rano załatwione.*

"In view of the [imminent] ratification of the peace treaty, please send what information you have on the present state of the question of the Allied troops intended to occupy the plebiscite areas. When can they be expected to arrive? How do the French stand on keeping these troops in contact with Poland once they are there? It would be desirable to […] Polish liaison officers. […] To no. 1.12…, no. …/2 ('give the exact date of ratification'): settled by your telegram no. 1.24 of 4 January, morning."

The Treaty of Versailles came into force on 10 January 1920, the day after this telegram.

**9241.** *Przedstawić Naczdow do 20-go stycznia, na podstawie znajdującego się u generała Pomiankowskiego pisma M. S. Wojsk. nr 15[…]/z z dnia […] 1., wniosek […]yjny oddziałów pozostałych we Francji z b. armji generała Hallera, w zakresie obchodzącym pana generała.*

"Submit to the Supreme Command by 20 January, on the basis of the letter of the Ministry of Military Affairs no. 15…/z of … January which General Pomiankowski has, a […] proposal for the units of General Haller's former army remaining in France, in so far as it concerns you."

The adjective before "of the units" is unit 1028 + *-yjny*; *likwidacyjny* ("liquidation") and *ewakuacyjny* both fit, and its other uses do not decide. The key gives unit 0619 as *pro* (grade C); here it must be *Francj(a)*, and it fits its other uses ("przez Francję zwrócone", "w Francji"). Unit 9260 (key C *ll*) occurs after *generała* and before *e-ra*, giving *Hallera*; *ll* alone would need a preceding *Ha*.

**9253P** (Paris and Rome). *Prosi się o niezwłoczne zawiadomienie o transportach wojsk koalicyjnych wyjeżdżających na tereny plebiscytowe, ze wskazaniem ich z(…).*

"Please notify us without delay of the transports of Allied troops leaving for the plebiscite areas, with an indication of their […]." The last group is the start of a word; the telegram ends there on both copy and tape.

**9253B** (Bern). *Proszę depeszować o wszystkich pociągach wojsk koalicyjnych udających się na tereny plebiscytowe, które będą przejeżdżać przez Szwajcarję.*

"Please wire about all trains of Allied troops bound for the plebiscite areas that will pass through Switzerland."

**9243.** *Depeszować, [czy] komisja delimitacyjna koalicyjna wyjeżdża do Polski i w jakim składzie. […] proszę o odpowiedź na pismo [nr] 94 (4 […] 4)/3. Depesza nr […]3 z dnia 20 stycz. zaszyfrowana […]a deszyfr[…]em […]!*

"Wire [whether] the Allied delimitation commission is leaving for Poland, and in what composition. […] please answer letter no. …94 (4…4)/3. Telegram no. …3 of 20 January [was] enciphered … deciphered … !" The last sentence complains that a telegram of 20 January could not be deciphered as sent; its key words are unread.

**9254** (Helsingfors; first key). *Dla poinformowania ministra […][…]iego: obecna linja demarkacyjna, zajmowana przez nasze wojska, biegnie: na wschód od […]czawy, między jeziorami Łodzi… i […]y, […], Kukuziszki, [Rud]niki, Sze…, Szyrwinty, Stokliszki, Lipara[…]ianka, Merecz, Druskieniki, wzdłuż Niemna do […], wzdłuż rzeki Marychy do […], na wschód od […], dalej do Widz….*
(second key) *Linja ta różni się od linji demarkacyjnej Focha […]. Zajęcie tej linji było konieczne ze względu na zabezpieczenie linji kolejowej Wilno–Dźwińsk od strony niepewnych Litwinów, […]cych pod wpływem niemieckim, a kontaktujących czasami z bolszewikami.*
(third key) *Linja ta została uznana przez Litwinów jako linja demarkacyjna na podstawie umowy zawartej 26/VII przez generała Rydza-[…] z dowództwem litewskiem. Poprzednia linja demarkacyjna nie mogła być przez Naczdow przyjęta, ponieważ […] linję Wilno–Dźwińsk, niezbędną dla nas wobec operacji przeciw bolszewikom nad Dźwiną. Od 1-go stycznia Litwini stale […] ataki na nasze placówki na tej linji; większe ataki były przeprowadzone 12/1 oddziałem litewskim 100 ludzi na naszą placówkę w […];*
(fourth key) *[…]/1 na placówkę w Stokliszkach […]. 19/1 delegacja mieszkańców Sawy [prosiła] o pomoc z powodu ataków litewskich w rejonie […]. Ponadto Naczdow otrzymuje wiadomości o grupach dużych sił litewskich w rejonach […].*
(fifth key) *[…] wojsk litewskich jest czynna, […] do wojny z Polakami dla zajęcia Wilna. Należy to uważać jako litewską współpracę z bolszewikami i Niemcami.*

"For the information of the [Finnish?] minister: the present demarcation line, held by our troops, runs east of …, between the lakes …, …, Kukuziszki, [Rud]niki, …, Szyrwinty, Stokliszki, Lipara[…]ianka, Merecz, Druskieniki, along the Niemen to …, along the river Marycha to …, east of …, then to Widz…. This line differs from Foch's demarcation line […]. Taking this line was necessary to secure the Wilno–Dźwińsk railway against the unreliable Lithuanians, who are […] under German influence and at times in contact with the Bolsheviks. This line was recognised by the Lithuanians as the demarcation line on the basis of the agreement of 26 July made by General Rydz-[Śmigły] with the Lithuanian command. The previous demarcation line could not be accepted by the Supreme Command, because it [cut] the Wilno–Dźwińsk line, which we need for operations against the Bolsheviks on the Dvina. Since 1 January the Lithuanians have constantly [renewed] attacks on our outposts on this line; larger attacks were made on 12 January by a Lithuanian detachment of 100 men on our outpost at […], on …/1 on the outpost at Stokliszki […]. On 19 January a delegation of the inhabitants of Sawy asked for help because of Lithuanian attacks in the region of […]. The Supreme Command also has news of groups of large Lithuanian forces in the regions of […]. [The attitude?] of the Lithuanian troops is active, [aiming] at war with the Poles to take Wilno. This must be regarded as Lithuanian cooperation with the Bolsheviks and the Germans."

The telegram was sent while the Baltic states, Finland and Poland were meeting at Helsingfors (15–22 January 1920). Szyrwinty (Širvintos), Stokliszki (Stakliškės), Merecz (Merkinė), Druskieniki (Druskininkai), the river Marycha (which flows through Sejny) and Widze (Vidzy) all lie on or near the line held in January 1920. They come out of the code letter by letter (for example *szy-r-win-ty*, *dru-skie-niki*, *mary-cha*), which supports the reading, but many other names in the list are unread. "Rydz-[Śmigły]" rests on *ryd-za* followed by two unread units and *-go*. Two values in the second paragraph, *kon-tak-tują-cy-ch* and *ata-kó-w*, occur only here.

# New values

The data file `values.tsv` lists every value used beyond grade A/B of the key, with tier, source and evidence. Those most useful for other telegrams:

* **8770 = *ły*, not *ną*** (key grade B). *ną* fails in four of its uses and *ły* fits all: *zosta-ły wymienione*, *zosta-ły wysłane*, *pozosta-ły-ch*, *zaję-ły linję* (three OCR copies of 9265), *posiada-ły możność*, *stara-ły się*, *nie nastąpi-ły*.
* **0619 = *Francj(a)*, not *pro*** (key grade C); **9260 = *hall***, not *ll* (key grade C).
* With parallels (P): *przedstaw-* 3663, *pism(a)* 6711, *wniosek* 0997, *chodz* 0797, *ący* 6497, *utrzymani-* 3479, *przybyc-* 0224, *wskutek* 0663, *załatwi-* 7551, second units for *traktat* 3848 and *przeznacz-* 5899, *ach* 8749, *wszystki-* 8823, *tereny* 4997, *demarkacyjn-* 8469, *placówk-* 7025, *Polak* 8945, *ską* 3549, *jezior-* 0751, *zabezpiecz-* 4943, *pewn-* 4831, *ministr-* 7666, *mary(n)-* 7982, *grup(a)* 3125, *ona* 2687; and **6790 = *szki*** when cut to four letters (*Kościu-szki* in 6395, *Ba-szki-rską* in 7023).
* New in version 2 (P): 5370 *poprzedni-*, 5753 *ponieważ*, 8933 *aw*, 9421 *-sk-*, 5307 the number 100, 4261 *mieszka-*, 6491 *drobn-*, 4351 *s*, and **6471 *lip-***, not *czerw-*. In 9254 *lip* is part of a place name after Stokliszki, *lip-ar-a-[9819]-ia-n-ka*, not identified. The inhabitants of 19 January are of a place spelled *s-aw-y*, also not identified.
* Forced here (S): *ratyfikac-* 0753, *plebiscy-* 4272, *Szwajcarj-* 0994, *lim* 6504 and *cyjna* 4170 (*delimitacyjna*), *dż* 5251, *niki* 2421, *lisz* 3950, *ryd* 8366, *ata* 0857, *kon* 7979, *tak* 6204, and others.

Values found by others and used here are credited in `values.tsv`: *wziąć*, *można*, *dźwin*, *większe*, *polskiej* and *uje* (agp1p7, CypherSolver PR 3597, tier X), and values from the author's companion papers on other telegrams of this series (tier O). Several of these (*Pomia-*, *obsadz-*, *udając-*, *dzi*, *ając*, *zie*, *wio*, *pro*, *niezwłoczn-*) were found independently here.

# Search for earlier work

Checked on 28 December 2026, last at 09:59–10:05 UTC: CypherSolver at commit 91c49c6 (all files, by register number and opening groups: the telegrams appear only in the withdrawn audit and sweep lists, with machine drafts; no target, and no note of `key.tsv` cites PDF pp. 70–91); its issues and pull requests; the public repositories of other solvers (OrjanLax345, y22t19053, doranchak, KubaFracek, NoAutopilot/cipher-lab); Zenodo; the AI Decipherment Register; web searches; and the Piłsudski Institute of America's catalogue entry for the Rozwadowski papers (fonds 003). Not checked: *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III (1961, 1964); *Bitwa warszawska. Dokumenty operacyjne* (1995–96); the online files of the Piłsudski Institute (fonds 701), which hold clear copies of some other telegrams of this series; and the Polish and Lithuanian literature on the demarcation line. A clear copy or an earlier print may exist.

# Data and credits

The transcriptions, the values and `check.py`, which recounts every figure above and re-derives the digit orders, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926). The 113 telegrams of `kodst1920b` used as parallels, and the proposed values marked X, are by agp1p7. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.652, part 1.
* CypherSolver, targets `kodst1920`, `kodst1920b`, and `research/kodst1920_key_proposals_2026-12`, <https://github.com/dbourdeau/cyphersolver>.
* Prizmic, M. V., five Polish General Staff cipher telegrams of January and March 1920, 2026, doi:10.5281/zenodo.25712820.
* Prizmic, M. V., four Polish General Staff cipher telegrams of March 1920, 2026, doi:10.5281/zenodo.25708345.
* Prizmic, M. V., the Polish General Staff's cipher telegram of 22 January 1920 to Captain Myszkowski, 2026, doi:10.5281/zenodo.25707728.
