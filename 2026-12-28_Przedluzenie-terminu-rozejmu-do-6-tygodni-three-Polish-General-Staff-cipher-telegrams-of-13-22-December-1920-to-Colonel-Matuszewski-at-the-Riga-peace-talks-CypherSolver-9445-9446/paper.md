---
title: "„Przedłużenie terminu wypowiedzenia rozejmu do 6 tygodni”: three Polish General Staff cipher telegrams of 13–22 December 1920 to Colonel Matuszewski at the Riga peace talks, read in part with a known key (CAW-WBH I.301.8.640, part 2; old CypherSolver catalogue 9445, 9446)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 3"
---

# Summary

Three long outgoing cipher telegrams of the Polish General Staff survive as typed office copies in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 2, PDF pages 52, 55 and 58). All three are signed by General Kuliński and addressed to Colonel Ignacy Matuszewski, the military member of the Polish peace delegation in Riga:

* dispatch 57593, register 57330/II, of 13 December (called 9446a here);
* dispatch 57593, register 57355/II, of 14 December (9446b);
* dispatch 58875, register 58923/II, of 22 December (9445).

They are in the four-figure staff code *Kod St I*. Craig Vander Galien and later contributors to CypherSolver rebuilt the code's table (target `kodst1920`). The telegrams are sent in five-figure groups, from which the code units are recovered (target `kodst1920b`). 9446a changes its digit order once in mid-text and 9446b twice; each part is read with its own order. Read with the published table, values from earlier papers and some new values, they give:

* **9446b (14 December): the High Command's line for Matuszewski on the armistice.** The High Command (*Naczdow*, Naczelne Dowództwo) agrees in principle with the colonel's report no. 5. Concessions as important as lengthening the notice period of the armistice to six weeks must be <..> by the Bolsheviks under the three points of report no. 5, including prisoners of war. No transit or trade is to be allowed before the peace is signed, for reasons of defence. Experience with Soviet prisoners so far is <..>. The army must be kept mobilised while there is no <..> at home and no state of war abroad. Polish authority is not to be undermined from inside or outside. No obligations can be taken on regarding the urgent organising of foreign forces against the Soviets; that matter belongs to the civil delegation. The Bolsheviks' own breaches are to be pointed out in detail: their withdrawal north of Nieśwież to the border on <..> October instead of 18 October was the first breach of the terms. The <..> army left two railway <..> to secure a bridge under the agreement of the 25th.
* **9446a (13 December): Volhynia.** Soviet troops in Volhynia <..> the Polish population; certain persons named <..>kowski, Danieli(?) and Bagowski were <..>; the Sixth Army demanded <..>. The Soviet Twelfth Army protested to the Polish Sixth Army against anti-Bolshevik <..> in the Polish press. The Sixth Army replied that the press is free, and pointed out that attacks on Poles keep recurring.
* **9445 (22 December): Ukrainian internees and Bolshevik forces near Pskov.** Referring to nos. 57433 and 57086/2: in all, <..> officers and 11,228 soldiers of the Ukrainian army are interned, now held at five places whose names are not read. Major <..>ewicz is to return to Warsaw at once for the staff course; Major Myszkowski will take his place. The Bolsheviks are gathering larger forces in the Pskov area, by incomplete information several <..> armies and several cavalry ones. An explanation is to be demanded and a protest lodged.

Of 734 code units, 470 (64.0%) have a value of grade A or B in the published key. With values published earlier, 611 (83.2%) are read; with the new values, 637 (86.8%). Seven units are conjectures and 90 are open. No telegram reaches 90%: 9446b is read to 88.7%, 9445 to 85.5% and 9446a to 83.4%. By whole words, 334 of 425 (78.6%) are read. **This is a partial reading.** The open units are mostly place and personal names (the internment camps in 9445 above all) and words that occur nowhere else in the texts read so far.

**Changes in version 2.**

* Unit 7379, open in version 1, is *wypowiedzeni-* ("notice"). 9446b therefore reads "przedłużenie terminu wypowiedzenia rozejmu do 6 tygodni": the *notice period* of the armistice, not the armistice, was to be lengthened to six weeks. The title, which had left out the unread word, is corrected. The reasons are given under "The notice period".
* *Naczdow* is the High Command (Naczelne Dowództwo), not "the Commander-in-Chief".
* One more unit and one more word are read. A section sets the telegram beside the memoir of the chief delegate, Jan Dąbski. The digit orders and transcriptions are unchanged.

**Changes in version 3.** Code unit 0218 is a sign, "drop the last letter of the entry before it" (shown in 10.5281/zenodo.25752907), not *przekracza*. In the text this takes the false *przekracza* out of one word, the adjective in *-yjnym*, which is open again.

**An earlier reading, found after version 1.** George Lasry has read these telegrams in part on his site The WWI Cipher Repository (www.ww1ciphers.com; 9445 (no. 58875): /m/1455; 9446a (no. 57593, 13 December): /m/1461; 9446b (no. 57593, 14 December): /m/1458), with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. By the dates he gave to CypherSolver (`research/ww1ciphers_lasry_2026-12-30/requests.md`) his readings went online on 28 December 2026 at 14:03 UTC, some hours before version 1 of this paper. **The first published readings are therefore his.** The checks for the earlier version did not cover his site; the readings were found on 1 January 2027. The source of each value used here is named in `values.tsv`. In his texts unit 7379 is open.

**Status.** These are not first decipherments of the code. As far as checked, no reading of these telegrams was found for the earlier version (Lasry's site was not checked; see above). The checks covered CypherSolver's files to commit 2dcc8105 (28 December 2026) and a GitHub-wide code search for the opening groups and register numbers (28 December 2026, 22:47 UTC); Zenodo was also searched. CypherSolver lists both sheets as holds, "needs transcription" (`research/audit_2026-12-13_kodst/holds.tsv`). Its sweep of 13 December describes them by their opening groups with "no interlinear decipherment or associated reading identified" (`research/sweep_2026-12-13_winterposts/`). The published documents of the Riga peace talks, *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vol. III (1964), and the Piłsudski Institute's fonds 701 have **not** been searched. They would probably fill many of the open units, and no priority is claimed.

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
| 9445 | 145 | 89 | 30 | 5 | **124** | **85.5** | 2 | 19 | 62/79 | 78.5 |
| 9446a | 181 | 121 | 27 | 3 | **151** | **83.4** | 2 | 28 | 72/101 | 71.3 |
| 9446b | 408 | 260 | 84 | 18 | **362** | **88.7** | 3 | 43 | 200/245 | 81.6 |
| All | 734 | 470 | 141 | 26 | **637** | **86.8** | 7 | 90 | 334/425 | 78.6 |

**New values** (25 rows of tier N in `values.tsv`; each has two or more independent places). Among them are *wypowiedzeni-* (7379: see "The notice period"), *by* (5996: *gdy-by*, *racji by-tu*), *któr(y)* (2489; another paper gives *którzy*), *mobiliz-* (0399: *z-mobiliz-owanej*, *de-mobiliz-acji*), *zewnątrz* (4615), *wolnośc-* (2796: *wolności słowa*), *delegac-* (3407: *delegacji cywilnej*) and *zrozum-* (9463: *do zrozumienia*). Several values first found in this work were published a few hours earlier in the author's companion papers on other sheets of the same file. They are marked there as tier P, with the paper named, for example *zgromadz-* (9777) and *57* (8980). 9445 confirms *57*: its opening *nr 57-43-3* is 57433, the number of the dispatch of 17 December to Matuszewski on the same file (PDF 67).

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
*To report no. 5: the High Command agrees in principle with the colonel's position.*

**9446b part 2.**
Zaznacza się, że tak ważne <..> nasze, jak przedłużenie terminu wypowiedzenia rozejmu do 6 tygodni, musi być przez bolszewików należ(y)cie i <..>ie<..>owane według 3 punktów wymienionych w <..> nr 5 (<..> <..> jeńcy <..>o) i zgodnie z <..>mi instrukcją Naczdow. Na tranzyt i ruch handlowy przed podpisaniem pokoju ze względu na interesy obronne nie godzić się. <..> się to <..> <..>, nie posiadamy <..>dnego środka <..>and go ze do ostatecznego zawarcia pokoju. Dotychczasowe(?) <..> doświadczenia z jeńcami sowieckimi <..> są <..>ne. Postaw(ić) jo. <..>ących czem zarzutuje konieczność trzymania armji zmobilizowanej obecnie, gdy nie ma <..> wewnątrz i nie są w stanie wojennym na zewnątrz. *Coeptum.*
*It is pointed out that concessions of ours as important as the lengthening of the notice period of the armistice to 6 weeks must be duly <..> by the Bolsheviks according to the 3 points set out in <report> no. 5 (<..> prisoners of war <..>) and in accordance with the High Command's <..> instruction. Transit and trade before the signing of the peace are not to be agreed to, in the interests of defence. <..> we have no <..> means <..> until the final conclusion of the peace. The experience so far with Soviet prisoners <..> is <..>. <..> the need to keep the army mobilised at present, when there is no <..> at home and they are not in a state of war abroad.*

**9446b part 3.**
Stale i <..> <..> – <..> i na wewnątrz – by naszą <..>ość nie podkopywano, co wobec e-tycz-nie tak <..> <..>cego partnera podkreślam. Co się <..> groźby pilnego organizowania <..> sowieckich sił obcych <..>, to żadnych zobowiązań brać na siebie nie możemy i prowadzenie tej sprawy należy (do) delegacji cywilnej. <..> – by jo· odpowiednio <..> zrozum<..> jego <..>ę i nie <..> <..>, jaką on <..>a, stawiając ciągle zarzuty. Tem samem [jesteśmy] zmuszeni wskazać w szczegółach na <..>ie bolszewików, którzy odejściem na północy od Nieświeża do granicy w dniu <..> października <..> 18 października pierwsi <..>yli przeciw wyraźnym <..> <..>m warunkom <..>yjnym. Komunikuje się: <..> armja pozostawiła 2 <..> kolejowe w o-że-ni nie nad<..>·, celem zabezpieczenia mostu w myśl umowy <..>iej z dnia 25 bm.
*Constantly and <..>, outside and at home, so that our <authority> is not undermined, which I stress in view of so <..> a partner. As for the threat(?) of urgent organising of foreign forces <against> the Soviets, we cannot take on any obligations, and the conduct of this matter belongs to the civil delegation. <..> so that he may duly <..> understand his <..> and not <..> which he <..>, constantly making accusations. For this reason [we are] obliged to point out in detail the <conduct> of the Bolsheviks, who, by withdrawing in the north from Nieśwież to the border on <..> October <instead of> 18 October, were the first to <break> the explicit terms <..>. It is reported: the <..> army left 2 railway <..> at <..> to secure the bridge under the <..> agreement of the 25th of this month.*

**9445** (22 December).
Na nr 57433 i 57086/2 podaje się wiadomości o internowanych Ukraińcach. Razem internowano <..> oficerów i 11228 żołnierzy, <..>onych obecnie w <..>·, <..>u, <..>u, <..>rowie i <..>·. Dokładne <..> <..>a się kurjerem. Major <..>ewicz musi natychmiast wrócić do Warszawy na kursa sztabu; <..> zastąpi go major Myszkowski. W rejonie Pskowa <..> <..> zgromadzą bolszewicy większe siły – według niepełnych danych kilka armij <..>ych i kilka konnych. Wiadomość tę potwierdz<..> źródła. <..>e 10 należy zażądać wyjaśnienia i <..> odpowiedni protest. Szczegóły kurjerem.
*To nos. 57433 and 57086/2: information on the interned Ukrainians. In all <..> officers and 11,228 soldiers have been interned, now <held> at <..>, <..>, <..>, <..> and <..>. The exact <..> will be <sent> by courier. Major <..>ewicz must return to Warsaw at once for the staff course; Major Myszkowski will replace him. In the Pskov area the Bolsheviks <..> are gathering larger forces – by incomplete information several <..> armies and several cavalry ones. This news is confirmed by <..> sources. <..> 10: an explanation is to be demanded and <..> a suitable protest. Details by courier.*

The preliminary peace and armistice of Riga were signed on 12 October 1920 and came into force on 18 October. In December a longer notice period for the armistice and the final treaty were under negotiation, and the Ukrainian army had crossed into Poland and been interned in November. These dates are given as context only; the readings above do not depend on them.

# The notice period

The armistice of 12 October 1920 had no fixed end that could be "extended" to two months or six weeks: after its first 21 days it ran on by itself until the peace was ratified, and either side could end it on 14 days' notice (§12; League of Nations Treaty Series, vol. 4, no. 101, pp. 14–31). The unit 7379 has been met in three telegrams only, each time in the same phrase: 9446b here, and 8984 (to 2 months) and 8989 in the companion papers 10.5281/zenodo.25732479 and 25756012, where it was first read *trwani-* ("duration"). Both words fit the grammar. The choice rests on the printed record: Dąbski, the chairman of the Polish delegation, noted that Joffe proposed on 29 November "przedłużenie terminu wypowiedzenia rozejmu do półtora miesiąca" (a month and a half), together with agreements on trade and transit, and made the release of prisoners of war depend on it (pp. 137–141). These are the subjects of 9446b: six weeks, prisoners, and no transit or trade before the peace. The value is counted as read, but it is a reading from context and parallel text, not from the code book.

Two further points follow from the memoir. Joffe said that the short notice had been General Kuliński's wish in October (pp. 137–141); it is Kuliński who signs 9446b. And in a letter of mid-December Dąbski thought that Joffe's offer of Russian grain should be taken seriously and asked for instructions (pp. 151–157), while 9446b had just told Matuszewski that no trade was to be agreed to before the peace was signed.

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 2: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later).
* Values from earlier papers on other telegrams of the code, each named in `values.tsv`, including the author's companion papers of 28 December 2026 (markprizmic1-source/preprints and Zenodo).

* Jan Dąbski, *Pokój ryski* (Warsaw 1931), read on 1 January 2027 in the transcription on Polish Wikisource (pl.wikisource.org/wiki/Pokój_ryski); page numbers are those of the chapters.

# Data

The data files are `telegrams.txt` (transcriptions with digit orders, part boundaries and word divisions), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
