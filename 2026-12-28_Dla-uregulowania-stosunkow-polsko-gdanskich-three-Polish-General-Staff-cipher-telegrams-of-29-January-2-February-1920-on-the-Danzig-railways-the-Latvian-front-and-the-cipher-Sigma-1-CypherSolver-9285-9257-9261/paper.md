---
title: "„Dla uregulowania stosunków polsko-gdańskich”: three Polish General Staff cipher telegrams of 29 January – 2 February 1920 on the Danzig railways, the Latvian front and the withdrawal of the cipher „Sigma 1”, read with a known key (CAW-WBH I.301.8.652/1, pp. 103–111, 126–128; CypherSolver audit nos. 9285, 9257, 9261)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Three outgoing cipher telegrams of the Polish Supreme Command, sent between 29 January and 2 February 1920, survive as typed office copies, with Hughes telegraph tapes and further copies, in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.652, part 1). All are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`). Read with that table, and with further values fixed by parallels in other telegrams, they say:

* **9285** (Ew/2 2671/II, 30 January, to General Rozwadowski in Paris): five demands for settling Polish–Danzig relations: (1) immediate and complete transfer to Poland of the Danzig railway directorate for the lines lying on Polish territory and on the territory of the Free City, under article 104 of the Treaty of Versailles; (2) temporary neutralisation of the railway in the western part of the plebiscite areas, the Marienburg–Deutsch Eylau line, to secure the Danzig–Warsaw line and place it under the Danzig directorate; (3) pressure on Germany to return by the 10th all the rolling stock of the lines it had taken over; (4) consent to a military convention for [..] trains passing through Danzig; (5) a protest against the mandate(?) of Mr Foerster in Danzig. The text goes by courier to the military missions of four [states].
* **9257** (Ew. 2693/II, 2 February, circular to twelve military missions; copies of 1 February to Riga): jointly with the Latvians the line Sarjanka river – three lakes – Pytałowo station has been taken; local raids elsewhere on the eastern front, enemy attacks repulsed, the Podolian front unchanged; on the western front the occupation of the assigned territories may be halted until 10 February by a delay of [five days?] in the arrival of Allied troops at Danzig; the Allied plebiscite commission arrives at Cieszyn on 30 January. The copy for General Karnicki at Yekaterinodar adds that officers for the Polish army must not be sent without prior agreement with the Supreme Command, and should come in one group.
* **9261** (Sz. 3831/II, 29 January, to the front commands): the cipher „Sigma 1”, issued by the Supreme Command under no. [..]50/II, has been [..]; all commands that received it are to be told that correspondence in it is stopped; until a new cipher arrives, the code and cipher [Kod] St held by the front commands is to be used.

Of 567 code units, 392 (69.1%) read with values of grade A or B in the published key; 87.5% when values from parallel work and this paper are added; and 93.1% when 32 grade-C values of the key, each checked against every use here, are also counted (9285 93.5%, 9257 93.6%, 9261 90.8%). Twenty-two of those 32 were also checked and accepted in the author's other work on this code; counting only them, the three texts stand at 91.8%, 91.5% and 90.8%.

**Change in version 3.** The note on priority is corrected. Version 2 said that it was not known which reading came first and that George Lasry's lists do not date his; the dates are now given as far as they exist. Texts, values and counts are unchanged.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Priority.** Version 1 of this paper was published on Zenodo on 28 December 2026 at 11:02 UTC. No earlier dated reading of these telegrams is known. George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has readings of them. His lists (CypherSolver, `research/ww1ciphers_lasry_2026-12-30` and `_2026-12-31`) give the day but not the time for 9257: 28 December. For 9261, 9285 they date the web page, 27 December, but not the reading; where they date both for a telegram in the author's papers, the reading is later than the page. They count the page date as the first publication for 9285.

**Status.** These are not first decipherments: the key is not ours, and since 13 December 2026 CypherSolver has shown rough machine look-ups of these pages, made from OCR (`research/audit_2026-12-13_kodst/fits.tsv`); its audit notes say that pp. 103–104 give "matching partial readings". As far as checked, no full text of any of them was found. The numbers are those of the CypherSolver audit; the entries are no longer in its catalogue. See "Search for earlier work" for what was and was not checked.

# The documents

| No. | Register | Date (1920) | To | PDF pp. | Ind. | Units |
|------|----------------|--------|----------------------|------|------|----:|
| 9285 | Ew/2 2671/II | 30 Jan | Gen. Rozwadowski, Paris | 103 (tape 104) | 2451; 1111; 6666 | 292 |
| 9257 | Ew. 2693/II | 2 Feb | 12 posts; copy to Gen. Karnicki, Yekaterinodar | 107 (tape 108), 109 | 1197; 5555 | 188 |
| 9257R | Ew. 2693/II | 1 Feb | Riga (Capt. Myszkowski), two copies | 110, 111 | 3954 | (144) |
| 9261 | Sz. 3831/II | 29 Jan | the six front commands | 127 (tapes 126, 128) | 1354 | 87 |

Each office copy was compared group by group with its tape. In 9285 two groups under punch holes were taken from the tape. In 9261 the sheet and the tapes differ in four groups (1161/1131, 4606/4306, 0818/0813, 5468/5438); the sheet readings were kept because they give sense. 9257 was counted on the Yekaterinodar copy (p. 109), which repeats the Warsaw sheet group for group and adds Karnicki's paragraph. The two Riga copies are enciphered with their own digit orders; they are not counted, but where their frame units differ from p. 109 at the same place they give second units for the same value (6497 ący, 9553 na, 9660 m, 9697 moż, 5866 do, 3514 .). A related draft, 3831A/II (647/1 p. 121), is cited in the notes of `key.tsv`; the clear page 125 of this file is 3831A, not 9261.

# Method

In *Kod St I* a four-figure unit stands for a word, stem, ending, syllable, number or sign, and on each sheet the ten digits are replaced by a permutation (Vander Galien's model). For each key segment all 3,628,800 permutations were scored against the unit frequencies with `fit.py` of the CypherSolver target, without using any plaintext. The target's acceptance rule is a margin of at least 12 over the next permutation and at least 15 above the best of ten shuffled controls. As a further control, 2,000 random orders were decoded for each segment.

| Text | Digit order | Groups | Margin | Above null | Key A/B hits | Random: max (≥ real) |
|---|---|---:|---:|---:|---:|---:|
| 9285 (1) | 0316749528 | 131 | 244.6 | 371.9 | 93 | 34 (0/2000) |
| 9285 (2) | 7928054316 | 97 | 146.5 | 217.9 | 66 | 28 (0/2000) |
| 9285 (3) | 7954280316 | 68 | 101.8 | 135.0 | 41 | 19 (0/2000) |
| 9257 (1) | 0268439571 | 147 | 246.5 | 322.3 | 100 | 37 (0/2000) |
| 9257 (2) | 9145670823 | 43 | 57.0 | 92.7 | 32 | 15 (0/2000) |
| 9257R1 | 1802954763 | 144 | 247.4 | 338.8 | 97 | 38 (0/2000) |
| 9257R2 | 8294567130 | 144 | 252.9 | 353.2 | 98 | 39 (0/2000) |
| 9261 | 0812756439 | 87 | 140.6 | 202.0 | 65 | 41 (0/2000) |

(Order: the code digit for cipher 0, 1, … 9.) In 9285 and 9257 the key changes after a group of four equal digits (1111, 6666; 5555). As shown in a companion note (Prizmic 2026, doi:10.5281/zenodo.25713137), the short word, mostly Latin, spelled just before the marker names the next digit order. Here the words are *persona* (unit 4376 shortened to seven letters) before 1111, *pol-or* before 6666, and *am-or* (*amor*) before 5555; none of the three is in that note's table, so they add three word–order pairs to it (amor → 9145670823; persona → 7928054316; polor → 7954280316). They are not message text and are not counted.

**Counting.** A unit counts as read if its key value is grade A or B (column A/B); if its value comes from parallel work on other telegrams of this code, by the author (O) or by agp1p7 (X); if this paper gives it a value that also makes sense in at least one independent telegram or parallel copy (P); if the value is known only from these telegrams but is forced by the word or a known fact (S); or if its key value is grade C and fits every use here (C).

| Text | Units | A/B | O | X | P | S | C | Unread | A/B alone | + O, X | + P, S | + C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9285 | 292 | 197 | 27 | 1 | 22 | 9 | 17 | 19 | 67.5 | 77.1 | 87.7 | 93.5 |
| 9257 | 188 | 130 | 23 | 0 | 10 | 4 | 9 | 12 | 69.1 | 81.4 | 88.8 | 93.6 |
| 9261 | 87 | 65 | 3 | 0 | 2 | 3 | 6 | 8 | 74.7 | 78.2 | 83.9 | 90.8 |
| All | 567 | 392 | 53 | 1 | 34 | 16 | 32 | 39 | 69.1 | 78.7 | 87.5 | 93.1 |

Without the S values the total is 90.3%.

# Texts

Polish as read, in the spelling of the time; [..] = unit without a value; (?) = reading of a C value that is less sure; a word in square brackets with letters is a likely sense, not counted.

**9285.** Dla uregulowania stosunków polsko-gdańskich niezbędne jest przeprowadzenie następujących kwestji: 1) natychmiastowe i całkowite przeznaczenie Polsce dyrekcji kolejowej gdańskiej, i to co do linji kolejowych leżących na terytorjum [..], oraz linji leżących na terytorjum Wolnego Miasta, w myśl artykułu 104 traktatu wersalskiego. 2) Uzyskanie czasowej neutralizacji k[..] [..]ej na zachodniej części terenów plebiscytowych – ‖ a [..] linji Malbork (Marienburg) – [..] [..] (Deutsch Eylau), celem osiągnięcia linja Gdańsk–Warszawa i [..][..]kowania tej linji dyrekcji kolejowej gdańskiej. 3) Wywarcia nacisku na Niemcy, aby w myśl [..] [..]iego oddali nam do 10-go bieżącego cały tabor należący do linji kolejowych, przez [..] obętych. ‖ 4) Uzyskać zgodę na konwencję wojskową przy pociągach [..]yjnych przechodzących przez Gdańsk. 5) Złożyć protest przeciw mandatowi pana Foe-r[..][..]a i jego [..]e w Gdańsku. Kurjerem podaje się tekst [..]u do misji wojskowych 4-ch [..]ch [..] car[..].

"To settle Polish–Danzig relations the following points must be carried through: 1) the immediate and complete assignment to Poland of the Danzig railway directorate, both for the railway lines lying on [Polish] territory and for the lines lying on the territory of the Free City, under article 104 of the Treaty of Versailles. 2) Temporary neutralisation of the [railway] in the western part of the plebiscite areas, [namely] the line Malbork (Marienburg) – [Iława] (Deutsch Eylau), so as to secure the Danzig–Warsaw line and the [subordination] of that line to the Danzig railway directorate. 3) Pressure on Germany to hand back to us by the 10th of this month all the rolling stock belonging to the railway lines taken over by [them]. 4) Consent to a military convention for [..] trains passing through Danzig. 5) A protest against the mandate of Mr Foerster and his [..] in Danzig. The text of the [..] is being sent by courier to the military missions of the four [..]."

Article 104 of the Treaty of Versailles, cited correctly, gives Poland the control and administration of the railway system within the Free City, except the street and other railways serving mainly the city's own needs. ‖ marks the key changes.

**9257.** Wspólnie z Łotyszami zajęliśmy linję: rzeka Sarjanka – jezioro B[..]uno – jezioro N.r[..] – jezioro Pi[..] – st. Pytałowo. Na reszcie frontu wschodniego własne lokalne wypady celem [..]enia przedpola. Ataki nieprzyjaciela [..] odparto. Na froncie podolskim naogół nie zmieniono. Na froncie zachodnim [..]now(?) zajmowanie przyznanych terenów. Dalsze [..] możliwe, że zostanie wstrzymane do 10-go lutego na skutek 5 [..]ego opóźnienia w przybyciu wojsk koalicyjnych do Gdańska. 30-go stycznia przybywa do Cieszyna plebiscytowa komisja koalicyjna. ‖ (Karnicki only:) Oficerów do wojsk polskich nie należy wysyłać bez uprzedniego porozumienia z Naczdowem. [..] ich winien być jednorazowo z [..]an przez oficerski [..]ał [..]ający.

"Jointly with the Latvians we have taken the line: Sarjanka river – lake B..uno – lake N.r.. – lake Pi.. – Pytałowo station. On the rest of the eastern front, our own local raids to [clear] the ground in front. Enemy attacks [..] beaten off. On the Podolian front generally no change. On the western front the occupation of the assigned territories [continues]. Further [progress] may be halted until 10 February because of a 5-[day] delay in the arrival of Allied troops at Danzig. On 30 January the Allied plebiscite commission arrives at Cieszyn. (To Karnicki:) Officers for the Polish army must not be sent without prior agreement with the Supreme Command. Their [arrival] should be in one group, [..] by the accompanying officer [personnel]."

Stanisław Haller's mailed "Komunikat o sytuacji wewnętrznej i zewnętrznej" no. 6 of 30 January 1920 (Ew. 2684/II, sent 4 February to the same posts; Piłsudski Institute of America, fonds 701/2/7, pp. 186–196) reports the same events in other words: the joint action with the Latvians "zbliża się ku końcowi", "dalsze zajmowanie przyznanych nam terenów" on the Pomeranian front, and raids "celem uzyskania szerokiego przedpola" on the Volhynian front. It is not the clear text of this telegram.

**9261.** Szyfr „Sigma 1” wydany [..] przez Naczdow za nr [..][..]50/II został [..]ony. Zawiadomić wszystkie [..] [..] dow(ództwa), którym szyfrogram „Sigma 1” został wydany, że korespondencja tym szyfrem wstrzymana. [..] do nadejścia nowego szyfru należy się posługiwać kodem i szyfrowaniem [..] St, który mają Dow(ództwa) frontów.

"The cipher 'Sigma 1', issued [..] by the Supreme Command under no. ..50/II, has been [compromised?]. Notify all [..] commands to which the cryptogram 'Sigma 1' was issued that correspondence in this cipher is stopped. [Until] a new cipher arrives, the code and cipher [Kod] St held by the front commands is to be used."

The name is spelled out in full the first time ("s-i-g-ma 1"); its repeat ("si-gma 1") is fixed by it.

# New values

Values beyond the grade A/B entries of `key.tsv`, with evidence, are in `values.tsv`. The most useful: **9915 = leż-** (6363, 6400, 6438, 6797 "[..]y w naszym interesie"; 9285 "[..]ących"), which fixes 7424 = żą (le-żą-cych) and 8707 = wych (kolejo-wych); **7178 = szyfr** (key grade C, raised: 6314 "tym szyfrem", 6432 "tego szyfru używać", 6449 "kod St 2 i szyfrem Jota 1", 6655 "naraża szyfr na kompromitację"); 8060 = chał (6402 odje-chał, 9258 wyje-chał); 4021 = dalsz- (6728 "Dalsza akcja w toku"); 5926 = nowe (6360); 7752 = pola (przed-pola, confirmed by Komunikat no. 6; 7031 Pola-cy); 9942 zb, 5239 dn (with batch 8: nie-zb-ę-dn-e); 4282 Niemcy; 3848 traktat; 0006 artykuł; 1385 przeciw; 5503 dyrekc-; 0498 koalic-. 4793 = ku (another batch of this work; *jusqu'à* in 9259) is used in a companion text. Two values differ from other batches: 2308 is 5 here (the fifth demand of 9285; "5-[day]" in 9257), and 0583 is uzysk- ("uzyskanie czasowej neutralizacji").

# Search for earlier work

Checked on 28 December 2026: CypherSolver at commit d51a27b (10:19 UTC) (all files, by register number, opening groups and PDF page: the telegrams appear only in the withdrawn audit and sweep lists, with machine drafts; no target; the audit README calls pp. 103–104 "matching partial readings"); its issues and pull requests; the public repositories of other solvers (OrjanLax345, y22t19053, doranchak, KubaFracek, NoAutopilot/cipher-lab, prinz-ai, JOPPA5); Zenodo; the AI Decipherment Register; web searches; and the online files of the Piłsudski Institute of America (fonds 701: searched by register number, names and subject, and every item dated 24 January – 5 February 1920 listed). Fonds 701 holds the mailed situation report no. 6 described above but no clear copy of any of the three telegrams. *Bitwa warszawska. Dokumenty operacyjne* (1995–96) covers August 1920 only. *Polskie Dokumenty Dyplomatyczne* had no volume for 1920 as of 2020 (Engelgard, *Niepodległość i Pamięć* 27/3, 2020). Not checked: *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. II (1961), which is not online; the press communiqués of 28 January – 3 February 1920 (Pomarański, *Pierwsza wojna polska*, 1920), whose online copy could not be reached; and the Polish and German literature on the Danzig railway question of 1920. A clear copy or an earlier print may exist.

# Data and credits

The transcriptions, the values and `check.py`, which recounts every figure above and re-derives the digit orders, accompany this paper. The *Kod St I* table, the digit-permutation model and `fit.py` are the work of Craig Vander Galien and later contributors to CypherSolver (<https://github.com/dbourdeau/cyphersolver>, targets `kodst1920` and `kodst1920b`, pull request 1926). The telegrams of `kodst1920b` used as parallels, and the values marked X, are by agp1p7. The archive's scans are not reproduced.

# References

* CAW-WBH, Warsaw, Naczelne Dowództwo WP, Oddział II, I.301.8.652, part 1.
* Piłsudski Institute of America, New York, fonds 701, Adiutantura Generalna Naczelnego Wodza, folder 701/2/7, pp. 186–196 (Komunikat no. 6, 30 January 1920).
* CypherSolver, targets `kodst1920`, `kodst1920b`, and `research/kodst1920_key_proposals_2026-12`, <https://github.com/dbourdeau/cyphersolver>.
* Treaty of Peace with Germany, Versailles, 28 June 1919, art. 104.
* Prizmic, M. V., "Enciphered with the word Metus": Latin key words that name the next digit order in the Polish staff code Kod St I, 2026, doi:10.5281/zenodo.25713137.
* Prizmic, M. V., five Polish General Staff cipher telegrams of 11–15 January 1920, 2026, doi:10.5281/zenodo.25712809.
* Prizmic, M. V., four Polish General Staff cipher telegrams of March 1920, 2026, doi:10.5281/zenodo.25708345.
