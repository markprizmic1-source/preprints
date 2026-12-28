---
title: "\"Teshinskii vopros uzhe poluchil okonchatel'noe reshenie\": Viktor Kopp's SALAMBO cipher radiogram no. 797 of 20 December 1920, Łapiński's report on Polish foreign policy, read with a known key (CAW-WBH I.301.8.660/6, pp. 22–24; CypherSolver catalogue 6719)"
author: "Mark Vladimir Prizmic"
date: |
  ORCID 0009-0005-7729-3029 · Independent Researcher, Anaheim, CA\
  Working paper v1, 28 December 2026
mainfont: DejaVu Serif
monofont: DejaVu Sans Mono
fontsize: 10pt
geometry: margin=2.3cm
linkcolor: blue
urlcolor: blue
---

# Abstract

On 20 December 1920 the Soviet mission in Berlin under Viktor Kopp radioed Moscow its no. 797 in the SALAMBO cipher. Polish radio intelligence took it down at Toruń. The intercept, three sheets in pencil, is in the Central Military Archive in Warsaw (CAW-WBH, I.301.8.660, part 6, PDF pp. 22–24). CypherSolver lists it as catalogue 6719, with no reading.

The message is the middle part of a three-part report. No. 796 (catalogue 6720) comes first and no. 798 (catalogue 6721) last. Both are decoded only in small part in CypherSolver, and no. 798 calls itself the continuation of 797 "from Lapinsky". No. 797 opens "prodolzhenie [7]96 ot Lapinskogo". It summarises Polish foreign-policy statements made before a French delegate. In Ionescu's view, the central aim of the Little Entente must be to secure the Versailles peace. The report asks whether the Versailles treaty helped Poland at all when the Russian armies marched on Warsaw. Poland is said to be trying to draw in Romania, Hungary, Finland, Estonia and Latvia, and "our" efforts will come to nothing unless France supports "us" in Romania. The economic situation makes a compromise with Lithuania and Czechoslovakia necessary, but Czechoslovakia insists that the Teschen question has already been finally settled. Sapieha's answer to the French delegate on Upper Silesia, Czech pressure on Britain and the German emigrants' vote in the plebiscite ends in "a conflict with Czechoslovakia".

**Method.** The closing group 28944 gives key 28 and 944 cells. A key-28 order of width 27 is already held in CypherSolver: Jacob Houtrouw recovered it from Berlin's no. 774 (`targets/kopp1920no774`). Applied unchanged to no. 797, it gives Russian at once. The 13 lost cells go where the sheet shows the operator's dashes and the change of sheet. The score is 0.445 per letter, against a mean of −0.294 and a best of −0.205 for 2,000 random 27-column orders (z = 35.3).

**Reading.** 148 words. Counts are made by `check.py`:

| exact | look-alike letters only | lost cells restored | corrected | unread | identified |
|---|---|---|---|---|---|
| 77 (52.0%) | 24 (16.2%) | 4 (2.7%) | 29 (19.6%) | 14 (9.5%) | **134 (90.5%)** |

**Priority.** I found no earlier reading, print or translation of no. 797 (section 2). **The reading is a first decipherment. The key is Houtrouw's.**

# 1. The copy

The copy is on three printed *Radjotelegram* forms of the Toruń station, marked I–III, station number 5369. They were received on 22 December 1920 at 11.10 by Faustmann. The clear heading reads "nr 288 berlin 4 206 – tschitscherin moskau – funkspruch nummer 797 vom 20 dezember 1920 salambo dwa wosem deviat tschetyre stop". The spoken digits give 2894; the closing group "28944 – kopp ar" supplies the fifth figure. 186 five-letter groups follow, plus a final four-letter group "xnhb", in a cursive pencil hand. The operator left dashes in three places:

- p. 22, line 2, after "mesgx" (three letters lost, then "hm");
- p. 24, line 4, after "iitim" (a whole group);
- the change from p. 22 to p. 23 also loses five letters, as the fit requires.

931 letters stand on the sheets, and with the 13 lost cells they make 944. A careful pass at 3–4× magnification changed two of my first readings: p. 22, line 4, group 1 is *oilcx*, not *oihcx*, and p. 23, line 10, group 1 is *prius*, not *pwius* (the u is barred). No image is reproduced here.

The hand writes several pairs of letters almost alike: h/k/b, n/u/m, e/c, a/o, q/g, l/e, o/v and g/y. The same pairs are noted for other Toruń copies of the same weeks. Where the sheet allows either letter of such a pair, the reading takes the one the Russian needs, and the word is counted as "look-alike letters only", not as exact.

# 2. Earlier work

- **The system.** The SALAMBO cipher is described in the declassified NSA article "Before Bourbon" (*Cryptologic Quarterly*). CypherSolver (Dan Bourdeau and contributors) edits many SALAMBO dispatches of November 1920 to January 1921. Each is a single columnar transposition of Russian in Latin letters, and its indicator gives a key number (first two figures) and the length (last three).
- **The key.** The key-28 order is CypherSolver `targets/kopp1920no774/key.json` (Berlin no. 774, 17 December 1920, catalogue 12131, indicator 28732, width 27). It was recovered from the ciphertext alone by Jacob Houtrouw (issue #3674, 24 December 2026, CC BY 4.0). I used it unchanged.
- **The neighbours.**
  - No. 796 (catalogue 6720, CypherSolver `kopp1920no796`, from agp1p7's PR #2928) reports the Polish Council of Ministers of 17 December with a French delegate present. Its decryption ends "prodolzhenie sleduet" (to be continued). It is graded "decoded, not read".
  - No. 798 (catalogue 6721, `salambo1920no798`, key 93) has 12 of 70 words. It gives itself as the continuation of no. 797 from Lapinsky, with a Polish foreign-ministry bulletin of 18 December.
  - The present text agrees with both: it begins "prodolzhenie … sem' deviat' shest' ot Lapinskogo".
- **This message.**
  - CypherSolver catalogue, commit 0aac5d2 (28 December 2026, 05:04 UTC): entry 6719 reads "No exact reading located in the sources checked". No target folder.
  - The project's two-pass transcripts of 22 December mention no. 797 only as a neighbour of other messages (wbh_a, r53).
  - PR #2928 covers no. 796 and not no. 797.
  - GitHub issues and pull requests were searched for 6719, 797, 28944, Sapieha, Teschen and Lapinsky on 28 December 2026 between 04:30 and 05:24 UTC, and GitHub code search for the opening groups. Nothing.
- **Other searches,** 28 December 2026, 04:27–05:30 UTC:
  - D. Oranchak's misc-crypto-mysteries;
  - prinz-ai/historical-ciphers, NoAutopilot/cipher-lab, KubaFracek's lab, JOPPA5/hcsolve, OrjanLax345/computational-philology-cryptanalysis and y22t19053/verified-archival-ciphers-oeis-2026;
  - the AI Decipherment Register (full JSON);
  - Zenodo (catalogue number, dispatch number, indicator, Kopp, Lapinsky, Sapieha, Teschen);
  - web searches in English and Russian.
  
  No text or reading of no. 797 turned up.
- **Not searched.** *Dokumenty vneshnei politiki SSSR* III and *Sovetsko-germanskie otnosheniia* II were not checked page by page. A. Nowak's study of Kopp's reports to Chicherin (rcin.org.pl 248163) could not be opened on 28 December, because the server returned 504. The Polish cabinet records for 17 December 1920 were not checked either.

# 3. Method and controls

The received letters were written into a stream, and the 13 lost cells inserted at the places named in section 1. The stream was then laid out by the held order: column *k* of the grid is sent *k*-th as given in `keys.json`; the first 26 columns (944 mod 27 = 26) are one cell longer. The result was scored with a four-letter model of Russian. The model is built only from the frozen Russian Wikipedia sample in CypherSolver (`targets/stomoniakov1921`), transliterated as in the Polish copies of SALAMBO decrypts, and contains no decrypted telegram.

- The real order scores **0.4450** per letter.
- 2,000 random orders of the same 27 columns, with the same lost cells, score a mean of −0.2937 (sd 0.0209) and a best of −0.2049: **z = 35.3**, none close.
- The lost cells were first placed by the solver (salsa.c of CypherSolver's SALAMBO recoveries). It put the last block three letters earlier than the sheet. Moved to the dashes, the three letters that had needed correcting become lost cells instead (*Ione[s]ku*, *A[n]tanty*, *obespechen[i]e*), and the score hardly changes. The positions on the sheet are kept.

# 4. Reading

Russian is given in Cyrillic. Square brackets mark corrected or restored letters and […] unread stretches. Look-alike letters are not marked; `reading_6719.tsv` lists every word with the cells it stands on.

> Продолжение [..] семь девять шест[ь] от Лапинского. Стоп. Мое […] [за]т[р]уднения. Стоп. По [м]нен[и]ю Ионе[с]ку, центральной [ц]ели Малой А[н]танты должно быть обе[с]печен[и]е Версальского мира. Стоп. Но разве Версальский [т]рактат помог чем-[н]ибудь Польше, когда русские войска шли на Варшаву? Польша […] пытается объединить только Румынию, Венгрию, Финлянди[ю], Эстонию и Латвию. Сто[п]. В Будапеште наш […] обнаружил благоприятную п[о]чву. Стоп. В Риге и Ге[л]ьсинг[ф]орсе затруднения [о]казались незна[ч]ительными […] Румынии наш […] к[о]нкурен[т]ов […] наши ст[а]рания не приведут ни к чему, есл[и] [Ф]ранция не поддержит нас в Румынии. Стоп. Наше экономическое положение де[л]ает необходимым компромисс с [Л]итв[ой] и [Ч]ехией, но [Ч]ехия наста[ив]ает на том, что Теши[н]ский вопрос уж[е] получил окончательное решение. Стоп. На вопрос французского делегата […] Сапега ответил, что при[з]нание Верхней Сил[е]зии Польше, в особенно[с]ти же воздействие Чехии на Англию для устранения германских эми[гр]антов от участия в плебисци[т]е […] было бы конфликт с [Ч]ехией.

*English.* Continuation of [no.] 796 from Łapiński. My […] difficulties. In Ionescu's opinion, the central aim of the Little Entente must be to secure the Versailles peace. But did the Versailles treaty help Poland at all when the Russian troops were marching on Warsaw? Poland […] is trying to unite only Romania, Hungary, Finland, Estonia and Latvia. In Budapest our […] found favourable ground. In Riga and Helsingfors the difficulties proved insignificant […] in Romania our […] competitors […] our efforts will come to nothing if France does not support us in Romania. Our economic position makes a compromise with Lithuania and Czechoslovakia necessary, but Czechoslovakia insists that the Teschen question has already received its final settlement. To the question of the French delegate […], Sapieha answered that the recognition of Upper Silesia to Poland, and above all Czech pressure on Britain to keep German emigrants out of the plebiscite, […] would mean a conflict with Czechoslovakia.

The speaker of the first person ("our", "us") is a Polish minister; the statement is passed on by Łapiński and relayed by Kopp. Sapieha is Eustachy Sapieha, Polish foreign minister from June 1920 to May 1921. Ionescu is presumably Take Ionescu, Romanian foreign minister.

**Counting rule.** A word is *exact* when its letters are the key output with nothing changed. It is *look-alike* when the only changes are within the pairs of section 1, and *restored* when the only other changes are lost cells. Any other change makes it *corrected*. Unread stretches count one word per 6.5 cells, rounded up. Name markers (x), stray single letters and lost single cells between words are not counted. Most of the 29 corrected words are single letters written plainly on the sheet, for example *nlhvi* for *traktat* and *ntatt* for *stop*, so they are errors of reception or enciphering, not misreadings.

# 5. Open points

- **Unread:**
  - the stretch after *moe* (*potproek?vsreehac*, 18 cells);
  - *noha* before *pytaetsia*;
  - *soudag* before *obnaruzhil*;
  - *sc?pnov* and *tlansirit?rt* in the Romania passage;
  - *moiideeic*;
  - the French delegate's name (*risha*);
  - *smiage* before *bylo by*;
  - two letters before *sem'*.
- *Litvoi* (from *zitvv*) and both *Chekhiei/Chekhiia* are read from sense, with several letters corrected.
- Only one copy is known. A second reception, or the Soviet or Polish text, would test the corrections.
- Print: see section 2. A reader of Polish diplomatic history may identify the occasion (a cabinet sitting of 17 December 1920 with a French delegate present) and the delegate.

# 6. Credits and sources

- **Key 28:** Jacob Houtrouw, CypherSolver `kopp1920no774` (issue #3674).
- **Catalogue entry:** Dan Bourdeau and the CypherSolver project.
- **Sibling dispatches:** CypherSolver `kopp1920no796` (agp1p7; order from Andrew Beling's `chicherin1920no7808`) and `salambo1920no798`.
- **Solver and transliteration:** CypherSolver's SALAMBO recovery tools (salsa.c, build_lm.py).
- **Russian corpus:** the frozen Wikipedia sample in `targets/stomoniakov1921` (tttzqw).
- **The intercept:** made by the radio staff of the Polish General Staff, Division II. The scans are those published by CAW-WBH.

Central Military Archive, Warsaw (CAW-WBH), I.301.8.660, part 6, PDF pp. 22–24: <https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=22>. CypherSolver: <https://github.com/dbourdeau/cyphersolver>, catalogue entry <https://cyphersolver.com/solve/6719.html>.

# Data

The data are in the zip file deposited with this paper:

- the transcription (`transcription_6719.txt`);
- the order, its source and the lost cells (`keys.json`);
- the decryption (`decryption_6719.txt`);
- the word table (`reading_6719.tsv`);
- `check.py` with its output.

`python3 check.py /path/to/cyphersolver` rebuilds the model, the score, the control and every count above.
