---
title: "„Mowy być nie może”: four Polish General Staff cipher telegrams of 19–28 September 1920 on the Volhynian advance, the Niemen battle and the Bolshevik terms at Riga, read with a known key (CAW-WBH I.301.8.640, part 7; old CypherSolver catalogue 9300, 9305, 9313, 9316)"
author:
  - "Mark Vladimir Prizmic"
  - "Independent Researcher, Anaheim, CA · ORCID 0009-0005-7729-3029"
  - "markvprizmic@alumni.ucla.edu"
date: "1 January 2027 · working paper, version 2"
header-includes:
  - \usepackage{needspace}
  - \usepackage{xurl}
---

# Summary

Four outgoing cipher telegrams of the Polish General Staff, sent between 19 and 28 September 1920, survive as office copies and Hughes tapes in the Central Military Archive, Warsaw (CAW-WBH, I.301.8.640, part 7). They are in the four-figure staff code *Kod St I*, whose table was rebuilt by Craig Vander Galien and later contributors to CypherSolver (target `kodst1920`), sent in five-figure groups (target `kodst1920b`). They are the four telegrams of this file left over from the author's companion paper on fourteen others (9293–9315, 10.5281/zenodo.25732163), because they were then read to less than 90% of their units. They are published here at the share reached, which is lower: two telegrams reach 90% of their units, two do not (Table 2).

* **Volhynia and the Niemen.** The Ukrainian army under Omelianovych-Pavlenko and the Polish units advance in Eastern Galicia (Mikulińce, [Strusów]) and around Kowel; attacks on Kobryń are beaten off (9300, 19 September). Wyszogródek, [Krzemieniec] and Równe are taken, with 2,250 prisoners and 600 more; in the north Kuźnica, Nowy Dwór and a place *Brzo..sto..*, most likely Brzostowica, where the communiqué of 22 September reports a night attack and 1,100 prisoners (9305, 22 September).
* **The summary for the Marshal.** To Captain Morstin in Paris, for Marshal Foch and the attachés, 23–24 September: the southern action is over and Eastern Galicia up to the Zbrucz is in Polish hands; the Bolshevik forces in Volhynia were [driven] east; six infantry divisions stay in the south and four have been moved north; the main result is the [destruction] of the Bolshevik forces and the <..> use of <..> forces in the north, where the offensive began that day; the Lithuanians were routed at Sejny and the attack on Grodno is under way (9313).
* **The Riga terms.** On 28 September, the position the posts are to take in private talks about the new Bolshevik terms at Riga: they come from the prospect of a Soviet military collapse; terms valid for only ten days are "insolent blackmail" and show that "there can be no talk of a real peace" (*o realnym pokoju … mowy być nie może*); as easily as the Soviets went back on their Minsk terms, they can withdraw these after ten days; the Supreme Command regards such a position as making serious negotiations impossible; the posts are to attack the conduct of the Soviet delegates and cast doubt on the <..> of any peace reached on such terms (9316).

Of 610 code units, 415 (68.0%) have a value of grade A or B in the published key. With values published earlier 518 (84.9%) are read, and with the 20 new values 540 (88.5%); 28 are conjectures and 42 are open. By telegram: 9300 85.0%, 9305 90.4%, 9313 88.9%, 9316 88.7% of units. By whole words 251 of 319 (78.7%) are read; no telegram reaches 90% by words.

**Change in version 2.** The readings by George Lasry are credited. Texts, values and counts are unchanged.

**Readings by George Lasry.** After the last version was published it was found that George Lasry's site The WWI Cipher Repository (www.ww1ciphers.com) also has modern readings of these telegrams, made with the code table of Craig Vander Galien, in part the additions of Feng-Yi Wang, and values of his own. The checks for the earlier version did not cover that site. For the following his lists do not date the reading, so **which came first is not known**: 9300: /m/1922; 9305: /m/1935; 9313: /m/1940; 9316: /m/1949. 

**Status.** These are not first decipherments of the code. As far as checked on 28 December 2026 (CypherSolver files, issues and pull requests to commit e4a8eb43; GitHub-wide code search for the opening groups; Zenodo; the AI Decipherment Register; web searches), no reading of these telegrams was found. CypherSolver describes the sheets ("No interlinear decipherment or associated reading identified") in `research/sweep_2026-12-12_borowskisep`, `_borowskilater` and `_septembermissions`. The printed collections *Dokumenty i materiały do historii stosunków polsko-radzieckich*, vols. II–III, and the documents of the Riga peace talks have **not** been searched; 9316 in particular may be printed there from a clear copy, so no priority is claimed for any text.

In this summary, as in the texts, words in [ ] rest on conjectural values.

# The documents

| Cat. | Dispatch | Register | Date | To | Part 7, PDF p. | Units |
|---|---|---|---|---|---:|---:|
| 9300 | 43219 | Sz 41797/II | 19 Sep 1920 | General Borowski, Gdańsk, and other posts | 51, 52 | 60 |
| 9305 | 43275 | Sz 43052/II | 22 Sep 1920 | General Borowski, Gdańsk, and other posts | 73, 74 | 52 |
| 9313 | 44019 | Sz 43067/II | 23–24 Sep 1920 | Paris (Captain Morstin) | 81 | 207 |
| 9316 | 44901 | Sz 44434/II | 28 Sep 1920 | General Borowski, Gdańsk, and other posts | 99–101 | 291 |

The catalogue numbers are old ones: CypherSolver withdrew these entries from its open count on 13 December 2026. Each sheet was read from contrast-enhanced crops of the WBH scan; where more than one copy survives, the copies agree group for group; every sheet was also checked against an independent machine reading. The opening groups agree with CypherSolver's sheet descriptions.

# Method

On each sheet the ten digits of the code are replaced by a permutation (Vander Galien's model). For every part all 3,628,800 permutations were scored against the code's unit frequencies with the target's `fit.py`, without plaintext. The acceptance rule is a margin of at least 12 and a score at least 15 above the best of ten texts with the digits shuffled inside the groups. As a second control, 2,000 random orders were decoded for each part and the grade A/B hits counted.

9313 and 9316 change order twice each, after a group of one repeated digit (44444 and 99999 in 9313; 77777 and 22222 in 9316); each part is fitted on its own.

Table 1. Digit orders and controls.

| Part | Digit order | Margin | Above best shuffle | Key A/B hits | Random orders: max (≥ real) |
|---|---|---:|---:|---:|---:|
| 9300 | 4632910587 | 59.0 | 80.7 | 41 | 21 (0/2000) |
| 9305 | 6128354790 | 57.3 | 65.6 | 32 | 17 (0/2000) |
| 9313.1 | 7540381269 | 106.8 | 149.9 | 52 | 23 (0/2000) |
| 9313.2 | 4502813697 | 136.5 | 201.6 | 60 | 22 (0/2000) |
| 9313.3 | 5471632890 | 51.0 | 51.3 | 26 | 12 (0/2000) |
| 9316.1 | 4873216590 | 185.4 | 256.3 | 61 | 26 (0/2000) |
| 9316.2 | 7602598341 | 160.3 | 294.4 | 82 | 37 (0/2000) |
| 9316.3 | 7083196542 | 127.9 | 188.6 | 62 | 23 (0/2000) |

Every part passes the rule and no random order reaches its count of key hits.

**Key words.** As in the companion papers, the units just before each change spell a Latin word that is not part of the message: in 9313 *caligula* before 44444 (next order 4502813697) and *paros* before 99999 (5471632890, the order that the companion note "Enciphered with the word *Metus*" gives for *paro*); in 9316 *inops* before 77777 (7602598341) and *mutina* before 22222 (7083196542). The order after *inops* is the one of 9293 and 9294, and the order after *mutina* that of 9306: the word, not the telegram, fixes the order. These words are counted as code units, since each unit has its key value, but not as read text.

**Counting.** A unit is read if its key value is grade A or B (*Key*); if its value was published earlier and fits here (*Others*: values of the author's companion papers of 28 December 2026, among them the paper on 9293–9315, each named in `values.tsv`); or if it is new and at least two independent places support it (*New*). Conjectures and open units are not counted. Separators count as units but not as words. A word counts by its weakest unit. Shares are given per telegram, over all its parts.

Table 2. What is read.

| Text | Units | Key | Others | New | **Read** | **%** | Conj. | Open | Words read | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9300 | 60 | 41 | 9 | 1 | **51** | **85.0** | 2 | 7 | 18/27 | 66.7 |
| 9305 | 52 | 32 | 14 | 1 | **47** | **90.4** | 1 | 4 | 16/21 | 76.2 |
| 9313 | 207 | 137 | 35 | 12 | **184** | **88.9** | 13 | 10 | 97/118 | 82.2 |
| 9316 | 291 | 205 | 45 | 8 | **258** | **88.7** | 12 | 21 | 120/153 | 78.4 |
| All | 610 | 415 | 103 | 22 | **540** | **88.5** | 28 | 42 | 251/319 | 78.7 |

**New values.** 20 values are new here (22 places in these texts; tier N in `values.tsv`), each with its places of evidence. Among them: *Brzo(s)-* (6812), in two other telegrams of the file as "w rejonie []-tów-i-ce" (Brzostowice, 24–25 September), with the communiqué of 22 September on the fighting there; *realn-* (8152: "o realnym pokoju", "realny pokój", "rozpoczęcie realnych rokowań"); *jak* (6542, also found in the author's working set C7); *-enie* (3649), *uży-* (4740, "pod warunkiem użycia go"), *dz* (2471, "z pieniędzmi"), and several units already proposed in the author's working notes on this file (*tem* 0084, *południow-* 1395, *niu* 2302, *wykorzyst-* 2434, *rodzaj* 2603, *całej* 2865, *10* 3406, *paro* 5736, *ując* 6432, *przeciwn-* 6641, *dzi* 8095, *tyw* 8431, *ś* 8851, *amy* 9605). *wy* (2108) and *ono* (5641) were published in the companion papers on 9420 and on the twelve telegrams of January–October 1920 and are counted as others.

**What is still open.** 9300 is short and full of village names near Kowel and Tarnopol that occur nowhere else in the code (5556, 6357, 5633, 5593, 0303, 9594). In 9305 the place where 2,250 prisoners were taken (9968, also the last unit of 9303, "Klewań oraz []") is probably Łuck, but the dates have not been checked. In 9316 most open units fall in point 2 (the "blackmail" sentence) and point 3.

# The texts

[ ] = conjecture, not counted; <..> = unread unit; ( ) = ending supplied.

**9300.** Pawłenko zajął <..>. Zajęliśmy <..> <..>, Mikulińce, [Strusów]. W rejonie Kowla zajęliśmy <..>kę, <..>owe, <..>eicze; ataki bolszewików na Kobryń odparto. Na reszcie frontu bez zmian. <..>

*(Omelianovych-)Pavlenko took <..>. We took <..>, Mikulińce, [Strusów]. Near Kowel we took <..>kę, <..>owe and <..>eicze; Bolshevik attacks on Kobryń were beaten off. No change on the rest of the front.*

**9305.** Zajęliśmy Wyszogródek – [Krzemieniec] – Równe, w <..> wzięliśmy 2250 jeńców i 600 pod Hry<..>kami. Zajęliśmy Brzo<..>sto<..> (Brzostowicę?), Kuźnicę, Nowy Dwór, biorąc <..> jeńców.

*We took Wyszogródek – [Krzemieniec] – Równe; at <..> we took 2,250 prisoners, and 600 near Hry<..>ki. We took Brzo<..>sto<..> (Brzostowica?), Kuźnica and Nowy Dwór, with <..> prisoners.*

**9313.** Akcja na froncie południowym została ukończona. [Wschodnia] Galicja [po] Zbrucz jest w naszem posiadaniu. Wskutek akcji flankowej wojska bolszewickie wy<..>dzono (wypędzono?) na Wołyniu w kierunku [wschodnim], [tak] że bolszewicy nie będą obecnie w możności rozpoczęcia prędzej [akcji] na Galicję. Przytem w razie ich <..> dzię[ki] posiadaniu <..> i <..> i <..>ej [mamy] możność flankowego uderzenia na nich od północy. Obecnie pozostanie na froncie południowem 6 dywizji piechoty, a 4 [przerzucono] na front północny. Głównem wynikiem naszej [operacji] na południu jest, poza zdobyczą materjalną, [zniszczenie] sił bolszewickich i <..>enie użycia <..>ych sił na północy, gdzie nasza [ofensywa] od dziś w toku. Rozbiliśmy w Sejnach Litwinów i <..> uderzamy na Grodno. [Zakomunikować] Marszałkowi i, wykorzystując komunikaty, poda(ć) attaché <..>.

*The action on the southern front is finished. [Eastern] Galicia [as far as] the Zbrucz is in our hands. After the flanking action the Bolshevik forces in Volhynia were driven out (?) [eastward], [so] that the Bolsheviks will not now be able to begin [an action] against Galicia soon. Besides, should they <..>, thanks to holding <..> and <..> and <..> [we have] the chance of a flank attack on them from the north. For now 6 infantry divisions stay on the southern front and 4 [have been moved] to the northern front. The main result of our [operation] in the south, besides the booty, is [the destruction] of the Bolshevik forces and the <..>ing of the use of <..> forces in the north, where our [offensive] has been under way since today. We routed the Lithuanians at Sejny and are <..> striking at Grodno. [Inform] the Marshal (Foch) and, using the communiqués, the attaché <..>.*

**9316.** Wobec nowych [warunków] zgłoszonych przez bolszewików w Rydze należy zająć w [rozmowach] prywatnych wobec przedstawicieli wszystkich państw stanowisko następujące: 1. Warunki te są wywołane realnie [perspektywą] krachu wojennego sowietów. 2. [Postawienie] jakichkolwiek [warunków], mając(ych) <..>ę ważną tylko na dni 10, jest bezczelnym i nie<..>owanym <..> na <..> szantażem, <..> uzupełniającym wyraźnie, że o realnym pokoju, a zwłaszcza pokoju porozumienia z sowietami, [mowy] być nie może. Z równą <..> <..>, z jak<..> cofały się sowiety ze swoich warunków mińskich, <..>ją <..> możność wycofania się po dniach 10 z <..> w ogłoszonych obecnie. Stanowisko tego rodzaju jest <..>niane przez Naczdow jako uniemożliwiające <..> poważne rokowania. 3. Należy atakować na całej linji zachowanie się przedstawicieli sowietów, [podkreślając] nasze <..>e i <..> jednakowe <..> <..> <..> w Mińsku jak i w Rydze, oraz [cyniczne] zmienianie zależnie od powodzenia [wojennego] strony przeciwnej. 2. <..>tując powyższem, proszę podawać w wątpliwość <..> <..> osiągniętego w tych [warunkach] pokoju.

*In view of the new [terms] announced by the Bolsheviks at Riga, take the following position in private [talks] with the representatives of all states: 1. These terms are really called forth by [the prospect] of the Soviets' military collapse. 2. [Setting] any [terms] with a <..> valid for only 10 days is an insolent and un<..>ed blackmail <..> at <..>, <..> making it quite clear that there can be no [talk] of a real peace, still less a peace of understanding, with the Soviets. With the same <ease> with which the Soviets went back on their Minsk terms, they <have> the possibility of withdrawing after 10 days from those announced now. The Supreme Command <regards> such a position as making <any> serious negotiations impossible. 3. Attack all along the line the conduct of the Soviet representatives, [stressing] our <..> and <..> the same <..> at Minsk as at Riga, and the other side's [cynical] changes according to its fortunes in [war]. 2. <..>ing the above, please cast doubt on the <durability?> of a peace reached under such [conditions].*

# Sources and credits

* Central Military Archive, Warsaw (CAW-WBH), I.301.8.640, part 7: scans published by Wojskowe Biuro Historyczne (wbh.wp.mil.pl), consulted through web.archive.org. The archive's images are not reproduced here.
* The *Kod St I* table, the digit-permutation model, the five-figure repacking and `fit.py`: Craig Vander Galien and later contributors, CypherSolver, targets `kodst1920` and `kodst1920b` (github.com/dbourdeau/cyphersolver, PR #1926 and later). Sheet descriptions: CypherSolver `research/sweep_2026-12-12_borowskisep`, `_borowskilater`, `_septembermissions`.
* Values of the author's companion papers of 28 December 2026 (markprizmic1-source/preprints, folders named by old catalogue number; the paper on 9293–9315, 10.5281/zenodo.25732163), each named in `values.tsv`.
* Communiqué of the General Staff, Warsaw, 22 September 1920, as printed in *Gazetka Żołnierska* no. 16 (Opolska Biblioteka Cyfrowa).

# Data

`telegrams.txt` (transcriptions with digit orders and word divisions, one entry per part), `values.tsv`, `check.py` and its output `check_output.txt`. `check.py` re-derives every order with CypherSolver's `fit.py` and recounts every number in this paper.
