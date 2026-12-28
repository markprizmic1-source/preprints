---
title: "„Przedłużenie terminu rozejmu do 6 tygodni”: three Polish General Staff cipher telegrams of 13–22 December 1920 to Colonel Matuszewski at the Riga peace talks, read in part with a known key (CAW-WBH I.301.8.640, part 2; old CypherSolver catalogue 9445, 9446)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "28 December 2026 · working paper, version 1 (partial reading)"
---

# Summary

Three long outgoing cipher telegrams of the Polish General Staff survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 2, PDF pages 52, 55 and 58). All three are signed by General Kuliński and addressed to Colonel Ignacy Matuszewski, the military member of the Polish peace delegation in Riga:

* dispatch 57593, register 57330/II, of 13 December (called 9446a here);
* dispatch 57593, register 57355/II, of 14 December (9446b);
* dispatch 58875, register 58923/II, of 22 December (9445).

They are in the four-figure staff code *Kod St I*. Craig Vander Galien and later contributors to CypherSolver rebuilt the code's table (target `kodst1920`). The telegrams are sent in five-figure groups, from which the code units are recovered (target `kodst1920b`). 9446a changes its digit order once in mid-text and 9446b twice; each part is read with its own order. Read with the published table, values from earlier papers and some new values, they give:

* **9446b (14 December): Naczdow's line for Matuszewski on the armistice.** The Commander-in-Chief agrees in principle with the colonel's report no. 5. Concessions as important as extending the armistice to six weeks must be <..> by the Bolsheviks under the three points of report no. 5, including prisoners of war. No transit or trade is to be allowed before the peace is signed, for reasons of defence. Experience with Soviet prisoners so far is <..>. The army must be kept mobilised while there is no <..> at home and no state of war abroad. Polish authority is not to be undermined from inside or outside. No obligations can be taken on regarding the urgent organising of foreign forces against the Soviets; that matter belongs to the civil delegation. The Bolsheviks' own breaches are to be pointed out in detail: their withdrawal north of Nieśwież to the border on <..> October instead of 18 October was the first breach of the terms. The <..> army left two railway <..> to secure a bridge under the agreement of the 25th.
* **9446a (13 December): Volhynia.** Soviet troops in Volhynia <..> the Polish population; certain persons named <..>kowski, Danieli(?) and Bagowski were <..>; the Sixth Army demanded <..>. The Soviet Twelfth Army protested to the Polish Sixth Army against anti-Bolshevik <..> in the Polish press. The Sixth Army replied that the press is free, and pointed out that attacks on Poles keep recurring.
* **9445 (22 December): Ukrainian internees and Bolshevik forces near Pskov.** Referring to nos. 57433 and 57086/2: in all, <..> officers and 11,228 soldiers of the Ukrainian army are interned, now held at five places whose names are not read. Major <..>ewicz is to return to Warsaw at once for the staff course; Major Myszkowski will take his place. The Bolsheviks are gathering larger forces in the Pskov area, by incomplete information several <..> armies and several cavalry ones. An explanation is to be demanded and a protest lodged.

Of 734 code units, 470 (64.0%) have a value of grade A or B in the published key. With values published earlier, 595 (81.1%) are read; with the new values, 636 (86.6%). Seven units are conjectures and 91 are open. No telegram reaches 90%: 9446b is read to 88.5%, 9445 to 85.5% and 9446a to 83.4%. By whole words, 333 of 425 (78.4%) are read. **This is a partial reading.** The open units are mostly place and personal names (the internment camps in 9445 above all) and words that occur nowhere else in the texts read so far.

**Status.** These are not first decipherments of the code. As far as checked, no reading of these telegrams has been published. The checks covered CypherSolver's files to commit 2dcc8105 (28 December 2026) and a GitHub-wide code search for the opening groups and register numbers (28 December 2026, 22:47 UTC); Zenodo was also searched. CypherSolver lists both sheets as holds, "needs transcription" (`research/audit_2026-12-13_kodst/holds.tsv`). Its sweep of 13 December describes them by their opening groups with "no interlinear decipherment or associated reading identified" (`research/sweep_2026-12-13_winterposts/`). The published documents of the Riga peace talks, *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III (1964), and the Piłsudski Institute's fonds 701 have **not** been searched. They would probably fill many of the open units, and no priority is claimed.

# The documents

| Cat. | Dispatch | Register | Date | Part, PDF p. | Parts (orders) | Units |
|---|---|---|---|---:|---|---:|
| 9446a | 57593 | 57330/II | 13 Dec 1920 | 2, 58 | 2 (switch after 22222) | 181 |
| 9446b | 57593 | 57355/II | 14 Dec 1920 | 2, 55 | 3 (switch after 77777 and 44444) | 408 |
| 9445 | 58875 | 58923/II | 22 Dec 1920 | 2, 52 | 1 | 145 |

The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. The two sheets of 13 and 14 December carry the same dispatch number 57593 but different registers and texts. They are read as two telegrams, perhaps two instalments of one message. Each sheet was read from contrast-enhanced crops of the WBH scan and checked group by group against an independent machine reading (tesseract); every disagreement was settled on the image. On 9446a six groups are struck out on the sheet before *52496*; they are left out, as the office left them out. On 9446b four groups have a digit that cannot be read (marked *?*). The units they touch are counted, but never as read.

**Key words before the key changes.** Each part that ends before a five-of-a-kind group ends in a Latin word: *colonus* (9446a, before 22222), *lanifici-* (9446b, before 77777) and *coeptum* (9446b, before 44444). This agrees with the author's companion paper on key words in Kod St I (10.5281/zenodo.25713137). There, the word before a key change names the next digit order. These words are counted like the rest of the text.

# Method

On each part the ten digits of the code are replaced by a permutation (Vander Galien's model). All 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext; units with a lost digit are left out of the fit. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each part and their grade A/B hits counted. All six parts pass both. The first parts of 9446a and 9446b have the same order.

| Part | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9445 | 9185076324 | 199.0 | 364.6 | 90 | 38 (0/2000) |
| 9446a part 1 | 8295430761 | 138.0 | 235.4 | 68 | 27 (0/2000) |
| 9446a part 2 | 1842936075 | 124.1 | 191.3 | 53 | 24 (0/2000) |
| 9446b part 1 | 8295430761 | 25.8 | 39.3 | 20 | 10 (0/2000) |
| 9446b part 2 | 7382954061 | 262.0 | 424.0 | 108 | 43 (0/2000) |
| 9446b part 3 | 9701652483 | 352.4 | 553.9 | 133 | 48 (0/2000) |

**Counting.** A unit is counted as read in three cases:

* *Key*: its key value is grade A or B.
* *Others*: its value was published earlier and fits here. These are key values of grade C accepted in earlier papers, and values from the author's and others' papers on other telegrams of this code; each source is named in `values.tsv`.
* *New*: the value is new and at least two independent places support it.

Conjectures and open units are not counted. Separators count as units but not as words. A word counts by its weakest unit.

| Text | Units | Key | Others | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9445 | 145 | 89 | 26 | 9 | **124** | **85.5** | 2 | 19 | 62/79 | 78.5 |
| 9446a | 181 | 121 | 26 | 4 | **151** | **83.4** | 2 | 28 | 72/101 | 71.3 |
| 9446b | 408 | 260 | 73 | 28 | **361** | **88.5** | 3 | 44 | 199/245 | 81.2 |
| All | 734 | 470 | 125 | 41 | **636** | **86.6** | 7 | 91 | 333/425 | 78.4 |

**New values** (39 rows of tier N in `values.tsv`; each has two or more independent places). Among them are *by* (5996: *gdy-by*, *racji by-tu*), *któr(y)* (2489), *mobiliz-* (0399: *z-mobiliz-owanej*, *de-mobiliz-acji*), *zewnątrz* (4615), *zgromadz-* (9777), *wolnośc-* (2796: *wolności słowa*), *delegac-* (3407: *delegacji cywilnej*), *zrozum-* (9463: *do zrozumienia*) and *57* (8980). The value 57 rests on 9445's opening *nr 57-43-3*, which is 57433, the number of the dispatch of 17 December to Matuszewski on the same file (PDF 67). Its other support is a reading of sheet 9330 in the author's parallel work (*sztab 57 dywizji*, which matches the communiqué of 26 August 1920). Several values were first found in the author's parallel work on other sheets of the same file; the evidence for each is given in `values.tsv`.

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied; a hyphen joins units of a word whose reading is not certain.

**9446a part 1** (13 December).
Komunikuje się, że na Wołyniu wojska sowieckie <..>ą <..>je względem ludności polskiej: <..>ją, <..>e, <..>ą niektóre osoby w <..>roji i <..> <..>. <..> w <..> <..>a zostali <..>ie ni: <..>kowski, Da-nie-l-i, Ba-go-w-ski <..>. Dowództwo 6. armji zażądało <..>ania tych <..>i. Należy sprawę tę <..>ć zasadniczo. *Colonus.*
*It is reported that in Volhynia the Soviet troops <..> towards the Polish population: they <..>, <..> and <..> certain persons in <..> and <..>. <..> in <..> were <..>: <..>kowski, Danieli(?), Bagowski. The command of the 6th Army demanded the <..> of these <..>. The matter is to be <..> on principle.*

**9446a part 2.**
Dowództwo 12. armji sowieckiej zwróciło się do dow. 6. ar<..> z protestem przeciw <..>ji przeciwbolszewickiej prowadzonej w prasie polskiej. Dowództwo 6. ar(mji) <..> wyjaśniło, iż wobec wolności słowa i prasy dow. frontu polsk(iego) nie jest <..>e i <..>ło uwagę, że w <..>ja <..>nych <..>ach <..> <..>kich stale się powtarz<..> ataki na Polsk(ę)· <..>.
*The command of the Soviet 12th Army protested to the command of the 6th Army against the anti-Bolshevik <campaign> in the Polish press. The command of the 6th Army <..> explained that, as speech and the press are free, the command of the Polish front is not <..>, and <pointed> out that in <..> <..> attacks on Poland keep recurring <..>.*

**9446b part 1** (14 December).
Na raport nr 5: Naczdow zgadza się zasadniczo ze stanowiskiem pana pułkownika. *La-ni-fi-ci-<..>.*
*To report no. 5: the Commander-in-Chief agrees in principle with the colonel's position.*

**9446b part 2.**
Zaznacza się, że tak ważne <..> nasze, jak przedłużenie terminu <..>a rozejmu do 6 tygodni, musi być przez bolszewików należ(y)cie i <..>ie<..>owane według 3 punktów wymienionych w <..> nr 5 (<..> <..> jeńcy <..>o) i zgodnie z <..>mi instrukcją Naczdow. Na tranzyt i ruch handlowy przed podpisaniem pokoju ze względu na interesy obronne nie godzić się. <..> się to <..> <..>, nie posiadamy <..>dnego środka <..>and go ze do ostatecznego zawarcia pokoju. Dotychczasowe(?) <..> doświadczenia z jeńcami sowieckimi <..> są <..>ne. Postaw(ić) jo. <..>ących czem zarzutuje konieczność trzymania armji zmobilizowanej obecnie, gdy nie ma <..> wewnątrz i nie są w stanie wojennym na zewnątrz. *Coeptum.*
*It is pointed out that concessions of ours as important as the extension of the term of the armistice to 6 weeks must be duly <..> by the Bolsheviks according to the 3 points set out in <report> no. 5 (<..> prisoners of war <..>) and in accordance with the Commander-in-Chief's <..> instruction. Transit and trade before the signing of the peace are not to be agreed to, in the interests of defence. <..> we have no <..> means <..> until the final conclusion of the peace. The experience so far with Soviet prisoners <..> is <..>. <..> the need to keep the army mobilised at present, when there is no <..> at home and they are not in a state of war abroad.*

**9446b part 3.**
Stale i <..> <..> – <..> i na wewnątrz – by naszą <..>ość nie podkopywano, co wobec e-tycz-nie tak <..> <..>cego partnera podkreślam. Co się <..> groźby pilnego organizowania <..> sowieckich sił obcych <..>, to żadnych zobowiązań brać na siebie nie możemy i prowadzenie tej sprawy należy (do) delegacji cywilnej. <..> – by jo· odpowiednio <..> zrozum<..> jego <..>ę i nie <..> <..>, jaką on <..>a, stawiając ciągle zarzuty. Tem samem [jesteśmy] zmuszeni wskazać w szczegółach na <..>ie bolszewików, którzy odejściem na północy od Nieświeża do granicy w dniu <..> października <..> 18 października pierwsi <..>yli przeciw wyraźnym <..> <..>m warunkom przekracza-yjny-m. Komunikuje się: <..> armja pozostawiła 2 <..> kolejowe w o-że-ni nie nad<..>·, celem zabezpieczenia mostu w myśl umowy <..>iej z dnia 25 bm.
*Constantly and <..>, outside and at home, so that our <authority> is not undermined, which I stress in view of so <..> a partner. As for the threat(?) of urgent organising of foreign forces <against> the Soviets, we cannot take on any obligations, and the conduct of this matter belongs to the civil delegation. <..> so that he may duly <..> understand his <..> and not <..> which he <..>, constantly making accusations. For this reason [we are] obliged to point out in detail the <conduct> of the Bolsheviks, who, by withdrawing in the north from Nieśwież to the border on <..> October <instead of> 18 October, were the first to <break> the explicit terms <..>. It is reported: the <..> army left 2 railway <..> at <..> to secure the bridge under the <..> agreement of the 25th of this month.*

**9445** (22 December).
Na nr 57433 i 57086/2 podaje się wiadomości o internowanych Ukraińcach. Razem internowano <..> oficerów i 11228 żołnierzy, <..>onych obecnie w <..>·, <..>u, <..>u, <..>rowie i <..>·. Dokładne <..> <..>a się kurjerem. Major <..>ewicz musi natychmiast wrócić do Warszawy na kursa sztabu; <..> zastąpi go major Myszkowski. W rejonie Pskowa <..> <..> zgromadzą bolszewicy większe siły – według niepełnych danych kilka armij <..>ych i kilka konnych. Wiadomość tę potwierdz<..> źródła. <..>e 10 należy zażądać wyjaśnienia i <..> odpowiedni protest. Szczegóły kurjerem.
*To nos. 57433 and 57086/2: information on the interned Ukrainians. In all <..> officers and 11,228 soldiers have been interned, now <held> at <..>, <..>, <..>, <..> and <..>. The exact <..> will be <sent> by courier. Major <..>ewicz must return to Warsaw at once for the staff course; Major Myszkowski will replace him. In the Pskov area the Bolsheviks <..> are gathering larger forces – by incomplete information several <..> armies and several cavalry ones. This news is confirmed by <..> sources. <..> 10: an explanation is to be demanded and <..> a suitable protest. Details by courier.*

The preliminary peace and armistice of Riga were signed on 12 October 1920 and came into force on 18 October. In December the extension of the armistice and the final treaty were under negotiation, and the Ukrainian army had crossed into Poland and been interned in November. These dates are given as context only; the readings above do not depend on them.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 2: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values from earlier papers on other telegrams of the code, each named in `values.tsv`, including the author's companion papers of 28 December 2026 (markprizmic1-source/preprints and Zenodo).

# Data

The data files are `telegrams.txt` (transcriptions with digit orders, part boundaries and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
