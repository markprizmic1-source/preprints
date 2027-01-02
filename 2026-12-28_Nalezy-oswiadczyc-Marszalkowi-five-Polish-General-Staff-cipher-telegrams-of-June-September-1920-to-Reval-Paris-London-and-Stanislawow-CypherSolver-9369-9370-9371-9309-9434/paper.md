---
title: "„Należy oświadczyć Marszałkowi”: five Polish General Staff cipher telegrams of June–September 1920 to Reval, Paris, London and Stanisławów, read with a known key (CAW-WBH I.301.8.640, parts 3, 5 and 7; old CypherSolver catalogue 9434, 9369, 9370, 9371, 9309)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 4"
---

# Summary

Five cipher telegrams of the Polish Supreme Command, Division II, survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table, and with values fixed by parallels in other telegrams, they give:

* **9434** (10 June, to Captain Bogusławski, Reval): protection and money for a Colonel Smirnov, at the expense of the Ministry of Military Affairs.
* **9369** (12 August, to Captain Morstin, Paris): asks him to repeat the name of a general in his telegram of 9 August.
* **9370** (14 August, to Morstin, during the Battle of Warsaw): how to treat a man named Jechalski, and what to tell "the Marshal" about a peaceful settlement with the Soviets. Three words in that message are conjectures.
* **9371** (14 August): two different texts under one number, to London and to Morstin in Paris, both asking who had been spreading certain news.
* **9309** (26 September, to Lt. Col. Sławek, Stanisławów): a Ukrainian general is carrying a signed Ukrainian–Polish document in a red wallet, and Warsaw would very much like to have it.

Of 382 code units, 274 (71.7%) have a value of grade A or B in the published key. With values supplied by others 313 (81.9%) are read, and with the new values 361 (94.5%). Nine more are conjectures, marked and not counted; twelve are open. Every text is read to 90% or more of its units. By whole words the share is lower: 196 of 216 (90.7%), with the London text (86.4%) and 9309 (86.2%) below 90%.

**Version 2** reads the name in 9434, *ab-ła-mo-wicz*: Captain Abłamowicz, that is Konstanty Abłamowicz, a cavalry captain of Section II and deputy military delegate at the Reval legation from 1920 (zolnierze-niepodleglosci.pl, no. 180905). In 9370 unit 0839, guessed as *zamierza* ("intends") in version 1, is *robi*: Captain Morstin is to find out what Jechalski is doing. In 9309 *koncesj-* is no longer a conjecture.

**Change in version 4.** The note on priority is corrected. Version 3 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 3.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 10:39 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 9434 (28 December, 14:03 UTC); 9371 (28 December, 14:03 UTC, for one of his copies; the other copies are not dated). For 9369 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication. For 9309, 9370 they give no date.

**Status.** These are not first decipherments of the code, and CypherSolver has carried rough machine look-ups of these pages, from OCR, since 13 December 2026 (`research/audit_2026-12-13_kodst`). As far as checked (CypherSolver files, issues and pull requests to commit 86d997c; six other public cipher repositories; Zenodo; the AI Decipherment Register; web searches; 28 December 2026), no full reading was found. The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II (1961) and III (1964), and *Bitwa warszawska. Dokumenty operacyjne* (1995–96) have **not** been searched. A clear text of 9370 in particular may stand there, so no priority is claimed.

# The documents

| Cat. | Dispatch | Register | Date | To | Part, page | Ind. | Units |
|-----|-------|--------|------|-------------------------|------:|---:|---:|
| 9434 | 22670 | 23952/II | 10 Jun | Capt. Bogusławski, Reval | 3, 117 | 6345 | 59 |
| 9369 | 35529a | 35333/II | 12 Aug | Capt. Morstin, Paris | 5, 126 | 4036 | 23 |
| 9370 | 35963 | 35335 | 14 Aug | Capt. Morstin, Paris | 5, 128 | 4035 | 116 |
| 9371 L | 36113a | 35336/II | 14 Aug | military plenipotentiary, London | 5, 129 | 4729 | 33 |
| 9371 P | 36113a | – | 14 Aug | Capt. Morstin, Paris | 5, 130 | 4076 | 24 |
| 9309 | 44272 | 43046/II | 26 Sep | Lt. Col. Sławek, Stanisławów (by Hughes) | 7, 70 | 3284 | 127 |

Page = PDF page; Ind. = indicator group, not counted. The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. Every sheet was transcribed twice from the scan. Three notes: the sheet of 9370 carries the count "117-72", which agrees with its 117 groups; in the 6th group of 9369 (5113) and the 24th of 9309 (0445) one figure is typed or struck over another. The dispatch number 22670 also stands on a sheet of 7 June (p. 109, catalogue 9433).

# Method

*Kod St I* is a four-figure code; on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each text.

| Text | Digit order | Margin | Above best shuffle | Key A/B hits (real) | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9434 | 5239740168 | 108.4 | 158.5 | 52 | 18 (0/2000) |
| 9369 | 9431068725 | 21.8 | 49.3 | 17 | 10 (0/2000) |
| 9370 | 7480239156 | 208.2 | 312.0 | 82 | 29 (0/2000) |
| 9371 L | 3451697802 | 27.9 | 49.9 | 20 | 12 (0/2000) |
| 9371 P | 7480239156 | 31.0 | 37.8 | 14 | 10 (0/2000) |
| 9309 | 4760312895 | 217.1 | 327.1 | 89 | 30 (0/2000) |

**Counting.** A unit is read if its key value is grade A or B (*Key*); if its value comes from others or from earlier papers and fits here (*Others*: key values of grade C, values proposed in CypherSolver by the contributor agp1p7, PR #3597, and values of Prizmic 2026a, b, d); if at least two independent places support it, or one other place does (*New*); or if this one place forces it (*S*: *cha* in "Marszałka Fo-cha", *fel* in "port-fel-u"). Conjectures (*J*) and open units are not counted as read. A word counts by its weakest unit.

| Text | Units | Key | Others | New | S | **Read** | **%** | J | Open | Words read | % |
|--------|------:|-----:|-------:|-----:|---:|------:|------:|---:|------:|-----------:|------:|
| 9434 | 59 | 52 | 2 | 4 | 0 | **58** | **98.3** | 1 | 0 | 33/34 | 97.1 |
| 9369 | 23 | 17 | 4 | 1 | 0 | **22** | **95.7** | 0 | 1 | 13/14 | 92.9 |
| 9370 | 116 | 82 | 13 | 16 | 0 | **111** | **95.7** | 4 | 1 | 60/65 | 92.3 |
| 9371 L | 33 | 20 | 5 | 4 | 1 | **30** | **90.9** | 2 | 1 | 19/22 | 86.4 |
| 9371 P | 24 | 14 | 3 | 6 | 0 | **23** | **95.8** | 0 | 1 | 15/16 | 93.8 |
| 9309 | 127 | 89 | 12 | 15 | 1 | **117** | **92.1** | 2 | 8 | 56/65 | 86.2 |
| All | 382 | 274 | 39 | 46 | 2 | **361** | **94.5** | 9 | 12 | 196/216 | 90.7 |

Without the two *S* values the London text falls to 87.9% and 9309 to 91.3%.

**New values.** All are in `values.tsv` with their evidence. The firmest come from 9370 itself, which repeats 9369 at its close and cites it by number: "nr 3-[3527]-[8142]-a" must be 35529a, so 3527 = 55 and 8142 = 29, and *ge-ne-[8903]-ła* stands where 9369 has *generała*, so 8903 = *ra*. Others: 5943 *decyz-* ("[5943]ja ostateczna będzie podana", 7163); 7949 *już* ("[7949] po zawarciu rozejmu", 6295); 4453 *dokument* ("odpowiednie [4453]y na wyjazd do Rosji", 6845); 1688 *Ukrain-*; 5827 *wschodn-*; 3482 *jest* ("sprawa broni [3482] obecnie najważniejsza", 6403); 6219 *kto*; 3719 *mów-*; 3286 *jad-*. New in version 2: 5012 *ab* (also in 8978, to Reval); 0839 *robi* ("czy robi-one przygotowania", 6372; "do prze-robi-enia", 6316); 5597 *koncesj-* ("wiadomości koncesj-i Vanderlipa", 6372). Several were reached separately in the author's readings of other telegrams of the series (Prizmic 2026c).

**Corrections to the published key.** Two grade C entries look wrong. Unit 0619 is given as *pro*; *Francja* fits its other uses ("Rumunja [0619] zbrojnie po stronie Polski", 7057; "przez [0619] zwrócone", 6441). Unit 5002 is given as *niesie*; *sie* fits (Stara [Sie]niawa, 6418; [Sie]miatycze, 9383; "w pa[sie] neutralnym", 6425). For unit 7160, read as *a* in Prizmic 2026a, *al* is better: *z al-bo* (6691), *nie zezw-al-a* (6470), *Jech-al-ski* here.

# Texts

‹…› = open unit; square brackets = conjecture; round brackets = ending supplied. Case endings that the code leaves out are filled in silently in the Polish.

**9434.** *Na nr 7 z 3/6. Pułkownikowi Smirnow(owi) udzielić opieki i pomocy pieniężnej. Koszta na rachunek M.S.Wojsk. O terminie przejazdu granicy [donieść]. Instrukcje uzupeł(niające) nr 97 z dnia 15 maja otrzymał kapitan Abłamowicz.*

"To no. 7 of 3 June. Give Colonel Smirnov protection and financial help. Costs to the account of the Ministry of Military Affairs. [Report] the date he crosses the border. Captain Abłamowicz has received the supplementary instructions no. 97 of 15 May."

**9369.** *Na tamt. nr 2‹…›/a z 9 sierpnia: powtórzyć nazwisko generała wymienionego w tejże depeszy.*

"To your no. 2‹…›/a of 9 August: repeat the name of the general mentioned in that dispatch."

**9370.** *Wyjechał do Paryża Jechalski. Należy trzymać się w stosunku do niego delikatnie i starać się [ustal]ić, co robi. Należy oświadczyć Marszałkowi, że Polska nie [widzi] możności pokojowego zakończenia sprawy z Sowietami [bez] silnej decyzji zbrojnej, którą już dziś pod Warszawą rozpoczyn[amy]. Powtarza się depeszę z dnia 12 sierpnia nr 35529a:* (the text of 9369 follows in full).

"Jechalski has left for Paris. He is to be treated with tact, and you should try to [find out] what he is doing. The Marshal is to be told that Poland does not [see] a possibility of settling the matter with the Soviets peacefully [without] a strong armed decision, which [we are] beginning near Warsaw this very day. The dispatch of 12 August, no. 35529a, is repeated:" (text of 9369).

The sentence to the Marshal must not be quoted as certain. *Nie*, *możności*, *pokojowego zakończenia*, *silnej decyzji zbrojnej* and *już dziś pod Warszawą* are supported. The verb after *nie* (unit 7175) and the word before *silnej* (3955) are guesses from this sentence alone, and they decide what Poland was telling him.

**9371, London.** *Proszę natychmiast zameldować jak najdokładnie(j), kto i kiedy dał informacje o [rzekom]ym nie[zadowol]eniu Francji i Marszałka Focha, zawarte w tamt. nr 18‹…›.*

"Please report at once, as exactly as possible, who gave the information about the [alleged displeasure] of France and Marshal Foch contained in your no. 18‹…›, and when."

**9371, Paris.** *Natychmiast zameldować jak najdokładnie(j), kto i kiedy rozsiewał fałszywe wiadomości, o których mówi tamt. nr 2‹…›.*

"Report at once, as exactly as possible, who was spreading the false news of which your no. 2‹…› speaks, and when."

The two texts share a number, a date and an opening, and look like two halves of one inquiry, but neither says so. "Displeasure" rests on *nie-‹…›-en-iu* alone. *Zameldować* could be *przedstawić*, and *fałszywe* could be *mylne*, with the same sense.

**9309.** *Ukraiń(ski) generał [Z]ieliński, jadący do Głównego Atamana, wziął ze sobą w czerwonym portfelu dokument, zawierający układ ukraińsko-polski, podpisany przed kilkoma dniami w Warszawie przez [pełnomocnik]ów obu stron. Za koncesje ‹…›owe i ‹…›owe Anglja ma się godzić na ‹…› Ukrainę, obejmującą w za‹…›i ‹…›o‹…›ą również Galicję Wschodnią. Posiadanie tego [dokument]u jest dla nas bardzo ważne i nie trzeba byłoby szczędzić kosztów dla zdobycia ‹…›nych wiadomości.*

"The Ukrainian general [Z]ieliński, on his way to the Chief Ataman, has taken with him, in a red wallet, a document containing a Ukrainian–Polish agreement signed a few days ago in Warsaw by [plenipotentiaries] of both sides. In return for ‹…› and ‹…› concessions England is to agree to a ‹…› Ukraine which would also take in ‹…› Eastern Galicia. Having this [document] is very important to us, and no expense should be spared to obtain ‹…› information."

"Ukrainian–Polish" is spelled out by the code, but the next sentence is about England, and ten of the eleven units not read lie in it and the sentence after it. Until they are known, no agreement should be inferred from this text. *Kilkoma* could be *dwoma* (two days ago), and *układ* could be *traktat*.

# Context and limits

*The Marshal.* Captain Ludwik Hieronim Morstin is recorded as Polish liaison officer at Marshal Foch's staff in February 1921 (Bułhak 2025), and 9371 names Foch on the same day as 9370. Foch is therefore the likely addressee of the message in 9370, though the sheet does not name him. Jechalski was not identified.

*Smirnov.* The sheet of 7 June to the same post (p. 109) asks, in the author's unpublished working reading, for the sum of money that Smirnov wanted. That supports the name, which is spelled here in four units.

*The Ukrainian general.* The code spells *-ie-li-n-ski*; the first letter is not in the text. General Wiktor Zelinski, in Polish also Zieliński, headed the Ukrainian military mission in Poland, whose papers are in the Piłsudski Institute of America (701/7/1). "Chief Ataman" was the title of Symon Petliura. The name is a good fit, not proof.

*What 9309 asks.* It does not order anyone to take the document. It says that having it is very important and that no cost should be spared. Whether anything was done is unknown.

The telegrams answered here (Reval no. 7, Paris nos. 2‹…›/a and 2‹…›, London no. 18‹…›) were not found. They, and the printed collections named above, are the likeliest sources for the open units.

# References

* Bułhak, H. (2025). "Rokowania o zawarcie francusko-polskiej konwencji wojskowej w świetle zapisków szefa francuskiego Sztabu Generalnego gen. Edmonda Buata w lutym 1921 roku". *Dzieje Najnowsze* 57 (2). https://doi.org/10.12775/DN.2025.2.03.
* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, parts 3, 5 and 7 (official WBH scans, archived by the Internet Archive, 3 July 2020).
* CypherSolver, targets `kodst1920` and `kodst1920b`: Kod St I key, `fit.py`, texts (Craig Vander Galien, agp1p7 and other contributors; PRs #1926, #3323, #3597). https://github.com/dbourdeau/cyphersolver, commit 86d997c.
* Piłsudski Institute of America, fonds 701/7/1, Ukrainian Military Mission in Poland (papers of Gen. Wiktor Zelinski), reproduced on Wikimedia Commons.
* Prizmic, M. V. (2026a). "Komendant Piłsudski będzie 26.I" … (CypherSolver catalogue 6743). Zenodo. https://doi.org/10.5281/zenodo.25707728.
* Prizmic, M. V. (2026b). "Ukraińska grupa powstańcza kapitana Jaraszczuka" … (catalogue 6832, 6833, 6834, 6839). Zenodo. https://doi.org/10.5281/zenodo.25708345.
* Prizmic, M. V. (2026c). "Dotychczas 7 dywizji bolszewickich rozbitych" … (catalogue 9325, 9326, 9331, 9332, 9333). Zenodo. https://doi.org/10.5281/zenodo.25712596.
* Prizmic, M. V. (2026d). "Pan Iszkowski jest osobą prywatną" … (catalogue 6751). Zenodo. https://doi.org/10.5281/zenodo.25708311.

*Data:* transcriptions with word divisions, the table of values with evidence, and `check.py`, which repeats every count above, are in the data file of this record.
