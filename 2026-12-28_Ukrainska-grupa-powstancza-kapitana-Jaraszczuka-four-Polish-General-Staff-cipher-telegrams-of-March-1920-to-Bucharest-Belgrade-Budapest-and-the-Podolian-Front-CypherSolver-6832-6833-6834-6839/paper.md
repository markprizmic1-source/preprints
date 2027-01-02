---
title: "„Ukraińska grupa powstańcza kapitana Jaraszczuka”: four Polish General Staff cipher telegrams of March 1920 to the military attachés in Bucharest, Belgrade and Budapest and to the Podolian Front, read with a known key (CAW-WBH I.301.8.652/2, pp. 98–125; CypherSolver catalogue 6832, 6833, 6834, 6839)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Five cipher texts sent by the Polish Supreme Command (Naczelne Dowództwo WP, Oddział II) in March 1920 survive as typed office copies, three with the Hughes tape pasted on the sheet, in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 2, PDF pp. 98–125). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). For each text the digit order of the sheet was re-derived from the code's vocabulary alone and checked against random orders. Read with the published table and with values fixed by parallels in other telegrams, the texts give:

* **6832 A** (Ew/5 10166/II, 9 March, to the attaché in Bucharest): orders will be issued to the command of the Podolian Front, in reply to his telegram of 29 February.
* **6832 B** (same register and day, to the Podolian Front at Ternopil): a Ukrainian insurgent group under Captain Jaraszczuk is operating against the Bolsheviks in the region of Mohylów; contact should be made with it and it should be helped by sending ammunition from Kamieniec.
* **6833** (Ew/4 10168/II, 6 March, to Belgrade and Bucharest): PAT reports a political agreement between Czechoslovakia, Romania and Yugoslavia; verify and report.
* **6834** (Ew/4 10289A/II, 21 March, to Belgrade): report where the skirmishes between the […] and the Serbs are, who organises them and with what forces.
* **6839** (Ew/4 11245/II, 17 March, to Budapest): follow more closely the opinions of the Hungarian press on the coup in Germany (the Kapp Putsch).

Of 217 code units, 155 (71.4%) read with values of grade A or B in the published key; 204 (94.0%) read when values supported by parallels or fixed by the sense of a single place are added (each listed with its evidence in the data file). Every text is read to at least 90.9%.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Changes in version 2.** Code unit 0438 is *Mohylów* (on the Dniester), not *Kamieniec*. 6832 B uses 0438 for the region and another unit, 3115, for the place the ammunition is to come from; 3115 is *Kamieniec* in other telegrams, so 0438 should be another place. With 2970 = *kur* (*pro-kur-ator* in 9417) the place in brackets reads *Kuryłówka*; it is probably one of the Kuryłowce villages of the Mohylów district, which was not checked on a map. The count rises from 202 to 204 of 217 units.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 06:56 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) date his readings of the following later: 6839 (28 December, 11:44 UTC); 6832 (28 December, 14:03 UTC, for one of his copies; the other copies are not dated). For 6833, 6834 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. The source of each value used here is named in the values file.

**Status.** These are not first decipherments of the code, and the editors of the key had at least the Bucharest sheet of 6832 in hand: the key's note to unit 8242 (*lutego*) cites "z 29 [8242] (652/2 pp. 98–99, 9 March)". As far as checked (CypherSolver catalogue, targets, issues and pull requests to commit e129e0b; Zenodo; the AI Decipherment Register; web searches), no reading of any of the four telegrams was found. This paper gives texts.

# The documents

| Cat. | Register | Date | To | Page | Ind. | Units |
|--------|------------|-------|----------------------------|----:|----:|----:|
| 6832 A | Ew/5 10166/II | 9 Mar | attaché, Bucharest (tape p. 99) | 98 | 1754 | 23 |
| 6832 B | Ew/5 10166/II | 9 Mar | Podolian Front, Ternopil | 100 | 1345 | 72 |
| 6833 | Ew/4 10168/II | 6 Mar | attachés, Belgrade and Bucharest (tape p. 103) | 102 | 1147 | 51 |
| 6834 | Ew/4 10289A/II | 21 Mar | attaché, Belgrade | 109 | 2765 | 49 |
| 6839 | Ew/4 11245/II | 17 Mar | attaché, Budapest (tape on sheet) | 125 | 3547 | 22 |

All by Hughes except 6832 B (pencil: "Tarnopol 9/3 14.35"); 6834's telegraph form reads "49 słów". Page = PDF page of 652 part 2; Ind. = indicator group.

The catalogue counts 6832 once and calls p. 100 "a second version". It is a different and longer telegram under the same register, with its own indicator and addressee; both are read here. All sheets were transcribed twice (whole page, then 2× crops) and, where a Hughes tape survives, against the tape. Notes: on p. 98 a lone "9" after group 9363 is also on the tape (whose header "41/24" counts the indicator and 23 groups) and is left out; on p. 100 two overtyped groups are read as 2162 and 6336 (the alternatives give no value or no sense); on p. 109 one figure is under a punch hole (?886: of the ten possible digits only 9 gives a unit with a value, the quotation mark 8004), and the dark spots on several groups are pencil dots, not overtyping (group 3369).

# Method

*Kod St I* is a four-figure code; on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For every text all 3,628,800 permutations were scored against the code's unit frequencies with `fit.py` of the CypherSolver target, without plaintext; the margin over the best permutation differing on a used digit, and the distance above the best of ten in-group digit shuffles, are reported (the target's acceptance rule is margin ≥ 12 and ≥ 15 above the null). As further controls, the order of 6832 A equals the published order of 6753 (same indicator 1754) and that of 6834 equals the published order of 6752 (same indicator 2765); and 2,000 random orders were decoded for each text.

| Text | Margin | Above null | Key A/B hits (real) | Random orders: max (≥ real) |
|---|---:|---:|---:|---:|
| 6832 A | 26.5 | 31.5 | 16 | 9 (0/2000) |
| 6832 B | 130.6 | 185.4 | 52 | 20 (0/2000) |
| 6833 | 101.4 | 130.8 | 38 | 17 (0/2000) |
| 6834 | 71.1 | 100.0 | 34 | 15 (0/2000) |
| 6839 | 10.7 | 9.8 | 15 | 9 (0/2000) |

6839 (22 units) falls short of the acceptance rule on the frequency fit, but its order is far above every random order, and every swap of two digits loses four to six key values; when only units with grade A/B values are scored, the same order is found with margin 20.8 and 16.8 above the null.

**Counting.** A unit is counted as read if its key value is grade A or B; or if it has a value supported by at least one independent use elsewhere that makes sense (P); or if its key value is grade C and every use, this one included, fits (C); or if it stands in one place only but the split is natural, the key's own definition of grade B (S); or if the reading is forced by the key (F). Units whose value cannot be identified stay unread. New values (data file `values.py`) include: 0438 *Mohylów* (version 1: *Kamieniec*; "na [0438] podolsk-i"; "wzdłuż Dniestru od [0438] do"); 6405 *wysłan-* (seven uses: "zostanie [6405]y", "dywizja [6405]e do Rosji", "będą [6405]e"); 1581 *nawiązać* ("[1581] łączność z Rygą"); 0897 *naboi* ("karabinów i miljon[ów] [0897]"); 8628 *ka* ("marszał[8628]", "wal[8628]ch"); 3829 *podolsk-* ("dow. frontu [3829]iego" also in 6851); 0910 *Czechosłowac-* ("rokowania między [0910] a Jugosławją"); 0942 *opinj-* and 5690 *przewrot-* ("stanowisko rządu wobec niemieckiego [5690]u", 652/2 p. 126); 1820, a separator (about twenty uses, all between clauses); 8066 *organizow-*; 6604 *ter-* and 9448 *um* (terytorjum). Unit 7814 = "keep the first nine letters" is from Prizmic (2026, catalogue 6743). The audit decodes of other 652 sheets (CypherSolver `research/audit_2026-12-13_kodst`) rest on OCR and are noisy; they were used only as parallels.

| Text | Units | Key A/B | + P | + C | + S/F | Read | % |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6832 A | 23 | 16 | 2 | 3 | 0 | 21 | 91.3 |
| 6832 B | 72 | 52 | 8 | 7 | 3 | 70 | 97.2 |
| 6833 | 51 | 38 | 5 | 5 | 0 | 48 | 94.1 |
| 6834 | 49 | 34 | 8 | 1 | 2 | 45 | 91.8 |
| 6839 | 22 | 15 | 4 | 1 | 0 | 20 | 90.9 |
| All | 217 | 155 | 27 | 17 | 5 | 204 | 94.0 |

# Texts

Square brackets: unread unit(s); round brackets in the English: supplied words.

**6832 A.** *Na tamt[ejszy] nr 9[…] z 29 lutego. Wydane zostaną […]e rozkazy dow[ództwu] frontu podolskiego.*
"In reply to your no. 9… of 29 February: […] orders will be issued to the command of the Podolian Front."

**6832 B.** *W rejonie Mohylowa (Kuryłówka […]) operuje przeciw bolszewikom ukraińska grupa powstańcza kapitana Jaraszczuka, z którą należałoby nawiązać kontakt i pomóc jej drogą wysłania jednego do dwóch tysięcy rosyjskich i […]kich naboi z Kamieńca.*
"In the region of Mohylów (Kuryłówka […]) a Ukrainian insurgent group under Captain Jaraszczuk is operating against the Bolsheviks. Contact should be made with it, and it should be helped by sending one to two thousand Russian and […] rounds from […]." The code spells *rejonie* as r-e-o-nie; the syllable *ra* in the name rests on a grade C unit, so *Jaroszczuk* is possible; the captain is not identified.

**6833.** *P.A.T. podaje depeszę z […] z 4 marca o zawarciu umowy politycznej w […]u […]u między Czechosłowacją, Rumunją i Jugosławją. Sprawdzić i donieść o wyniku telegraficznie.*
"PAT reports a telegram from […] of 4 March on the conclusion of a political agreement in […] between Czechoslovakia, Romania and Yugoslavia. Verify and report the result by telegraph." The wording repeats the formula of 6435 ("Gazeta Warszawska podaje depeszę … sprawdzić i donieść o wyniku telegraficznie").

**6834.** *Na tamtejszą depeszę z 16.3.20 „[…]”. Donieść, na jakiem terytorjum [potycz/utarcz]ki między […]ami a Serbami, przez kogo organizow[…] […] – jakie siły.*
"To your telegram of 16.3.20: report on what territory the skirmishes between the […] and the Serbs are, by whom (they are) organised […], and what forces." The opponents' name is a stem cut to six letters plus *-ami*; *Bułgarami* or *Madjarami* would fit the form, *Albańczykami* would not, though Yugoslav–Albanian clashes are better attested for March 1920. It stays open.

**6839.** *Proszę baczniej śledzić opinje prasy węgierskiej […] przewr[ocie] w Niemczech.*
"Please follow more closely the opinions of the Hungarian press (on) the coup in Germany." The Kapp Putsch began on 13 March 1920, four days before.

# Context and limits

The telegrams belong to the weeks of the Polish–Romanian military talks in Warsaw (13–24 March 1920) and of Polish contacts with Ukrainian forces on the Podolian front. A three-state agreement of early March was rumoured but not concluded; the first Little Entente treaty (Czechoslovakia–Yugoslavia) was signed in August 1920, so 6833 asks the attachés to check a press report. No clear-text drafts were found in CAW I.301.8.630 parts 1–2 or 647 part 2; parts 647/1, 647/3 and 629 were not searched, nor the printed *Polskie dokumenty dyplomatyczne 1920*. Fifteen units remain unread, among them two place names in 6832 B and the people in 6834.

# References

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.652, part 2 (official WBH scan, archived by the Internet Archive, 6 July 2020), PDF pp. 98–125.
* CypherSolver, target `kodst1920`: Kod St I key, `fit.py`, sheet keys (Craig Vander Galien and contributors; PR #1926 and later). https://github.com/dbourdeau/cyphersolver, commit e129e0b.
* Prizmic, M. V. (2026). "Komendant Piłsudski będzie 26.I" … (CypherSolver catalogue 6743). Zenodo. https://doi.org/10.5281/zenodo.25707728.
* Hansard, House of Commons, 29 March 1920, "Albania". https://api.parliament.uk/historic-hansard/commons/1920/mar/29/albania.

*Data:* transcriptions, the table of values with evidence, and `check.py`, which repeats every count above, are in the data file of this record.
